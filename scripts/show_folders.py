#!/usr/bin/env python3
"""Resolve xLights show folders by role instead of hard-coded paths.

Skills and scripts refer to roles ("ai", "qa", "prod", "wiki", ...) and this
module turns a role into a real path on the current machine. Nothing in the
repo stores machine-specific paths any more.

Resolution order for a role:
  1. Environment variable        XLIGHTS_SHOW_<ROLE> (show folders)
                                 XLIGHTS_PATH_<ROLE> (plain directories)
  2. ~/.xlights-mcp/roles.json   {"roles": {"<role>": {"kind": "show"|"path",
                                                      "path": "...", "show": "...",
                                                      "description": "..."}}}
  3. ~/.xlights-mcp/config.json  MCP show_folders: matched by MCP show name, then
                                 by role name, then the active show, then the only
                                 configured show.

CLI:
  python scripts/show_folders.py ai               # F:/ShowFolderAI
  python scripts/show_folders.py qa --name        # MCP show name for the QA folder
  python scripts/show_folders.py wiki             # plain directory role
  python scripts/show_folders.py --list           # role table
  python scripts/show_folders.py --json           # every role, resolved or not
  python scripts/show_folders.py --init           # scaffold ~/.xlights-mcp/roles.json
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

CONFIG_DIR = Path.home() / ".xlights-mcp"
CONFIG_FILE = CONFIG_DIR / "config.json"
ROLES_FILE = CONFIG_DIR / "roles.json"

# role -> (kind, what it is for). Aliases resolve to the same role.
ROLES: dict[str, tuple[str, str]] = {
    "ai": ("show", "AI/dev show folder: sequences are built here first"),
    "qa": ("show", "QA/test layout the finished sequence is mapped onto"),
    "prod": ("show", "Production layout that drives the real show"),
    "wiki": ("path", "Local clone of the xLights wiki repository"),
    "manual": ("path", "Local clone of the xLights GitBook manual"),
    "src": ("path", "Local clone of the xLights source tree"),
    "wiki-images": ("path", "Wiki screenshots folder (usually <wiki>/images)"),
    "studio": ("show", "Throwaway show folder used for manual screenshots"),
}

ALIASES = {
    "dev": "ai",
    "ai-show": "ai",
    "test": "qa",
    "production": "prod",
    "3d": "prod",
    "xlights-src": "src",
    "source": "src",
    "xlights": "src",
    "wiki-test": "studio",
    "scratch": "studio",
}

# Role -> MCP show name used by older notes (only a hint; roles.json wins).
DEFAULT_SHOW_NAMES = {"ai": "ShowFolderAI", "qa": "main", "prod": "3D"}


class RoleError(RuntimeError):
    """Raised when a role cannot be resolved on this machine."""


def _env_name(role: str, kind: str) -> str:
    prefix = "XLIGHTS_SHOW_" if kind == "show" else "XLIGHTS_PATH_"
    return prefix + "".join(c if c.isalnum() else "_" for c in role).upper()


def _read_json(path: Path) -> dict:
    try:
        with open(path, encoding="utf-8") as fh:
            data = json.load(fh)
        return data if isinstance(data, dict) else {}
    except (OSError, ValueError):
        return {}


def roles_config() -> dict:
    return _read_json(ROLES_FILE).get("roles", {}) or {}


def mcp_config() -> dict:
    return _read_json(CONFIG_FILE)


def normalise_role(role: str) -> str:
    role = role.strip().lower()
    return ALIASES.get(role, role)


def role_kind(role: str) -> str:
    role = normalise_role(role)
    if role in ROLES:
        return ROLES[role][0]
    entry = roles_config().get(role)
    if isinstance(entry, dict) and entry.get("kind") in {"show", "path"}:
        return entry["kind"]
    return "show"


def _slug(text: str) -> str:
    return "".join(c if c.isalnum() else "-" for c in text.lower()).strip("-")


def resolve(role: str) -> Path:
    """Return the folder for a role, or raise RoleError with setup hints."""
    role = normalise_role(role)
    kind = role_kind(role)

    env = os.environ.get(_env_name(role, kind))
    if env:
        return Path(env).expanduser()

    entry = roles_config().get(role)
    if isinstance(entry, str):  # allow "ai": "F:/ShowFolderAI"
        entry = {"path": entry}
    if isinstance(entry, dict) and entry.get("path"):
        return Path(str(entry["path"])).expanduser()

    if kind == "show":
        cfg = mcp_config()
        shows = cfg.get("show_folders") or {}
        wanted = str(entry.get("show") or "").strip() if isinstance(entry, dict) else ""
        candidates = [wanted, DEFAULT_SHOW_NAMES.get(role, ""), role]
        for key in candidates:
            if not key:
                continue
            for name, folder in shows.items():
                if key in (name, _slug(name)) or (folder and Path(folder).name == key):
                    return Path(folder).expanduser()
        # One-show machines: the core roles are that show; optional roles stay unset.
        if role in {"ai", "qa", "prod"}:
            active = cfg.get("active_show") or ""
            if active and shows.get(active):
                return Path(shows[active]).expanduser()
            if len(shows) == 1:
                return Path(next(iter(shows.values()))).expanduser()
            # Straight after installing the MCP server nothing is committed yet:
            # it only records what it auto-detected in detected_folders.
            detected = cfg.get("detected_folders") or {}
            if len(detected) == 1:
                return Path(next(iter(detected.values()))).expanduser()

    hint = _env_name(role, kind)
    message = f"Role '{role}' ({kind}) is not configured on this machine.\n"
    detected = mcp_config().get("detected_folders") or {}
    if kind == "show" and detected:
        message += "  The xLights MCP server detected these show folders, but did not know which one is this role:\n"
        for name, folder in detected.items():
            message += f"    {name}: {folder}\n"
        message += (
            f"  Adopt one with the MCP add_show_folder tool, or export {hint}='/one/of/those'.\n"
        )
    message += (
        f"  Set it with:  export {hint}='/path/to/folder'   (Windows: $env:{hint}='F:/...')\n"
        f"  or add it to {ROLES_FILE}:\n"
        '    {"roles": {"' + role + '": {"kind": "' + kind + '", "path": "/path/to/folder"}}}\n'
        f"  Run `python scripts/show_folders.py --list` for the roles this repo uses."
    )
    raise RoleError(message)


def show_path(role: str) -> str:
    """Role -> folder as a string with forward slashes (safe in .xsq and scripts)."""
    return str(resolve(role)).replace("\\", "/").rstrip("/")


# Back-compat / readability aliases.
resolve_path = show_path
path = show_path


def show_name(role: str) -> str:
    """Role -> xLights MCP show name (for switch_show / list_shows)."""
    role = normalise_role(role)
    entry = roles_config().get(role)
    if isinstance(entry, dict) and entry.get("show"):
        return str(entry["show"])
    cfg = mcp_config()
    shows = cfg.get("show_folders") or {}
    try:
        folder = resolve(role)
    except RoleError:
        return DEFAULT_SHOW_NAMES.get(role, role)
    for name, path in shows.items():
        if path and Path(path).expanduser() == folder:
            return name
    return folder.name.lower()


def all_roles() -> dict[str, dict]:
    roles = dict(ROLES)
    for role, entry in roles_config().items():
        if role not in roles:
            kind = entry.get("kind", "show") if isinstance(entry, dict) else "show"
            desc = entry.get("description", "") if isinstance(entry, dict) else ""
            roles[role] = (kind, desc)
    out = {}
    for role, (kind, desc) in roles.items():
        try:
            path = show_path(role)
            name = show_name(role) if kind == "show" else ""
            out[role] = {"kind": kind, "path": path, "show": name, "description": desc}
        except RoleError:
            out[role] = {"kind": kind, "path": "", "show": "", "description": desc}
    return out


def init_roles(force: bool = False) -> Path:
    """Write a starter roles.json from the current MCP show folders."""
    if ROLES_FILE.exists() and not force:
        raise RoleError(f"{ROLES_FILE} already exists (use --force to overwrite)")
    cfg = mcp_config()
    shows = cfg.get("show_folders") or {}
    if not shows:
        detected = cfg.get("detected_folders") or {}
        shows = detected if len(detected) == 1 else {}
    roles: dict[str, dict] = {}
    for role, (kind, desc) in ROLES.items():
        # Only pre-fill the roles every setup has; optional ones (studio) stay empty on purpose.
        if kind == "show" and role in {"ai", "qa", "prod"}:
            try:
                roles[role] = {
                    "kind": "show",
                    "path": show_path(role),
                    "show": show_name(role),
                    "description": desc,
                }
            except RoleError:
                roles[role] = {"kind": "show", "path": "", "show": "", "description": desc}
        else:
            roles[role] = {"kind": kind, "path": "", "show": "", "description": desc}
    CONFIG_DIR.mkdir(parents=True, exist_ok=True)
    with open(ROLES_FILE, "w", encoding="utf-8") as fh:
        json.dump({"roles": roles}, fh, indent=2)
        fh.write("\n")
    return ROLES_FILE


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        description="Resolve xLights show folders by role (ai, qa, prod, wiki, ...).",
    )
    ap.add_argument("role", nargs="?", help="role to resolve")
    ap.add_argument("--name", action="store_true", help="print the xLights MCP show name")
    ap.add_argument("--list", action="store_true", help="print the role table")
    ap.add_argument("--json", action="store_true", help="print every role as JSON")
    ap.add_argument("--init", action="store_true", help=f"write {ROLES_FILE}")
    ap.add_argument("--ensure", action="store_true", help="write roles.json only if it is missing")
    ap.add_argument("--force", action="store_true", help="with --init, overwrite")
    args = ap.parse_args(argv)

    try:
        if args.init or args.ensure:
            if args.ensure and ROLES_FILE.exists():
                return 0
            print(init_roles(force=args.force))
            return 0
        if args.json:
            print(json.dumps(all_roles(), indent=2))
            return 0
        if args.list or not args.role:
            width = max(len(r) for r in all_roles()) + 2
            print(f"{'ROLE':<{width}}{'KIND':<7}PATH")
            for role, info in all_roles().items():
                path = info["path"] or f"(unset: {_env_name(role, info['kind'])})"
                print(f"{role:<{width}}{info['kind']:<7}{path}")
            print(f"\nconfig: {ROLES_FILE}")
            return 0
        print(show_name(args.role) if args.name else show_path(args.role))
        return 0
    except RoleError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())

"""Tests for scripts/show_folders.py - the role -> path resolver the skills rely on."""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


def load_resolver():
    spec = importlib.util.spec_from_file_location("show_folders", ROOT / "scripts" / "show_folders.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.fixture()
def resolver(tmp_path, monkeypatch):
    mod = load_resolver()
    monkeypatch.setattr(mod, "CONFIG_DIR", tmp_path / ".xlights-mcp")
    monkeypatch.setattr(mod, "CONFIG_FILE", tmp_path / ".xlights-mcp" / "config.json")
    monkeypatch.setattr(mod, "ROLES_FILE", tmp_path / ".xlights-mcp" / "roles.json")
    mod.CONFIG_DIR.mkdir(parents=True)
    for name in ("XLIGHTS_SHOW_AI", "XLIGHTS_SHOW_QA", "XLIGHTS_SHOW_PROD", "XLIGHTS_PATH_WIKI"):
        monkeypatch.delenv(name, raising=False)
    return mod


def write_json(path: Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data), encoding="utf-8")


def test_env_var_wins(resolver, monkeypatch):
    write_json(resolver.ROLES_FILE, {"roles": {"ai": {"kind": "show", "path": "/from/roles"}}})
    monkeypatch.setenv("XLIGHTS_SHOW_AI", "/from/env")
    assert resolver.show_path("ai") == "/from/env"


def test_roles_file(resolver):
    write_json(
        resolver.ROLES_FILE,
        {"roles": {"prod": {"kind": "show", "path": "F:/ShowFolder3D", "show": "3D"}}},
    )
    assert resolver.show_path("prod") == "F:/ShowFolder3D"
    assert resolver.show_name("prod") == "3D"


def test_short_role_form(resolver):
    write_json(resolver.ROLES_FILE, {"roles": {"ai": "F:/ShowFolderAI"}})
    assert resolver.show_path("ai") == "F:/ShowFolderAI"


def test_mcp_config_by_show_name(resolver):
    write_json(
        resolver.CONFIG_FILE,
        {"show_folders": {"main": "F:/ShowFolderQA", "other": "F:/Other"}, "active_show": "main"},
    )
    write_json(resolver.ROLES_FILE, {"roles": {"qa": {"kind": "show", "show": "main"}}})
    assert resolver.show_path("qa") == "F:/ShowFolderQA"
    assert resolver.show_name("qa") == "main"


def test_mcp_config_active_show_fallback(resolver):
    write_json(
        resolver.CONFIG_FILE,
        {"show_folders": {"egret": "/shows/egret"}, "active_show": "egret"},
    )
    assert resolver.show_path("ai") == "/shows/egret"


def test_only_detected_folder_resolves(resolver):
    """Right after installing the MCP server, only detected_folders is populated."""
    write_json(
        resolver.CONFIG_FILE,
        {"show_folders": {}, "detected_folders": {"egret landing": "/shows/Egret Landing"}},
    )
    assert resolver.show_path("ai") == "/shows/Egret Landing"
    assert resolver.show_name("ai") == "egret landing"


def test_two_detected_folders_are_not_guessed(resolver):
    write_json(
        resolver.CONFIG_FILE,
        {"show_folders": {}, "detected_folders": {"christmas": "/shows/c", "halloween": "/shows/h"}},
    )
    with pytest.raises(resolver.RoleError) as excinfo:
        resolver.show_path("ai")
    assert "/shows/c" in str(excinfo.value)


def test_ensure_is_idempotent(resolver, capsys):
    write_json(resolver.CONFIG_FILE, {"show_folders": {"ai": "/shows/ai"}, "active_show": "ai"})
    assert resolver.main(["--ensure"]) == 0
    written = resolver.ROLES_FILE.read_text()
    assert resolver.main(["--ensure"]) == 0
    assert resolver.ROLES_FILE.read_text() == written


def test_windows_backslashes_become_forward_slashes(resolver):
    write_json(resolver.ROLES_FILE, {"roles": {"ai": {"kind": "show", "path": "F:\\ShowFolderAI\\"}}})
    assert resolver.show_path("ai") == "F:/ShowFolderAI"


def test_alias(resolver):
    write_json(resolver.ROLES_FILE, {"roles": {"qa": {"kind": "show", "path": "/shows/qa"}}})
    assert resolver.show_path("test") == "/shows/qa"


def test_unset_role_names_the_fix(resolver):
    with pytest.raises(resolver.RoleError) as excinfo:
        resolver.show_path("wiki")
    message = str(excinfo.value)
    assert "XLIGHTS_PATH_WIKI" in message
    assert "roles.json" in message


def test_list_reports_unset_roles(resolver):
    write_json(resolver.ROLES_FILE, {"roles": {"ai": {"kind": "show", "path": "/shows/ai"}}})
    roles = resolver.all_roles()
    assert roles["ai"]["path"] == "/shows/ai"
    assert roles["wiki"]["path"] == ""


def test_cli_init_then_list(resolver, capsys):
    write_json(resolver.CONFIG_FILE, {"show_folders": {"ai": "/shows/ai"}, "active_show": "ai"})
    assert resolver.main(["--init"]) == 0
    assert resolver.ROLES_FILE.exists()
    capsys.readouterr()
    assert resolver.main(["ai"]) == 0
    assert capsys.readouterr().out.strip() == "/shows/ai"
    assert resolver.main(["--list"]) == 0

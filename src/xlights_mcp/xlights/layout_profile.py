"""Layout profile: which props of a show play which role in a song.

A profile is proposed from the show's xlights_rgbeffects.xml, corrected once by the user and saved as
``layout_profile.json`` beside the layout. Song tools ask it "which models play this role?" instead of
using one house's prop names. Names, display type, grid size and position all count: names alone lie
(a "Matrix" can be a window, a "Tree" can be a mega tree or a 50-pixel mini).
"""

from __future__ import annotations

import json
import re
import xml.etree.ElementTree as ET
from dataclasses import dataclass, field
from pathlib import Path

from xlights_mcp.xlights.models import _is_head_channel_name

PROFILE_NAME = "layout_profile.json"

ROLES = [
    "mega_tree", "topper", "matrix_story", "matrix_lyrics", "matrix_video", "singers", "outline", "icicles",
    "arches", "canes", "trees_mini", "trees_flat", "trees_spiral", "tree_stars", "stars", "snowflakes",
    "spinners", "stakes", "poles", "spheres", "presents", "floods", "matrix_other", "moving_heads", "whole_house",
]

# Base layout row -> (role, how to pick from the role). The base build writes these rows; map_sequence
# copies each onto the layout's rows. "first" = the role's first entry, "all" = every entry.
BASE_ROWS = {
    "Matrix 2": ("matrix_video", "first"),
    "Lyrics Matrix": ("matrix_lyrics", "first"),
    "Matrix": ("matrix_story", "first"),
    "Mega Tree": ("mega_tree", "first"),
    "Mega Topper": ("topper", "first"),
    "Trees": ("trees_flat", "all"),
    "Trees Stars": ("tree_stars", "all"),
    "Pixel Forest": ("stakes", "first"),
    "Arches": ("arches", "all"),
    "Stars": ("stars", "all"),
    "House Outline": ("outline", "all"),
    "Icicles": ("icicles", "all"),
    "FloodLights": ("floods", "all"),
    "SS Spinner": ("spinners", "model"),
    "SS Snowflake": ("snowflakes", "model"),
}
# Words that say a group is meant for a role
ROLE_WORDS = {
    "outline": ("outline", "eave", "roof"), "icicles": ("icicle",), "arches": ("arch",), "canes": ("cane",),
    "trees_mini": ("tree",), "trees_flat": ("flat",), "trees_spiral": ("spiral",), "tree_stars": ("star",),
    "stars": ("star",), "snowflakes": ("flake",), "spinners": ("spinner",), "stakes": ("stake", "forest"),
    "poles": ("pole",), "spheres": ("sphere",), "presents": ("present", "gift"), "floods": ("flood",),
}
# The four base singers, filled from the profile's singers by voice
# "all" rows first: with only one or two singing props, they sing every word.
BASE_SINGERS = {
    "Singing bulb Red (Left)": "all",
    "Singing bulb Green (Right)": "all",
    "Singing Tree Male": "male",
    "Singing Tree Female": "female",
}

# Families: a group may serve a role when nearly all its members are the same family of prop.
FAMILY = {
    "mega_tree": "tree", "trees_mini": "tree", "trees_flat": "tree", "trees_spiral": "tree",
    "topper": "star", "tree_stars": "star", "stars": "star",
    "matrix_story": "matrix", "matrix_lyrics": "matrix", "matrix_video": "matrix", "matrix_other": "matrix",
    "outline": "line", "icicles": "line", "floods": "flood",
    "snowflakes": "flake", "spinners": "flake",
}
# Roles a single big prop plays (no group): the biggest one goes first
SINGLE_ROLES = {"mega_tree", "topper", "matrix_story", "matrix_lyrics", "matrix_video"}
GROUP_ROLES = {"outline", "icicles", "arches", "canes", "trees_mini", "trees_flat", "trees_spiral", "tree_stars",
               "stars", "snowflakes", "spinners", "stakes", "poles", "spheres", "presents", "floods"}

_WHOLE_HOUSE = re.compile(r"\b(everything|whole house|whole yard|entire|all)\b")
_WHOLE_HOUSE_NOT = re.compile(r"\b(no|minus|without|except|not|override)\b")


@dataclass
class Prop:
    name: str
    display_as: str
    width: int
    height: int
    pixels: int
    x: float
    y: float
    faces: list[str] = field(default_factory=list)
    role: str = "other"
    why: str = ""

    @property
    def grid(self) -> list[int]:
        return [self.width, self.height]


def _int(a: dict, *keys: str, default: int = 0) -> int:
    for k in keys:
        if a.get(k) not in (None, ""):
            try:
                return int(float(a[k]))
            except ValueError:
                pass
    return default


def _grid(a: dict) -> tuple[int, int, int]:
    """(width, height, pixels) of a model's buffer, close enough to size pictures for."""
    kind = a.get("DisplayAs", "")
    strings = _int(a, "NumStrings", "parm1", default=1)
    nodes = _int(a, "NodesPerString", "parm2", default=0)
    strands = max(1, _int(a, "StrandsPerString", "parm3", default=1))
    if "Matrix" in kind or kind.startswith("Tree"):
        lines, per_line = strings * strands, max(1, nodes // strands)
        vertical = not kind.endswith("Matrix") or kind.startswith("Vert") or \
            a.get("Vertical", "false").lower() == "true"
        w, h = (lines, per_line) if vertical else (per_line, lines)
        return w, h, strings * nodes
    if kind == "Custom":
        px = _int(a, "PixelCount")
        if not px and a.get("CustomModelCompressed"):
            px = a["CustomModelCompressed"].count(";") + 1
        elif not px and a.get("CustomModel"):
            px = len(re.findall(r"\d+", a["CustomModel"]))
        return _int(a, "CustomWidth", default=1), _int(a, "CustomHeight", default=1), px
    if kind == "Cube":
        w, h, d = _int(a, "CubeWidth", default=1), _int(a, "CubeHeight", default=1), _int(a, "CubeDepth", default=1)
        return w, h, w * h * d
    if kind == "Arches":
        px = _int(a, "NumArches", "parm1", default=1) * _int(a, "NodesPerArch", "parm2")
        return px, 1, px
    if kind == "Window Frame":
        px = _int(a, "TopNodes") + _int(a, "BottomNodes") + 2 * _int(a, "SideNodes")
        return px, 1, px
    px = strings * nodes if nodes else _int(a, "PixelCount")
    return px, 1, px


def _has(name: str, *words: str) -> bool:
    return any(w in name for w in words)


def _classify(p: Prop) -> tuple[str, str]:
    """(role, reason) for one model, from its type first and its name second."""
    n, t = p.name.lower(), p.display_as
    if t.startswith("Dmx") and "head" in t.lower():
        return "moving_heads", "DMX moving head"
    if t.startswith("Dmx") or _is_head_channel_name(p.name):
        return "skip", "DMX channel row"
    if _has(n, "virtual"):
        return "skip", "virtual copy of another model"
    if p.faces and t == "Custom" and "matrix" not in n and (not _has(n, "tree") or _has(n, "sing")):
        return "singers", "has a singing face"
    if t.startswith("Tree") or (t == "Custom" and _has(n, "tree") and not _has(n, "star")):
        if _has(n, "mega") or (t.startswith("Tree") and p.pixels >= 1000 and p.height >= 40):
            return "mega_tree", "big tree"
        if _has(n, "spiral"):
            return "trees_spiral", "spiral tree"
        if _has(n, "flat"):
            return "trees_flat", "flat tree"
        return "trees_mini", "small tree"
    if t == "Star" or _has(n, "star"):
        if _has(n, "mega", "topper"):
            return "topper", "star named mega/topper"
        return "stars", "star"
    if t == "Arches" or _has(n, "arch"):
        return "arches", "arch"
    if t == "Icicles" or _has(n, "icicle"):
        return "icicles", "icicles"
    if t == "Candy Canes" or _has(n, "cane"):
        return "canes", "candy cane"
    if _has(n, "spinner", "wreath", "ornament"):
        return "spinners", "spinner"
    if _has(n, "flake"):
        return "snowflakes", "snowflake"
    if _has(n, "flood"):
        return "floods", "flood"
    if _has(n, "stake", "forest"):
        return "stakes", "stake / pixel forest"
    if _has(n, "pole"):
        return "poles", "pole"
    if t == "Sphere" or _has(n, "sphere", "ball"):
        return "spheres", "sphere"
    if _has(n, "present", "gift", "cube", "box"):
        return "presents", "present"
    if "Matrix" in t or (t == "Custom" and _has(n, "matrix", "tv", "screen", "p5", "p10")):
        return "matrix_other", "matrix"
    if t == "Window Frame" or _has(n, "outline", "eave", "roof", "gutter", "window", "door", "garage", "rail",
                                   "house", "vertical", "horizontal", "porch", "column"):
        return "outline", "line along the house"
    return "other", "no role matched"


def read_layout(rgbeffects: Path) -> tuple[list[Prop], dict[str, list[str]]]:
    """Props (active, pixel models) and groups with nested groups resolved to model names."""
    root = ET.parse(rgbeffects).getroot()
    props: list[Prop] = []
    models = root.find("models")
    for m in (models if models is not None else []):
        a = m.attrib
        if a.get("Active", "1") == "0" or a.get("DisplayAs") == "Image":
            continue
        w, h, px = _grid(a)
        props.append(Prop(
            name=a.get("name", ""), display_as=a.get("DisplayAs", ""), width=w, height=h, pixels=px,
            x=float(a.get("WorldPosX", 0) or 0), y=float(a.get("WorldPosY", 0) or 0),
            faces=[f.get("Name", "") for f in m.findall("faceInfo") if f.get("Name")],
        ))
    raw: dict[str, list[str]] = {}
    groups = root.find("modelGroups")
    for g in (groups if groups is not None else []):
        raw[g.get("name", "")] = [x.strip() for x in g.get("models", "").split(",") if x.strip()]

    names = {p.name for p in props}

    def resolve(gname: str, seen: set[str]) -> list[str]:
        out: list[str] = []
        for member in raw.get(gname, []):
            base = member.split("/")[0]
            if member in raw and member not in seen:
                out += resolve(member, seen | {member})
            elif base in names and base not in out:
                out.append(base)
        return list(dict.fromkeys(out))

    return props, {g: resolve(g, {g}) for g in raw}


def _is_whole_house(name: str) -> bool:
    n = name.lower().replace("_", " ")
    return bool(_WHOLE_HOUSE.search(n)) and not _WHOLE_HOUSE_NOT.search(n)


def _pick_matrices(props: list[Prop], notes: list[str]) -> None:
    mats = [p for p in props if p.role == "matrix_other" and p.width >= 12 and p.height >= 8]
    if not mats:
        return
    named = [p for p in mats if _has(p.name.lower(), "lyric", "tv", "sign", "text", "p5", "p10")]
    if named:
        best = max(named, key=lambda p: p.pixels)
        best.role, best.why = "matrix_lyrics", "matrix named for text"
        mats.remove(best)
    if mats:
        best = max(mats, key=lambda p: p.pixels)
        best.role, best.why = "matrix_story", "largest matrix"
        mats.remove(best)
    wide = [p for p in mats if p.width / p.height >= 2.5]
    if not named and wide:
        best = max(wide, key=lambda p: p.pixels)
        best.role, best.why = "matrix_lyrics", "wide matrix"
        mats.remove(best)
    video = [p for p in mats if p.width * p.height >= 600]
    if video:
        best = min(video, key=lambda p: (abs(p.width / p.height - 16 / 9), -p.pixels))
        best.role, best.why = "matrix_video", "matrix closest to 16:9"
    else:
        notes.append("matrix_video: no second matrix of 600+ pixels; the music video is left out.")


def _pick_singers(props: list[Prop]) -> list[dict]:
    out = []
    # Props named for singing come first, then left to right
    rank = lambda p: (not _has(p.name.lower(), "sing", "bulb", "face", "carol", "choir"), p.x)  # noqa: E731
    for p in sorted((p for p in props if p.role == "singers"), key=rank):
        n = p.name.lower()
        voice = "female" if _has(n, "female", "woman", "girl", "lady") else \
            "male" if re.search(r"\b(male|man|boy|guy)\b", n) else "all"
        out.append({"name": p.name, "face": p.faces[0], "voice": voice})
    return out


def _best_groups(role: str, members: list[Prop], props_by: dict[str, Prop],
                 groups: dict[str, list[str]]) -> list[str]:
    """Fewest groups that cover the role's props, each made almost only of that family; else the models."""
    want = {p.name for p in members}
    fam = FAMILY.get(role, role)

    def family(name: str) -> str:
        r = props_by[name].role
        return FAMILY.get(r, r)

    words = ROLE_WORDS.get(role, ())
    cands = []
    for g, ms in groups.items():
        if len(ms) < 2 or _is_whole_house(g):
            continue
        same = sum(family(m) == fam for m in ms)
        cover = len(want & set(ms))
        named = any(w in g.lower() for w in words)
        # A group named for the role may carry a few other props (floods + big bulbs)
        if cover >= 2 and (same / len(ms) >= 0.8 and cover / len(ms) >= 0.5 or named and cover / len(ms) >= 0.3):
            cands.append((g, set(ms), named, same - len(ms)))
    rows: list[str] = []
    left = set(want)
    while left and cands:
        # Named for the role first, then the most props still uncovered, then the smallest group
        # then the plainest name, the fewest props of another family, the smallest group
        g, ms, _, alien = max(cands, key=lambda c: (len(left & c[1]) >= 2 and c[2], len(left & c[1]),
                                                    -len(c[0].split()), c[3], -len(c[1])))
        if len(left & ms) < 2:
            break
        rows.append(g)
        left -= ms
        cands = [c for c in cands if c[0] != g]
    px = {g: sum(props_by[m].pixels for m in groups[g] if m in want) for g in rows}
    rows.sort(key=lambda g: -px[g])
    return rows + [p.name for p in members if p.name in left]


def _largest(members: list[Prop]) -> str:
    """The biggest prop; among equal twins, the one in the middle."""
    top = max(p.pixels for p in members)
    twins = sorted((p for p in members if p.pixels == top), key=lambda p: p.x)
    return twins[len(twins) // 2].name


def propose_profile(show_folder: Path) -> dict:
    """Propose a layout profile from the show's layout. Nothing is written."""
    rgb = Path(show_folder) / "xlights_rgbeffects.xml"
    props, groups = read_layout(rgb)
    notes: list[str] = []
    for p in props:
        p.role, p.why = _classify(p)
    _pick_matrices(props, notes)
    # Flat trees' stars: stars named after the flat trees
    stems = {re.sub(r"[\W\d_]+$", "", p.name.lower()) for p in props if p.role == "trees_flat"}
    for p in props:
        n = p.name.lower()
        if p.role == "stars" and (any(s and n.startswith(s) for s in stems) if stems else "tree" in n):
            p.role, p.why = "tree_stars", "star named after the small trees"
    by = {p.name: p for p in props}

    roles: dict = {}
    for role in ROLES:
        members = [p for p in props if p.role == role]
        if role == "singers":
            roles[role] = _pick_singers(props)
        elif role == "moving_heads":
            roles[role] = [p.name for p in members]
        elif role == "whole_house":
            wh = [g for g in groups if _is_whole_house(g)]
            roles[role] = max(wh, key=lambda g: len(groups[g])) if wh else ""
            if not wh:
                notes.append("whole_house: no group found; whole-house moments go on each prop instead.")
        elif role in SINGLE_ROLES:
            members.sort(key=lambda p: -p.pixels)
            if role == "topper" and roles.get("mega_tree"):
                # The topper is the star nearest above the main mega tree
                tree = by[roles["mega_tree"][0]["name"]]
                members.sort(key=lambda p: abs(p.x - tree.x))
            roles[role] = [{"name": p.name, "grid": p.grid} for p in members]
        elif members:
            roles[role] = _best_groups(role, sorted(members, key=lambda p: -p.pixels), by, groups)
        else:
            roles[role] = []
    for role in ROLES:
        if not roles[role] and role not in ("whole_house", "matrix_video"):
            notes.append(f"{role}: nothing found.")
    unassigned = sorted(p.name for p in props if p.role == "other")
    return {
        "show_folder": str(show_folder),
        "roles": roles,
        "skip": [],
        "unassigned": unassigned,
        "largest": {r: _largest([p for p in props if p.role == r]) for r in GROUP_ROLES
                    if any(p.role == r for p in props)},
        "why": {p.name: f"{p.role}: {p.why}" for p in props if p.role not in ("other", "skip")},
        "notes": notes,
    }


def profile_to_base_map(profile: dict) -> tuple[dict, list[str]]:
    """Base layout row -> this layout's row(s). Returns (map, dropped rows with the reason)."""
    roles, skip = profile["roles"], set(profile.get("skip", []))
    out: dict = {}
    dropped: list[str] = []

    def names(entries) -> list[str]:
        return [e["name"] if isinstance(e, dict) else e for e in entries if
                (e["name"] if isinstance(e, dict) else e) not in skip]

    for row, (role, how) in BASE_ROWS.items():
        got = names(roles.get(role, []))
        if not got and role == "trees_flat":
            got = names(roles.get("trees_mini", []))
        if not got:
            dropped.append(f"{row}: no {role} in the layout")
            continue
        if how == "model":
            out[row] = profile.get("largest", {}).get(role) or got[0]
        else:
            out[row] = got[0] if how == "first" or len(got) == 1 else got
    singers = [s for s in roles.get("singers", []) if s["name"] not in skip]
    # Voice matches first, then the rest of the singers in row order
    picks: dict[str, str] = {}
    for row, voice in BASE_SINGERS.items():
        pick = next((s for s in singers if s["voice"] == voice and s["name"] not in picks.values()), None)
        if pick:
            picks[row] = pick["name"]
    for row in BASE_SINGERS:
        if row not in picks:
            pick = next((s for s in singers if s["name"] not in picks.values()), None)
            if pick:
                picks[row] = pick["name"]
            else:
                dropped.append(f"{row}: no singing prop left")
    out.update({row: picks[row] for row in BASE_SINGERS if row in picks})
    return out, dropped


def load_profile(show_folder: Path) -> dict | None:
    f = Path(show_folder) / PROFILE_NAME
    return json.loads(f.read_text(encoding="utf-8")) if f.exists() else None


def save_profile(show_folder: Path, profile: dict) -> Path:
    f = Path(show_folder) / PROFILE_NAME
    f.write_text(json.dumps(profile, indent=1), encoding="utf-8")
    return f


def role_models(show_folder: Path, role: str, default: list[str] | None = None) -> list[str]:
    """Rows that play ``role`` in this show, from its saved profile; ``default`` when there is none."""
    prof = load_profile(show_folder)
    if not prof:
        return list(default or [])
    skip = set(prof.get("skip", []))
    entries = prof["roles"].get(role, [])
    if isinstance(entries, str):
        entries = [entries] if entries else []
    return [n for n in (e["name"] if isinstance(e, dict) else e for e in entries) if n not in skip]

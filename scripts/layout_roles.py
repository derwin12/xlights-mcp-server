"""Propose, show or save a show folder's layout profile (which props play which role in a song).

    python scripts/layout_roles.py <show folder>                 # print the proposal, write nothing
    python scripts/layout_roles.py <show folder> --save          # save layout_profile.json beside the layout
    python scripts/layout_roles.py <show folder> --map out.json  # base-layout map for map_sequence.py
    python scripts/layout_roles.py <show folder> --compare scripts/maps_ai_to_production.json
    python scripts/layout_roles.py <show folder> --role arches   # rows for one role (saved profile)

An existing layout_profile.json is never overwritten without --force: it holds the user's corrections.
"""

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from xlights_mcp.xlights.layout_profile import (  # noqa: E402
    PROFILE_NAME, load_profile, profile_to_base_map, propose_profile, role_models, save_profile)


def _show(v) -> str:
    if isinstance(v, list):
        return ", ".join(e["name"] + (f" {e['grid'][0]}x{e['grid'][1]}" if "grid" in e else "")
                         + (f" ({e['voice']})" if "voice" in e else "") if isinstance(e, dict) else e for e in v)
    return str(v)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("show", type=Path)
    ap.add_argument("--save", action="store_true")
    ap.add_argument("--force", action="store_true", help="replace a saved profile")
    ap.add_argument("--map", type=Path, help="write the base-layout map here")
    ap.add_argument("--compare", type=Path, help="hand-written base map to check the proposal against")
    ap.add_argument("--role")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()

    if a.role:
        print("\n".join(role_models(a.show, a.role)))
        return 0
    saved = load_profile(a.show)
    prof = saved if saved and not a.save else propose_profile(a.show)
    if a.json:
        print(json.dumps(prof, indent=1))
    else:
        print(f"{'saved' if prof is saved else 'proposed'} profile for {a.show}")
        for role, v in prof["roles"].items():
            if v:
                print(f"  {role:14} {_show(v)}")
        for n in prof.get("notes", []):
            print(f"  note: {n}")
        if prof.get("unassigned"):
            print(f"  no role ({len(prof['unassigned'])}): {', '.join(prof['unassigned'])}")

    base, dropped = profile_to_base_map(prof)
    for d in dropped:
        print(f"  dropped: {d}")
    if a.compare:
        want = json.loads(a.compare.read_text(encoding="utf-8"))
        hit = 0
        for row, target in want.items():
            t = set(target if isinstance(target, list) else [target])
            g = base.get(row)
            got = set(g if isinstance(g, list) else [g] if g else [])
            ok = t == got
            hit += ok
            if not ok:
                print(f"  MISS {row}: map {sorted(t)}  proposal {sorted(got) or '-'}")
        print(f"  agrees with {hit} of {len(want)} map entries")
    if a.map:
        a.map.write_text(json.dumps(base, indent=1), encoding="utf-8")
        print(f"  wrote {a.map}")
    if a.save:
        if saved and not a.force:
            print(f"  {PROFILE_NAME} exists (holds your corrections); --force to replace it")
            return 1
        print(f"  saved {save_profile(a.show, prof)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

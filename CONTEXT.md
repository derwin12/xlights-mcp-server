# Session Context

## Current Task
Vendor mapping: improving the generic matcher (skill `.claude/skills/vendor-mapping`, app EasyMapper at H:\GitHubProjects\seqmapper) by reviewing one vendor song at a time on E:\2023\ShowFolder3D; last song EFL Bluey (E:\__ORIGINALSEQ\EFL Bluey-Theme-Song-Remix2.xsqz).

## Key Decisions
- Engine stays generic; per-show choices in `<show>/show_mapping.json`; app matcher.py = exact copy of map_vendor.py.
- Every matcher change: `tools/compare.py` over all test songs (nothing else may get worse) + pytest; ask before rules that darken props.
- Releases (v* tag -> GitHub Actions -> EasyMapper.exe) held until the user finishes testing (v0.2.1 is out).

## Next Steps
- Keep reviewing songs in the app (start it: `backend\.venv\Scripts\seqmapper.exe`, open http://127.0.0.1:8765).
- Release v0.2.2 when the user says (blink, group order, render-check fix are on main).
- Older: KISS branch kiss-rock-and-roll-all-nite not merged; remote_falcon/ and kiss_demon/ uncommitted.

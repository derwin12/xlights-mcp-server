---
name: vendor-mapping-skill
description: "Vendor-mapping engine (skill) + EasyMapper app: where everything lives, how the review loop runs, and the user's mapping decisions"
metadata:
  node_type: memory
  type: project
  originSessionId: 382bd30b-d973-46ea-86e8-b3eb397e6b29
  modified: 2026-12-18T03:25:36.496Z
---

Generic vendor-sequence -> any-layout mapper, started 2026-12-17. No layout names in the code: per-show choices live in `<show>/show_mapping.json`.

**Where it lives**
- Skill: `.claude/skills/vendor-mapping/` in xlights-mcp-server (`scripts/map_vendor.py`, `SKILL.md` decision tree). Pushed straight to `main`.
- App **EasyMapper** (user's name; repo github.com/derwin12/EasyMapper, public; local folder `H:\GitHubProjects\seqmapper`, Python package still `seqmapper`). `backend/seqmapper/matcher.py` must stay an exact copy of `map_vendor.py` (compare ignoring CRLF; the skill file gets CRLF on checkout).
- App runs at http://127.0.0.1:8765 (`backend\.venv\Scripts\seqmapper.exe`); restart it after a matcher change. Desktop build `packaging/build_app.py` -> `dist/EasyMapper.exe`; releases = push a `v*` tag (GitHub Actions). Released v0.2.0, v0.2.1; user said hold the next release while testing.
- Review tools in the repo: `tools/look.py <package> --layout ...` (every vendor row -> targets) and `tools/compare.py --layout ...` (old vs new matcher over `tools/songs.txt`, git-ignored). Docs: `docs/DEVELOPING.md`.

**Review loop:** user opens one vendor song in the app on `E:\2023\ShowFolder3D`, says what is off; fix generically in map_vendor.py, copy to matcher.py, run compare.py (nothing else may get worse), pytest, update SKILL.md, restart app. Commit/push/release only when asked.

**User decisions:** moving heads straight map only; ignore vendor props with no counterpart; same product to same product; OVERRIDE group = bottom of master view, never takes a vendor background "All"; lines by measured direction (railings never verticals); singers by male/female (Nelly female, Nellis male in show_mapping.json); a singing matrix is a matrix; inverted trees, spheres named "tree", "Matrix L Candy Cane" = cane; helpers (no controller, outside main view, in no group: YardStick) skipped; no trees on presents; a group of parts that finds the layout's same group is not also spread onto other props even if they go dark; every group above single props, Override groups last; rank rows by effect count (time-covered tested worse). Per-song edits from the app are kept in show_mapping.json "songs".

**Why:** the user wants a generic engine other MCP users and xLights users can run, possibly ported to C++ in xLights later.
**How to apply:** never hard-code a show's names; ask before rules that darken props. Related: [[qa-to-production-mapping]], [[review-video-new-player]].

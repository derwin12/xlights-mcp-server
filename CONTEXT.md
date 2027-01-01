# Session Context

## Current Task
Aerosmith "Dream On" (2026) is finished in E:\2023\ShowFolder3D (review render v3): 8-bit guitarists, psychedelic bands, blackouts before the drops. Scripts: `scripts/stories/scenes/dream_*.py`, rebuild with `dream_build_prod.sh`.

## Key Decisions
- Drops: black, white only on the hit itself, then neon pairs; neon beds under the thin chases; quiet parts at 80 % (`dream_lift.py`).
- The radio sign's effects sit on submodel rows, outside the whole-house group: cut them for blackouts and the end fade.
- Vendor mapping is parked (skill `vendor-mapping`, app EasyMapper): engine stays generic, per-show choices in `<show>/show_mapping.json`.

## Next Steps
- xLights branch (proposed, not started; source in H:\XlightsSourceDir\xLights): `"camera"` on `exportVideoPreview`, then a `housePreview` command.
- Optional for Dream On: HD render + YouTube upload (ask first); v2 copies end in `.old20261219204014`.
- Older: EasyMapper v0.2.2 release when the user says; KISS branch not merged; other uncommitted song scripts in the tree.

# Session Context

## Current Task
Singing ghost projector videos (skill `singing-ghosts`, `scripts/ghost_singers.py`, pushed on `painted-projection`). Ghostbusters with hunter + diva is done: `F:/ShowFolderAI/SongWork/ghostbusters_ghosts/ghostbusters_hunter_diva.mp4`; user approved the 19 s test, full song not reviewed yet.

## Key Decisions
- Jaw rig on stills, mostly mid mouth positions, no harsh motion. Cast per song: bride, groom, hunter, diva; draw candidates, user picks.
- Words can come from an old sequence's lyric tracks (`from_xsq.py` in that folder) instead of transcribing.
- Projector videos stay unmasked; the mask is laid over live in FPP. Free Cloudflare pictures reset 7 pm EST; `--model local` has no limit.

## Next Steps
- Ghosts: fit to the house (narrow width, `projection_crop.py`) and test brightness; optional drift-in / look at each other / smoke ending; then lyric-track reading in the script and an MCP tool that starts a render and reports progress. `F:/ShowFolder_GhostSing` not yet opened in xLights.
- Painted videos: user tests the six in `Projection/For FPP` and the `Projection/Narrow test` set on the house; then cut the others and decide on the other 292.
- Uncommitted: `nyd_*` scripts, `projection_crop.py`, `comfy_local.py`, streamdeck, others. Older: xLights `housePreview` idea, EasyMapper v0.2.2, KISS branch not merged.

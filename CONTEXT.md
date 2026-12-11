# Session Context

## Current Task
Boney M "Rivers of Babylon" built straight into production (first song with no QA stage): `E:\2023\ShowFolder3D\Boney M - Rivers of Babylon (2026).xsq`, review render v6 in HousePreviewVideos. Skill renamed video-to-house-show -> youtube-to-sequence and made single-target-show.

## Key Decisions
- Rebuild everything with `F:\ShowFolderAI\SongWork\Boney-M-Rivers-Of-Babylon\build_prod.sh` (map -> stories `rob_*.py` -> side VU, Kaleidoscope Jewels, sphere cycles, lead/backing split, gnome submodel colours).
- Video now goes on Matrix Garage Left (maps_ai_to_production.json swapped); no wave looks on the icicles; gnome colours via submodels (gnome_colors.py), no layout states.
- New tools: put_shader, add_sphere_cycles, add_side_vu, split_lead_backing, mark_backing_lyrics, set_faces --track, lyric_edit --hold WORD@T.

## Next Steps
- YouTube: all 11 (2026) previews + Popcorn + Snow in San Diego are up (2026-12-11). 10 earlier songs are rendered + staged in `YouTube Uploads` (.mp4 + .txt) but hit the channel's ~15/day upload cap: Pretty Baby, Carly Rae, Choosin Texas, Fast Car, Brightside, Friends In Low Places, Thunder Rolls, Pentatonix, Hit The Road Jack, Patient Zero. User uploads them in Studio, then `python scripts/youtube_upload.py --fill "E:\2023\ShowFolder3D\HousePreviewVideos\YouTube Uploads"`. Skip Happy Boy, Spin Me Round.
- Optional: retime the bridge's first line (sung from ~105 s, our words start ~109.8 s).
- User to review the gnome colours / lead-vs-backing singing; all work is uncommitted (commit when asked).

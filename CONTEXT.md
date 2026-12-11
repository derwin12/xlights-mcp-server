# Session Context

## Current Task
Boney M "Rivers of Babylon" built straight into production (first song with no QA stage): `E:\2023\ShowFolder3D\Boney M - Rivers of Babylon (2026).xsq`, review render v6 in HousePreviewVideos. Skill renamed video-to-house-show -> youtube-to-sequence and made single-target-show.

## Key Decisions
- Rebuild everything with `F:\ShowFolderAI\SongWork\Boney-M-Rivers-Of-Babylon\build_prod.sh` (map -> stories `rob_*.py` -> side VU, Kaleidoscope Jewels, sphere cycles, lead/backing split, gnome submodel colours).
- Video now goes on Matrix Garage Left (maps_ai_to_production.json swapped); no wave looks on the icicles; gnome colours via submodels (gnome_colors.py), no layout states.
- New tools: put_shader, add_sphere_cycles, add_side_vu, split_lead_backing, mark_backing_lyrics, set_faces --track, lyric_edit --hold WORD@T.

## Next Steps
- YouTube: Boney M uploaded by hand (2026-12-11). Future uploads: right-click the .mp4 > Send to > YouTube upload (`scripts/youtube_upload.py`, reads the .txt beside it); needs `%APPDATA%\xlights-youtube\client_secret.json` once.
- Optional: retime the bridge's first line (sung from ~105 s, our words start ~109.8 s).
- User to review the gnome colours / lead-vs-backing singing; all work is uncommitted (commit when asked).

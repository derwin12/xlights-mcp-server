---
name: fit-story-pictures
description: Story rows play on any matrix size via full-matrix Scale To Fit pictures (fit_story_pictures.py), not .mov videos (user 2026-12-07)
metadata:
  type: project
---
User idea 2026-12-07: make each story picture the size of the matrix with a transparent background and 'Scale To Fit'
instead of baking story rows into Videos/*.mov. `scripts/fit_story_pictures.py SEQ` (sequence closed in xLights) is now
the last production step in youtube-to-sequence and refresh_story_songs.py.

- Scale To Fit makes xLights ignore Start/End Scale, and % offsets step 1%, so slides/hops/pops are drawn into an
  embedded frame series (<Image><Frame time=25>png</Frame>), supported from xLights 2026.21.
- Trial: E:/2023/ShowFolder3D/Garth Brooks - Friends In Low Places v2.xsq - own layout bit-exact except 0.1-0.3 s pop
  zooms; singing matrix 1L bit-exact; a different aspect matrix squashes the scene (same as the old Video effect).

**Why:** the .mov files existed only so other people's matrix sizes work; pictures embed in the .xsq, no media to ship.
**How to apply:** run fit_story_pictures.py on every finished song; never story_to_video_layer.py for new songs.

---
name: feedback-story-video-format
description: "SUPERSEDED 2026-12-07 by fit_story_pictures.py (no story videos). Story-layer videos (Video effect on matrices/trees) are 1x uncompressed RGB .mov, not 2x ProRes; must play on iPad"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 6e15ea86-2fa0-40b2-9bf5-da19c47bbdfd
  modified: 2026-12-03T20:55:23.975Z
---

Story videos made by scripts/story_to_video_layer.py are written at the model's own size (1x) as uncompressed
rawvideo rgb24 .mov (setsar=1, progressive), like Pixel Pro Displays packages ship raw .avi at 1x.

**Why:** user cares about .xsqz package size (2026-12-03). 2x ProRes 4444 = 164 MB zipped for Snow in San Diego's 12
videos; 1x raw RGB = ~17 MB zipped and bit-exact. iPad support is required (AVFoundation only), which rules out
lossless H.264 RGB / FFV1 / mkv; HEVC/H.264 4:2:0 smeared LED colours in tests.

**How to apply:** keep --scale 1 raw RGB for story videos; the user rebuilds the .xsqz package themselves in xLights.
Old 2x ProRes copies of Snow in San Diego are in E:\2023\ShowFolder3D\Videos\_prores2x_backup. iPad playback of raw
.mov was not yet confirmed on a device.

**Superseded 2026-12-07:** story rows are no longer baked to .mov - `fit_story_pictures.py` makes the pictures
full-matrix Scale To Fit (see [[fit-story-pictures]]). Keep this only for songs still carrying old story videos.

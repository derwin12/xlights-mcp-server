---
name: feedback-video-files-as-downloaded
description: Song videos stay exactly as downloaded (720p is enough) - crops / start offsets go in the Video effect, never a re-encoded file
metadata:
  type: feedback
---

2026-12-02: "the youtube videos should just be left as downloaded" and "720p is more than enough".

**Why:** the user wants the original files; framing belongs in the sequence.

**How to apply:** download 720p (yt_dlp 136+140), copy into the show Videos folders untouched; black bars and the
matrix shape via `scripts/fit_video_crop.py` (crop % in the Video effect, bars found with cropdetect); a late start via
E_TEXTCTRL_Video_Starttime. Production Matrix Garage Right is 66x44 (3:2) since 2026-12-02. Related:
[[feedback-song-file-naming]].

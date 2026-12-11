---
name: youtube-upload-api
description: "House previews go to YouTube via scripts/youtube_upload.py (Data API), not the browser; signed in to channel \"xLights Sequence Previews\""
metadata:
  node_type: memory
  type: project
  originSessionId: 3ba123b0-90f3-4b0d-9056-87fd4f2c67dc
  modified: 2026-12-11T19:44:47.794Z
---

Since 2026-12-11 YouTube uploads of house previews use `scripts/youtube_upload.py` (or right-click > Send to > YouTube upload). It reads the .txt beside the .mp4 (TITLE/DESCRIPTION/TAGS/SETTINGS) and uploads private by default. OAuth client + token live in `%APPDATA%\xlights-youtube\`; channel is "xLights Sequence Previews". Uploads log to uploads.log there.

**Why:** Claude in Chrome (Brave) file upload caps at 10 MB; previews are ~300 MB, so the browser route needed the user to pick the file.
**How to apply:** after making a preview + .txt in `HousePreviewVideos\YouTube Uploads`, upload with the script; unverified Cloud project forces private, the user flips to public in Studio. ~6 uploads/day quota (10k units, 1,600 per upload - a budget, not a count). Past that the user uploads in Studio and `--fill FOLDER` sets the metadata. The channel itself also caps uploads at ~15/day (Studio + API together; hit on 2026-12-11) - spread big batches over days. Watch for wrong-file picks in Studio (Snowman went up twice instead of Text Me on 2026-12-11). Descriptions end with the xlightsseq.com / buymeacoffee tip line (see youtube-to-sequence step 7).

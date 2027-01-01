---
name: roofline8-sequence-prefix
description: Sequences built from the 8-head roofline PRO video channel get that channel's short prefix
metadata:
  type: feedback
---

Name sequences made from the 8-head roofline PRO Display video channel with the channel's short prefix (`<PREFIX>_<title> vN`, prefix kept in local memory).

**Why:** User wants them grouped and distinguishable from other sources' sequences.
**How to apply:** Use the prefix in the `video_beams_to_xsq.py` name argument; keep a new name per revision. Todo list of 81 PRO videos: `test_videos/PRO_VIDEOS_TODO.md`. See [[video-beam-to-moving-head-project]].

Duplicate uploads on the channel: use the most recent one (user rule, 2026-10-04); only duplicate found: Lady Gaga "Killah" (older YG_3OOsA9hA has no audio, skipped).

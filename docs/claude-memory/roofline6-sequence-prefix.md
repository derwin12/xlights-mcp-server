---
name: roofline6-sequence-prefix
description: Sequences made from the 6-head roofline rig videos get that source's own short prefix, like the 8-head channel's
metadata:
  type: feedback
---

Name sequences made from the 6-head roofline rig videos `<PREFIX>_<title> vN` with that source's own prefix (kept in local memory).

**Why:** the user keeps each source's sequences distinguishable in the show folder.
**How to apply:** use it in the `video_beams_to_xsq.py` name argument. These videos use the 6-head rig (426..666 step 48, y~180 at 1280x720; MH-2..MH-7) and the teal-lens facing pass (`--pan-mode orient --facing`), see [[video-beam-to-moving-head-project]] and [[roofline8-sequence-prefix]]. The first purchased zip of the reference song had no MH models/effects ("Moving Head sequence sold separately"); the MH version is scored in [[mh-vendor-ground-truth]].

---
name: feedback-tree-overlay-variety
description: Mega tree over-shader layers - user likes the picture scenes but wants more than plain spirals; old-file settings need rescaling
metadata:
  type: feedback
---

2026-12-03 (Mr. Brightside): "I like all the picture items, is there something we can do to change up the simple
spiral effects?" - then asked for both the Mega Tree and the Mega Super Tree.

**Why:** spiral pairs with varied settings still all read as "a spiral again" on the tree.

**How to apply:** each verse slot its own effect, choruses a stronger one (VERSE_FX / CHORUS_FX in
brightside_tree_layers.py; swap_tree_spirals.py for finished songs, after story_to_video_layer.py --unvideo).
Settings copied from the user's older sequences need `_Scale=1` + bigger radii (old files render radii in pixels);
Wave + Spirograph don't read on a 28-wide tree; avoid colours that match the shader underneath. Always render the
export and look at a contact sheet before re-videoing. Second tree gets --swap-colours so it is no copy.
Related: [[feedback_story_video_format]].

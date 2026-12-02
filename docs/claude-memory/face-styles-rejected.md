---
name: feedback-face-styles
description: Singing faces - keep the Ghibli face drawn from the song's video; user rejected photo faces (any method), flat cartoon, retro 8-bit, caricature, and a photo-based Ghibli redraw
metadata:
  type: feedback
---

Pretty Baby (2026-12-01): the user asked for alternatives to the drawn singing face and rejected every one -
- a Ghibli redraw from a colour cover photo (`ghibli_face.py --look alex2`),
- photo-pixel faces: the EP photo at 48x32 with drawn mouths ("mouth shapes were terrible ... and so was eyes closed"), the same with mouths made from the photo's own lip colours, and an IMDb head-on headshot with mouths / eyelids painted at full resolution then reduced ("those are terrible"),
- a flat-outline cartoon, a retro 8-bit sprite, and a soft caricature (big mop, 10-LED mouth).
They chose to "stick with the original": the first Ghibli face drawn from the B&W music video (`--look alex`).

**Why:** none of the alternatives read right to them at LED size; photo faces especially - their mouths and blinks never looked natural.

**How to apply:** for a new singer, draw a ghibli_face.py look from the song's video and stop there; don't offer photo faces or other styles (the scripts for them were deleted). If the user asks for a different style themselves, ask what they have in mind first. Related: [[feedback-storybook-imagery]].

---
name: projection-video-painted
description: TRIAL - enhanced house projection videos with painted, lit 3D-looking scenes (sun, sea, Earth, hourglass, heart, roses, big words) that run from the 2nd floor wall onto the lower roof as one picture. Use when the user asks for the enhanced / painted projector video or wants to compare it with the normal one. For ordinary projection videos, the mask, aiming or batches use the projection-video skill, which this one does not replace.
---

# Painted projection videos (trial beside `projection-video`)

The user asked for this as a separate skill (2026-12-26) in case the test on the house does not work out. **Do not change or replace the
`projection-video` skill or its scripts for it, and never write to `For FPP`.** Rules about file names, H.264, shutters, no lyrics beyond single
words and "black is unlit" are the same: read that skill first. Folders: `python scripts/local_paths.py`.

| File (in `scripts/stories/scenes/`) | What it is |
|---|---|
| `painted_plans.py` | one plan per song: `(start, scene, settings)` |
| `painted_cast.py` | the parts (moon, sun, sea, Earth, bird, heart ..) and the scenes `s_*` |
| `projection_painted.py` | draws a song: `stills`, `part`, `master`, `cut`, `make` |
| `led_paint.py` | the paint kit shared with the matrix and mega tree pictures |
| `dream_projection.py`, `projection_kit.py` | wall, windows, shutters, encoder: shared with `projection-video`, leave alone |

Needs `ffmpeg` on PATH, and `opencv-python-headless`, `numpy`, `Pillow`.

## A song
1. Add a plan. Start each scene about a second before the word it shows. Scenes: `moonsea sunrise tide earth birds stars morning hourglass heart
   tears roses goodbye`. `goodbye` takes `secs` and `text`, `hourglass` takes `secs`.
2. `python projection_painted.py KEY stills OUT.png` (one still per scene, about 10 s) and **look at every one**; add `t1,t2` for the start and
   end of the scenes that build up.
3. `python projection_painted.py KEY part OUT.mp4 20 30` to judge the movement.
4. `python projection_painted.py KEY make` draws the unmasked master, `Projection/Masters/<media name> - no mask.mp4`, and cuts
   `Projection/Painted test/<media name>.mp4` from it. The user copies the second one to the Pi for a test.
   It has the same name as the normal video, so only one of the two can be on the Pi.

## Master and mask
- **Keep the master of every song** (user 2026-12-27). It has the whole picture: no windows cut out, no shutters lit.
- Windows or shutters off on the house: change `OPEN` / `SHUTTERS` in `dream_projection.py`, or pass a mask picture (1920x1080, white is lit), then
  `python projection_painted.py KEY cut [MASK.png] [OUT.mp4]`. The cut lights the shutters and lays the mask over; nothing is drawn again.
- Cut with this script, not `projection_mask.py apply`: that one would leave the shutters dark.
- `stills` or `part` with `master` at the end shows the uncut picture.
- For the FPP mask feature the Pi could play the master itself; its shutters are then plain picture, not lit.

## A new scene
- `s_name(p, t, u, k, C)`: song time, scene time, beat pulse, colours. Inches; y runs DOWN from the eave: wall 0 to 56.5, roof 58 to 96.
- **One picture, not clip-art on a backdrop:** the sky is on the wall and what lies under it on the roof (sea, cloud, hills, sand), lit by the
  same light. The moon and sun leave a path of glitter on the water.
- Figures stand at `LEFT` 31.5 and `RIGHT` 236.5 and stay within 25 inches of it, or the windows cut them.
- **Roof: broad shapes.** Bands of 5 inches or more; thin lines vanish on dark shingles. Words are 24 inches high with the picture darkened behind.
- Draw each figure inside `with p.box(x, y, r)`: that keeps a frame near 0.3 s.
- Hearts, petals and other pointed shapes need a true distance (see `heart`) and a blur, or they get spikes and facets.
- One base colour for the whole song (deep blue, champagne, ice here), a second mood for a few scenes only.

## Status
First song: The End Of The World (`eotw`). Checked as stills on the computer only. **Not yet projected on the house.** After the test, write the
result here (brightness on the roof, what reads from the street) before making more songs.

## Showing it on the xLights house preview
The user added two Custom models to the layout, `Projection Wall` (160x25) and `Projection Roof` (192x40), on no controller. Both play the
**one projector video**, each with its own crop (user 2026-12-27: no separate cut files). Percent, up from the bottom:
- Wall: left 0, right 83, bottom 47, top 68. Roof: left 0, right 100, bottom 32, top 47.
- `python scripts/add_projection_preview.py SEQ.xsq NEW.xsq "Projection/Painted test/<media name>.mp4"` adds both effects.

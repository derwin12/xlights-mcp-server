---
name: projection-video
description: Make, re-mask or fix the house projection-mapping videos (2nd floor siding + lower roof; one silent H.264 mp4 per song for an FPP remote with a projector). Covers planning a song's scenes, checking still pictures, rendering an unmasked master plus the masked Pi file, changing only the mask, the aiming picture and batches. Use when asked for a projection / projector video or backdrop, to add songs to the projection list, to change the projection mask or alignment, or to check or restart a projection batch.
---

# Projection videos (wall + lower roof)

**Folders:** SHOW, AI, QA, WORK and FPP below are this computer's folders. `python scripts/local_paths.py` prints them. To change one, write
`scripts/local_paths.json` (not in the repo), e.g. `{"show": "D:/Lights/MyShow"}`. Never put a drive letter in a script: `import local_paths`.

Everything is in `scripts/stories/scenes/`; run the commands from there. Style rules for projector backdrops are in
`docs/sequencing-rules.md`.

| File | What it is |
|---|---|
| `projection_plans.py`, `projection_plans2.py`, `projection_plans3.py` | one plan per song; `SONGS` holds them all |
| `projection_cast.py`, `projection_cast2.py`, `projection_cast3.py` | walls `w_*`, roofs `r_*`, characters |
| `projection_show.py` | draws one song from its plan |
| `projection_mask.py` | makes the mask, cuts a master with it |
| `projection_batch.py` | master + unmasked Pi file for a list of songs (`--masked` cuts it) |
| `check_plans.py` | every name in a plan exists, scenes in order |
| `dream_projection.py` | geometry, openings, shutters, encoder, aiming picture (and the Dream On video) |
| `../../local_paths.py` | where the show, working files and `For FPP` are; the other files ask it |
| `projection_todo_meta.json`, `projection_local.json` | song files on the show computer; not in the repo. Without the first, `MORE` is empty |

## Rules
- **File name:** the mp4 must have exactly the base name of the song's media file, or the FPP remote never plays it. Take the
  name from the .xsq or the Audio folder, not from pasted text: pasting turns double spaces into one.
- **Keep the shutters** (coloured, pulsing on the beat). Never pass `--no-shutters`.
- **H.264, 1920x1080, 30 fps, no sound.** HEVC was tried and dropped.
- **Pi files are unmasked** (user 2026-12-30): FPP lays the mask over live. Shutters stay drawn in. `--masked` on `projection_batch.py` is
  the old way. Files made before that date in `For FPP` are masked; their unmasked twins are in the masters folder under the same name.
- `Projection/For FPP` holds finished files only. Masters go in the work folder (`MASTERS` in `projection_batch.py`).
- No lyrics in plans, only single cue words. No information messages on the roof.
- Black is unlit. Roof: big bright shapes; thin lines vanish on dark shingles. No strobing, no smiley emoji faces.

## On another computer or house
- Needs `ffmpeg` and `ffprobe` on PATH, and `opencv-python-headless`, `numpy`, `Pillow` (`librosa` only for `beats="audio"`).
- Folders: `local_paths.py` (above). Another song's files are not needed: missing ones are skipped.
- **The wall is one particular house.** Change `WALL`, `OPEN`, `SHUTTERS` and `ROOF` in `dream_projection.py` (inches, from your xLights
  layout) and `GAPS` in `projection_kit.py`; pictures stand at x 31.5 and 236.5 in `projection_show.py`. Then draw the aiming picture.

## A new song
1. Skip it if its mp4 is already in `For FPP`, or its media name is already in `SONGS`.
2. Add a plan. The format is in the docstrings of `projection_show.py` and `projection_plans3.py`: per scene the start, wall,
   roof, pair on the siding, row on the roof, and how it moves (`hop`, `parade`, `swim`, `sway`). Put scene changes on the
   song's own sections. Cues are `word: picture`, shown when the word is sung. Give each song its own colours.
   - `sleigh` is wide: only as the pair on the siding, never in a roof row.
   - `wave` is a sound wave; water is `seawave`.
   - No usable beat track in the sequence: `beats="audio"`.
3. A new character is a function in `projection_cast3.py`: `name(im, x, y, h, t, k)`. It must survive a tiny `h`, because
   pictures grow in from nothing.
4. `python check_plans.py`
5. `python projection_show.py KEY stills OUT.png` and look at every scene and cue. Checking names alone does not find ugly
   or wrong pictures. Add `t1,t2` for chosen times.
6. `python projection_batch.py KEY`

## Painted with AI (the style the user prefers, 2026-12-30)
Done: New Year's Day (`projection_newyear.py`), Pictures Of You (`projection_pictures.py`), Baby Shark (`projection_shark.py`), Be Our Guest (`projection_guest.py`), Its Raining Tacos (`projection_tacos.py`), Youve Got a Friend in Me (`projection_toys.py`, our own toys). Copy the nearest one.
- `<song>_projection_art.py` holds the prompts and paints through `scripts/ai_image.py` (Cloudflare, free daily allowance). Look at a contact sheet;
  repaint with another seed what has a line across the sky or odd shapes.
- **AI paints what stands still, code draws what moves** (`projection_paint.py`: `Ground`, `rockets`, `fall`, `make`), on the sequence's own beats.
- Give each painting its horizon in `Ground`, so that it lies on the line between wall and roof. Landmarks stand at x 31.5 or 236.5.
- Characters: painted on plain green (magenta for green or turquoise ones), cut out by `Cast` in `projection_paint.py`. Our own designs, never copies of film characters.
- `python projection_X.py stills OUT.png`, look at every scene, then `make`. A new version goes to `Projection/Painted test` until the user picks it;
  the replaced files go to `Projection/Replaced` and `masters replaced`.

## Batches
`python projection_batch.py KEY [KEY ..]`, or a list name: `christmas`, `others`, `more`. About 6 to 8 minutes a song.
- Songs whose Pi file exists are skipped, so a stopped batch can simply be started again. Start only one at a time.
- To redo a song, first move its mp4 out of `For FPP`.
- One bad song does not stop the rest: look for `FAILED` in the output, fix it, run those keys again.
- Each song loads the scripts afresh, so an edit during a batch reaches the songs still to come. Write to a new file and
  swap it in with `os.replace`; a half-saved script breaks the next song.
- Afterwards: count the files, look for `FAILED`, and open the new ones with ffprobe.

## Changing only the mask
Normally change it live in FPP. The FPP mask must also black out everything beyond the wall and the roof's slanted edges, not only the
windows; `projection_mask.py mask` draws one to start from. To cut a file here instead:

```
python projection_mask.py mask  MASK.png                      # after changing OPEN in dream_projection.py
python projection_mask.py apply MASTER.mp4 MASK.png OUT.mp4
```

- `MASK.png` can also be painted by hand: white is lit, black is dark, 1920x1080.
- Cut one song and test it on the house before doing the rest.
- Every song in `For FPP` has a master (298 of 298, checked 2026-12-30).
- Shutters are drawn into the master, so moving `SHUTTERS` or `WALL` needs a new render.

## Aiming the projector
`python dream_projection.py align OUT.png` draws the aiming picture. Sizes come from the xLights layout, not from measuring
the house. Aim with this first, and change the mask only for what is left over.

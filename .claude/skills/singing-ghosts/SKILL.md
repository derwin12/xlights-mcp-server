---
name: singing-ghosts
description: Make glowing blue ghost characters (Victorian bride and groom, or new ones) sing a song in a 1920x1080 projector video - painted stills brought to life with a jaw-and-lip rig driven by the song's word timing, solo or duet, plus an optional small xLights test show with lyric tracks. Use when asked for singing ghosts, a singing projected character or portrait, a Halloween hologram / window / wall projection that sings, to add a new ghost character, or to fix its lip sync or mouth movement.
---

# Singing ghosts

Still pictures that sing. `scripts/ghost_singers.py` splits each face at the lip line and moves the jaw, lips and beard by any amount.
Run from the repo root with the system Python (needs `ffmpeg`, `opencv-python`, `numpy`, `librosa`, `cmudict`). Working files of a song go in
a folder outside the repo. The user called the Jingle Bells duet "excellent" (2027-01-01).

## Rules (user)
- **Mostly mid mouth positions.** Fading between a few mouth pictures was "not very realistic"; the rig replaced it. About 70-80 % of the
  singing in between, wide open only on big notes (`strip` prints the shares).
- **No harsh quick movements**: nothing snaps, flashes or shakes; a change takes about a second.
- Own characters only: never copy a company's characters, and no vendor names in files or docs. New characters are adults.
- Do not quote lyrics in replies or docs.

## A song
1. Words: `python scripts/transcribe_words.py SONG.mp3 words.json --wav16k vocals16k.wav --separate`, then
   `python scripts/lyrics_align.py SONG.mp3 words.json fixed.json --track "..." --artist "..."`. The aligned times matter: Whisper's alone start
   words up to 0.9 s early after a pause.
2. Pick the part of the song (`start`, `secs`). Write `job.json` (format at the top of the script). `who` has one entry per phrase inside the clip,
   in order; split a phrase in `fixed.json` if two singers share it. Match the voices when the recording has both a man and a woman.
3. `python scripts/ghost_singers.py job.json strip strip.png` and **look at it**: eight frames in a row per line. Then `render OUT.mp4`:
   about 2 minutes for 30 s of video with 6 workers. It writes the silent file (projector) and `OUT_sound.mp4` (for the user to judge).
4. Open the sound version for the user and ask about the lip sync: you cannot hear it. Early or late: `offset` in the job, in seconds.
5. Optional: `show NEWFOLDER OUT.mp4` makes a separate small show folder (160x90 matrix, no output, a lyric track per singer). It never writes
   to an existing folder. Do not switch the user's open xLights to it. Not yet opened in xLights: check it the first time.

For the house wall and roof the video still needs the mask and fit of the `projection-video` skill.

## A new character
1. Draw it: `python scripts/ai_image.py "..." NAME.png --size 768x1152 --seed N`, several seeds. Prompt that worked: "Ghost of an adult ...
   Full body from head to feet, centered, facing the viewer, standing upright, arms hanging down at the sides slightly away from the body.
   Translucent glowing ghost apparition, pale blue white rim light along every edge, dark hollow eye sockets, faint inner detail, spooky
   Halloween projection effect, photorealistic, isolated on a pure solid black background, no floor, no scenery, no text". The mouth must be
   shut and the face straight to the front.
2. Put it in `scripts/assets/ghosts/`, then `ghost_singers.py job.json grid NAME grid.png` and read the numbers off into `ghosts.json`:

| Key | Meaning (picture pixels) |
|---|---|
| `lip` | middle of the line between the lips: the most important one, get it within half a pixel |
| `half`, `curve` | half the mouth's width; how much lower the corners are than the middle |
| `chin`, `fall` | lip line to chin (or beard tip); how far below that the movement fades out |
| `open` | jaw drop at full open, about 20 |
| `eyes`, `neck`, `boost` | eye centres; height of the neck; brightness (dark clothes about 1.5, white dress 1.0) |
| `scale` | optional, 1.85 unless given; smaller for a tall hat or feathers |

3. `poses poses.png` shows all eight mouth shapes. A line across the cheek or a torn lip means `lip` or `half` is off.

## What does not work
- Asking the image model for each mouth shape: it smiles, turns into a skull or paints the letter into the teeth. Whole-body poses from one
  reference picture do work (arms raised, head turned).
- Head-to-feet framing: the mouth is too small to read from the street. The script frames waist-up.
- The ghosts cannot walk. The silent drift-in / arms up / vanish scene is a one-off: `~/Videos/ghost_demo/source/ghosts2.py`.

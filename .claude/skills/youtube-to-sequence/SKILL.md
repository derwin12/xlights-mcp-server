---
name: youtube-to-sequence
description: Turn a music video (YouTube link or a local mp4) into a full xLights sequence for the user's house, built and finished in the user's show folder (or a show folder the user names) - pixel-art storybook scenes on every matrix/window, a drawn singing face, flakes/spinners, moving floods, a radio edit of swear words. Use when asked to sequence a song/video "for my house" or "on ShowFolder3D", to add storybook scenes for the window/seed/mini/column matrices, to scrub a bad word from lyrics and audio, or to hold/stretch a sung word.
---

# Song -> finished house sequence

Read `docs/sequencing-rules.md` first: it holds every style rule, this house's rules and the final checklist, and it wins over this file.
New style feedback goes there. Commands, flags and lyric repair are in `base-build.md`. Past songs, with the reason behind each step, are in
`song-history.md`: search it by song or problem, do not read it through, and **never use it as a list of ideas**.

## 1. Decide before building
- **Target:** the production show folder (`python scripts/local_paths.py` prints the folders). Missing or another show named: ask. Never overwrite an existing song.
- **Name:** `Artist - Title (2026)`, no apostrophes.
- Look at the song page, a contact sheet of the video and the word timing, then settle with the user only what they must choose: video or drawn story, and colours.
- Find where the music really ends, who sings what, and the song's real parts (a loud song fools the section detector).

## 2. Write the song's own plan (the part that makes it different)
Write these down before any script. Compare with the last five songs; change whatever repeats.
- **One idea** for the song, from its words or video, and how it shows in the whole yard.
- **Palette**, a colour pair per part, and what changes from verse to chorus to ending.
- **Pictures:** a different story for each matrix and window. The right garage tells it all; nothing stays the same all song.
- **House moves:** a named plan per part for outline, arches, yard borders, spiral trees, flat trees, floods, star groups, poles, flakes and spinners.
  These rows come out nearly identical in every song when the shared scripts run with their defaults, so a script's default is not a plan.
- **Rests:** which props drop to a slow, dim twinkle in each quiet part, and when they come back (`rest_props.py`).
- **Accents:** which hits get the moving heads and whole-house rings, with moves the last song did not use.

## 3. Build (each step works on the closed sequence)
1. **Audio and words:** best audio stream, video file left as downloaded, H.264 not AV1. Check the words against a second source and the timing against a second transcription.
2. **Base build** in the scratch show: `song_to_package.py`, or `song_to_singing_props.py` + `enhance_layout.py --no-heads` with your own `--sections`, `--beats`, `--palettes`.
3. **Map:** `map_sequence.py` with `maps_ai_to_production.json`, `trim_sequence.py --end`, then `copy_rows.py` for the rows the map leaves out.
4. **Faces:** `ghibli_face.py --look` (a new look per singer), `add_face_def.py` on a copy of the layout, `set_faces.py`, `embed_faces.py`, `face_backgrounds.py`.
   Suppress When Not Singing needs Lead Frames 120. Gnomes: the singing-gnomes skill.
5. **Scenes:** `matrix_scenes.py`, one story file per matrix (matrix-scenes skill; `led_paint.py` for the painted look). `--overlay` on the trees and the singing matrix.
6. **House and props:** carry out the plan from section 2.
   Submodel passes: `add_spinner_submodels.py`, `add_flake_submodels.py`, `add_ornaments.py`, `add_nsr_trees.py`, `add_pole_flakes.py`.
   Rows the map leaves dark: candy canes, presents and cubes, the four mini trees (the models, not their groups), mega stars, spiral trees, the wreath (`Wreath-Inner`, `Wreath-Outer`).
7. **Finish, in this order:** `mh_pops.py`, `blank_repeated_words.py`, `set_author.py`, `fit_story_pictures.py`, `add_end_fade.py` (always last), `check_xsq_refs.py` ("mismatched: none").

Keep the whole chain in `<song>_build_prod.sh` so it can be run again. Hand edits made in xLights are lost by a rebuild: ask first.

## 4. Check before rendering
- Stills of every scene at LED size: can each picture be named at a glance? Anything wider than half a tree?
- No unplanned dark rows (`find_dark_props.py SEQ`), no solid red (a missing picture), and `compare_songs.py SEQ`: house rows that differ from the last songs.

## 5. Render and review
- One xLights at a time; check nothing is open first. Send `changeShowFolder` alone and never force it, then `switch_show`, then open the sequence by full path.
- **Changing the show folder resets the House Preview camera:** ask the user to set it before rendering.
- `render_clip` to `HousePreviewVideos/<name> vN.mp4`, a new number each time. Let it finish. Look at hooks, quiet parts and the ending, zoomed in on the matrices.
- Ask for the best and worst moments with times; put lasting feedback in the rules file.

## 6. YouTube (only when asked)
HD render at the preview's own shape, `.txt` beside it, `youtube_upload.py`, private. Details and quotas: `song-history.md`, section 7.

## Traps
- Never render a single odd-sized model (xLights crashes); use the full house.
- Max or Additive blend hides every layer below it: overlays use Normal.
- A face or embedded picture is found by name: use a new name, never write into an existing `Faces/` folder.
- `song_to_singing_props.py` pads the length to 2 s past the last word: trim after mapping.
- Docker Desktop must be running for the vocal split. Use the system Python, not `.venv`.
- Never quote lyric lines in chat, comments or files.

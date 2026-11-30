---
name: video-to-house-show
description: Turn a music video (YouTube link or a local mp4 in a show's Videos folder) into a full xLights sequence for the user's house - built in F:\ShowFolderAI, mapped onto the F:\ShowFolderQA test layout, dressed with pixel-art storybook scenes on every matrix/window, a drawn singing face, flakes/spinners, moving floods, a radio edit of swear words, then copied to the production layout E:\2023\ShowFolder3D. Use when asked to sequence a song/video "for my house", "on ShowFolderQA" or "on production/ShowFolder3D", to map a ShowFolderAI sequence to another layout, to add storybook scenes for the window/seed/mini/column matrices, to scrub a bad word from lyrics and audio, or to hold/stretch a sung word.
---

# Music video -> house show (AI build -> QA layout -> production)

Worked example: Taylor Swift "Patient Zero" (2026-11-30, local mp4, 312 s). Production result:
`E:\2023\ShowFolder3D\Taylor Swift - Patient Zero.xsq`; its stories are `scripts/stories/scenes/patient_zero_*.py`.
Use those files as the template for a new song: copy, rename, re-time to the new song's hook words.

```
song_to_package (AI build) -> map_sequence (-> QA) -> stories + faces + props (QA) -> lyric/audio fixes
   -> render + review (QA) -> map_sequence (-> production) -> re-stage size differences -> render (production)
```
Run from the repo root with `PYTHONPATH=src`. xLights automation is on port **49913**. After EVERY edit of an .xsq run
`python scripts/check_xsq_refs.py SEQ.xsq` (must say "mismatched: none").

## 1. Base build in ShowFolderAI
- Local video: `ffmpeg -i Videos/<file>.mp4 -vn -c:a libmp3lame -q:a 2 F:/ShowFolderAI/<Artist>-<Title>.mp3`, then
  `python scripts/song_to_package.py F:/ShowFolderAI/<Artist>-<Title>.mp3 --track "<Title>" --artist "<Artist>" --name <Artist>-<Title> --show F:/ShowFolderAI --look-video <mp4> --palettes <name>.story.json --video-model "Matrix 2" --video-crop-x 12 --no-images --no-preview --port 49913`
  (`--look-video` = a video on disk sets the colour story and feeds `--video-model`; YouTube links work as before).
- Colour story (`<name>.story.json`, roles per section, see eclipse-song-pipeline): look at a contact sheet of the video
  (`ffmpeg -vf "fps=1/26,scale=160:90,tile=4x3"`) and blend its look with Christmas colours. Patient Zero: icy blue/white
  verses (snow scenes), red/gold and red/green choruses (candlelit ballroom), white/gold peak, ice outro.
- `--no-images`: the shared lyric_icons.json uses emoji faces; the user wants **drawn pixel art, never emoji faces**.
- Check the shader rotation: a shader that draws one big object (Fire World's planet) looks bad on the tree; it was
  dropped from shader_pool.json. Swap such a shader on the tree by pointing its effects at another shader's ref.

## 2. Map onto ShowFolderQA
`python scripts/map_sequence.py F:/ShowFolderAI/<name>.xsq F:/ShowFolderQA --name <name> --map scripts/maps_ai_to_qa.json --face-def "ChromaBulb Face" --video-nocrop --os-font-text "TV-Right=150"`
- maps_ai_to_qa.json: Matrix 2 (video) -> Matrix Garage Right (48x27, 16:9: no crop); Lyrics Matrix -> TV-Right (150x100,
  bold Arial sized per word); Matrix -> Matrix Garage Left; Mega Tree -> AAA Mega Super Tree; Mega Topper -> Mega Super
  Star; Trees/Trees Stars -> Flat Trees/Flat Tree Stars; Pixel Forest -> PixStakes; Arches -> Arches + Yard Boarders;
  House Outline -> House Outline + Spiral Trees; FloodLights -> Floods; SS Spinner -> Showstopper Spinner; the four
  singing props -> Bulb Red/Green/Blue (male)/Yellow (female). SS Snowflake has no QA match (dropped).
- `copy_rows.py SEQ "AAA Mega Super Tree=>AA Mega Tree:20" "Mega Super Star=>Mega Star" "Group - Flat Trees=>Group - Column Matrices" "Group - Flat Trees=>Group - Pixel Tree" "Eaves - Icicles=>Group - Pixie Poles"`
  (`:20` drops the tree's story layers; rebuild the tree story at the AA tree's size).

## 3. Storybook scenes (matrix-scenes skill; all drawn pixel art, one story per prop, each different)
| Prop (QA / production size) | Patient Zero story file | idea |
|---|---|---|
| Mega trees 32x75 / 28x50 | patient_zero_tree.py (`--overlay`) | 5 short hook scenes over the shaders; rows scale with tree height |
| Window Frame-Upper-1 Matrix 13x27 | patient_zero_window_candle.py | candle; flame colour per hook word, smoke at the end |
| Matrix Seeds 28x27 (prod 28x41) | patient_zero_seeds_globe.py | snow globe, house, shakes in choruses (centres itself in taller windows) |
| Window Frame-Upper-3 Matrix 17x27 | patient_zero_window_fever.py | thermometer + potion, mercury climbs per chorus |
| Matrix-mini-left/right 25x24 (one stage) | patient_zero_minis.py | two figures; germ/hearts cross the wall; the video's night drive |
| Matrix - ColL/ColR 8x40 (prod ColL 16x20) | patient_zero_columns.py | vertical hook words, long words scroll |
| Matrix - 2R 48x32 | patient_zero_ballroom.py | scene from the video (ballroom couple, masks, cards, snow, moon) |
| Group - Pixie Spheres | patient_zero_spheres.py | twinkle in the colour story, flash on the title words |
| Group - Floods | patient_zero_floods.py | breathe in verses, pulse on chorus beats (now built into enhance_layout) |
Shared sprites/timing: patient_zero_common.py (`ART` ASCII maps, `art()`, `runs()` = the chorus runs from the hook words).
Look at the music video for scenes worth echoing (Patient Zero: snow, ballroom, night drive at 3:07-4:09) and ask what
the user noticed. Make each window/matrix its own story - never copies of each other (user preference).

## 4. Faces and the rest of the props
- Drawn singing face: `python scripts/ghibli_face.py SHOW/Faces/<Name> --name <Name> --size WxH` (Ghibli-style, 10 mouths x
  eyes open/closed); `add_face_def.py SHOW --images SHOW/Faces/<Name> --name <Name> --models "Matrix - 1L"` (xLights must
  not have that show open); `set_faces.py SEQ --face "Matrix - 1L=<Name>:Auto:Lyrics"`. The user preferred the drawn face
  over the photo "Taylor" face (photo faces have no eyes-closed images: use `:Open` for them or they flash red).
- Bulb colours: `set_faces.py SEQ --palette "Bulb Red=#FFFFFF,#FFFFFF,#FF0000,#FFC020"` (slots: mouth, eyes, outline,
  socket); vary them per bulb.
- Flakes/spinners: `python scripts/add_spinners_flakes.py SEQ --chorus "a-b;c-d;..."` (ChromaFlakes, EFlake46, SS Spinner
  L/R from the user's own moves in spinner_flake_moves.json).

## 5. Lyrics and audio fixes
- Swear word: `python scripts/lyric_edit.py SEQ.xsq --scrub <word> --json F:/ShowFolderAI/SongWork/<name>/fixed.json --json .../words.json`
  and `python scripts/radio_edit.py <show>/Audio/<name>.mp3 --cut START-END` (demucs: drops only the vocal for the span,
  music continues; original kept as .explicit.mp3). Tighten START-END on the printed vocal levels. Do it for every
  copy of the audio/sequence (AI, QA, production).
- Where does the song end? Music videos run on (Patient Zero: music ends 4:52, file 5:12 of room tone). Check the
  level, then `python scripts/trim_sequence.py SEQ.xsq --end 295` (audio cut + 1.5 s fade, duration, effects trimmed)
  and re-run every matrix_scenes story - their endings (candle out, waltz out, globe star) count back from the end.
- A sung-out last word: `lyric_edit.py ... --hold zero=2.7` (Patient Zero's final "zero" fades for 2.7 s, Whisper had 0.4 s).

## 6. Render and review (QA), then production
- `switch_show`, close/open the sequence via automation, `render_clip(..., width=1920, height=1058, port=49913)` to
  `<show>/HousePreviewVideos/<name> vN.mp4` - a NEW vN each time (the user may be watching the last one).
- **Let a render finish.** Cancelling render_clip does not stop xLights' export; a new request then leaves xLights deaf
  (restart it). Several xLights copies may be open: use the one listening on 49913.
- **Never render_model_frame an odd-sized model** (48x27, 13x27, 25x24, ChromaBulbs...): xLights' libx265 fallback crashes.
  Check those in the full house render.
- Production: `python scripts/map_sequence.py "<QA file>" E:/2023/ShowFolder3D --name "<Artist> - <Title>" --map scripts/maps_qa_to_production.json`,
  then re-stage what differs: Matrix Seeds is 28x41 there (`--size 28x41`), Matrix - ColL is 16x20 (re-run the columns
  story with `--layout E:/2023/ShowFolder3D/xlights_rgbeffects.xml`), add the drawn face def to production Matrix - 1L.
  After the copy the production file is the working copy (the user renames the QA one); later changes go there.

## Lessons (2026-11-30)
- matrix_scenes refs: new EffectDB/palette entries must index by table position (files from map_sequence contain
  duplicate entries); a wrong ref showed solid red windows and missing pictures. Fixed - but always run check_xsq_refs.
- The copied "Lyrics" track used to upper-case phonemes: "ETC" matches no mouth and flashes red. Fixed in enhance_layout;
  27 older ShowFolderAI files were patched (backups .preetc).
- Floods used to be one static wash per section; enhance_layout now breathes/pulses them (`add_floods`).
- The user likes: drawn pixel art, hook words shown big (TV, columns), scenes echoing the video, each prop unique,
  things that cross between neighbouring matrices (the minis' wall).

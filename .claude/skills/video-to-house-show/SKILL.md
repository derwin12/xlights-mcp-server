---
name: video-to-house-show
description: Turn a music video (YouTube link or a local mp4 in a show's Videos folder) into a full xLights sequence for the user's house - built in F:\ShowFolderAI, mapped onto the F:\ShowFolderQA test layout, dressed with pixel-art storybook scenes on every matrix/window, a drawn singing face, flakes/spinners, moving floods, a radio edit of swear words, then copied to the production layout E:\2023\ShowFolder3D. Use when asked to sequence a song/video "for my house", "on ShowFolderQA" or "on production/ShowFolder3D", to map a ShowFolderAI sequence to another layout, to add storybook scenes for the window/seed/mini/column matrices, to scrub a bad word from lyrics and audio, or to hold/stretch a sung word.
---

# Music video -> house show (AI build -> QA layout -> production)

Worked example: Taylor Swift "Patient Zero" (2026-11-30, local mp4, 312 s). Production result:
`E:\2023\ShowFolder3D\Taylor Swift - Patient Zero.xsq`; its stories are `scripts/stories/scenes/patient_zero_*.py`.
Use those files as the template for a new song: copy, rename, re-time to the new song's hook words.
Third example: Luke Combs "Fast Car" (live video, no story scenes in it): stories from the LYRICS
(`fastcar_*.py`: drive up the tree, traffic light, city skyline, night drive, the couple, the highway road trip),
the generic prop scripts (star, poles, spheres, tree layers) copied from Opalite with `fastcar_common.choruses()`
returning Opalite's hook key names. Male singer: `ghibli_face.py --look luke` (cap, beard, no long hair), no gnome.
Second example: Taylor Swift "Opalite" (2026-11-30, video cut to start at 46.963 s, song trimmed to 3:59);
stories `scripts/stories/scenes/opalite_*.py` (shared art + `choruses()` hook finder in opalite_common.py).

```
song_to_package (AI build) -> map_sequence (-> QA) -> stories + faces + props (QA) -> lyric/audio fixes
   -> render + review (QA) -> map_sequence (-> production) -> re-stage size differences -> render (production)
```
Run from the repo root with `PYTHONPATH=src`. xLights automation is on port **49913**. After EVERY edit of an .xsq run
`python scripts/check_xsq_refs.py SEQ.xsq` (must say "mismatched: none").

## 0. Cut the source video (when the song starts late)
Music videos often open with a skit. Find the exact first frame the user wants (`ffmpeg -ss A -t 4 -i V -vf
"select='gt(scene,0.2)',showinfo" -f null -` lists shot cuts; tile frames around it to check), then cut once and use
that file everywhere: `ffmpeg -ss <t> -i V -vf crop=<pillarbox> -c:v libx264 -crf 16 -c:a aac -b:a 256k
F:/ShowFolderAI/Videos/<Artist>-<Title>.mp4` (`cropdetect` finds black side bars; Opalite: 640x360 with 4:3 content ->
`crop=480:360:80:0`), mp3 from that cut, open it for the user to check. Copy the cut mp4 into F:/ShowFolderQA/Videos and
E:/2023/ShowFolder3D/Videos too. The original stays in Downloads (user: not needed going forward).

## 1. Base build in ShowFolderAI
- Local video: `ffmpeg -i Videos/<file>.mp4 -vn -c:a libmp3lame -q:a 2 F:/ShowFolderAI/<Artist>-<Title>.mp3`, then
  `python scripts/song_to_package.py F:/ShowFolderAI/<Artist>-<Title>.mp3 --track "<Title>" --artist "<Artist>" --name <Artist>-<Title> --show F:/ShowFolderAI --look-video <mp4> --palettes <name>.story.json --video-model "Matrix 2" --video-crop-x 12 --no-images --no-preview --port 49913`
  (`--look-video` = a video on disk sets the colour story and feeds `--video-model`; YouTube links work as before).
- Colour story (`<name>.story.json`, roles per section, see eclipse-song-pipeline): look at a contact sheet of the video
  (`ffmpeg -vf "fps=1/26,scale=160:90,tile=4x3"`) and blend its look with Christmas colours. Patient Zero: icy blue/white
  verses (snow scenes), red/gold and red/green choruses (candlelit ballroom), white/gold peak, ice outro.
- Matrix 2 is 40x30 (4:3): a 4:3 video needs no `--video-crop-x`; a 16:9 one takes `--video-crop-x 12`.
- **Where does the song end?** The build's lyrics_align prints the lrclib length - compare it with the audio. After the
  song a video may run into dialogue (Opalite: a talk show from 3:59), which Whisper transcribes as "lyrics" and the
  section detector calls a chorus. Check the vocal level / the Whisper words after the lrclib length, show the user the
  shot change, and `trim_sequence.py --end` at the time they hear the music end (step 5).
- `--no-images`: the shared lyric_icons.json uses emoji faces; the user wants **drawn pixel art, never emoji faces**.
- Check the shader rotation: a shader that draws one big object (Fire World's planet) looks bad on the tree; it was
  dropped from shader_pool.json. Swap such a shader on the tree by pointing its effects at another shader's ref.

## 2. Map onto ShowFolderQA
`python scripts/map_sequence.py F:/ShowFolderAI/<name>.xsq F:/ShowFolderQA --name <name> --map scripts/maps_ai_to_qa.json --face-def "ChromaBulb Face" --video-nocrop --os-font-text "TV-Right=150"`
(`--video-nocrop` only for a 16:9 video. A 4:3 video on the 16:9 garage matrix: leave it off and set the Video effect's
`E_TEXTCTRL_Video_CropBottom=12` / `CropTop=88` - percents from the bottom - so it fills the matrix.) xLights' show
name for F:/ShowFolderQA in the MCP is **"main"** (`switch_show("main")`).
- maps_ai_to_qa.json: Matrix 2 (video) -> Matrix Garage Right (48x27, 16:9: no crop); Lyrics Matrix -> TV-Right (150x100,
  bold Arial sized per word); Matrix -> Matrix Garage Left; Mega Tree -> AAA Mega Super Tree; Mega Topper -> Mega Super
  Star; Trees/Trees Stars -> Flat Trees/Flat Tree Stars; Pixel Forest -> PixStakes; Arches -> Arches + Yard Boarders;
  House Outline -> House Outline + Spiral Trees; FloodLights -> Floods; SS Spinner -> Showstopper Spinner; the four
  singing props -> Bulb Red/Green/Blue (male)/Yellow (female). SS Snowflake has no QA match (dropped).
- `copy_rows.py SEQ "AAA Mega Super Tree=>AA Mega Tree:20" "Mega Super Star=>Mega Star" "Group - Flat Trees=>Group - Column Matrices" "Group - Flat Trees=>Group - Pixel Tree" "Eaves - Icicles=>Group - Pixie Poles"`
  (`:20` drops the tree's story layers; rebuild the tree story at the AA tree's size - **AA Mega Tree is 28x50**, not
  32x75: run the tree story on it with `--size 28x50`; with the story already on AAA use `:27` (its 27 story layers)). With no story layers on the AAA tree
  yet (stories not built), `:20` copies nothing - leave it off and run the tree story `--overlay` on both trees.
- Then the flakes/spinners and the faces (step 4) - they don't depend on the stories.

## 3. Storybook scenes (matrix-scenes skill; all drawn pixel art, one story per prop, each different)
| Prop (QA / production size) | Patient Zero story file | idea |
|---|---|---|
| AAA/AA Mega Super Tree 32x75, AA Mega Tree 28x50 (both layouts) | patient_zero_tree.py (`--overlay`) | 5 short hook scenes over the shaders; rows scale with tree height |
| Window Frame-Upper-1 Matrix 13x27 | patient_zero_window_candle.py | candle; flame colour per hook word, smoke at the end |
| Matrix Seeds 28x27 (prod 28x41) | patient_zero_seeds_globe.py | snow globe, house, shakes in choruses (centres itself in taller windows) |
| Window Frame-Upper-3 Matrix 17x27 | patient_zero_window_fever.py | thermometer + potion, mercury climbs per chorus |
| Matrix-mini-left/right 25x24 (one stage) | patient_zero_minis.py | two figures; germ/hearts cross the wall; the video's night drive |
| Matrix - ColL/ColR 8x40 (prod ColL 16x20) | patient_zero_columns.py | vertical hook words, long words scroll |
| Matrix - 2R 48x32 | patient_zero_ballroom.py | scene from the video (ballroom couple, masks, cards, snow, moon) |
| Group - Pixie Spheres | patient_zero_spheres.py | twinkle in the colour story, flash on the title words |
| Group - Floods | patient_zero_floods.py | breathe in verses, pulse on chorus beats (now built into enhance_layout) |
Opalite versions (each echoing the music video): `opalite_tree.py` (lightning / onyx moon / OPALITE -> big opal / sun /
opal shower / storm / lit Christmas tree), `opalite_window_tv.py` (the old TV: spray-bottle ad, static, hook pictures on
the screen), `opalite_window_rock.py` (pet rock on a pedestal in the clouds, turns opal, Santa hat at the end),
`opalite_seeds_room.py` (living room: window shows the song's sky, lamp, couch, Christmas tree lit more each chorus),
`opalite_minis.py` (dance contest, tinsel curtain, swap windows each chorus, the lift, trophy), `opalite_2r.py` (a tour of
the video's places: bar, pool table, party, infomercial, storm + speed bump car, talk show), `opalite_columns.py` (word
pairs split across the columns), `opalite_spheres.py`, `opalite_star.py` (both Mega Stars, `--size 30x30`: breathing
opal wash + twinkle in verses, beat rings / bar sweeps / hook bursts in choruses - user: stars were dark too often;
enhance_layout's topper only fires on chorus downbeats), `opalite_poles.py` (Group - Pixie Poles: the user's own
most-used pole moves - Spirals, Fill, SingleStrand chase up the pole, Morph, Shockwave, Garlands - as raw Fx in a story;
**no VU Meter and no plain washes on the poles**, user 2026-11-30). Minis: change the scene per song part (user: the same
jumping figure all song got old) - Opalite: sway / dance / karaoke / kicks / swing set / lift / mixed moves / trophy. **Variety** (user): windows and Seeds switch scene in verse 2 and the bridge - `opalite_alt.py` (`carve(s, windows)`
cuts the main scene out of a span; phone / disco ball, pet-rock wedding / umbrella, dinner / fireplace).
**Effects over the tree shaders**: `opalite_tree_layers.py --overlay` after the tree story (sets `s.windows=[(0,0)]` so
nothing is cut, stays out of the scene windows): the user's own over-shader moves - Morph sweeps, Shockwaves, Warp
mirror/wavy (Canvas on), a twisted 1-arm Pinwheel, blurred spiral pairs.
Font-6 words wider than ~40 px clip on 48 wide (use the 3x5 font
or `letters()`); the 3x5 font has no digits.
Shared sprites/timing: patient_zero_common.py (`ART` ASCII maps, `art()`, `runs()` = the chorus runs from the hook words).
Look at the music video for scenes worth echoing (Patient Zero: snow, ballroom, night drive at 3:07-4:09) and ask what
the user noticed. Make each window/matrix its own story - never copies of each other (user preference).

## 4. Faces and the rest of the props
- Drawn singing face: `python scripts/ghibli_face.py SHOW/Faces/<Name> --name <Name> --size WxH` (Ghibli-style, 10 mouths x
  eyes open/closed); `add_face_def.py SHOW --images SHOW/Faces/<Name> --name <Name> --models "Matrix - 1L"` (xLights must
  not have that show open); `set_faces.py SEQ --face "Matrix - 1L=<Name>:Auto:Lyrics"`. The user preferred the drawn face
  over the photo "Taylor" face (photo faces have no eyes-closed images: use `:Open` for them or they flash red).
  **Match the face to the video** (user, Opalite): `--look opalite --name OpaliteTaylor` draws her look in that video
  (wavy chestnut hair, bangs, opal hair clip, red dress neckline); add another entry to `LOOKS` in ghibli_face.py for a
  new video (hair colours + an extras function) and show the user a side-by-side before installing it.
- **Nelly Gnome = the female singer** (user): `set_faces.py SEQ --face "Nelly Gnome=Nelly Gnome:Auto:Lyrics:Static" --palette "Nelly Gnome="`
  (Faces effect with "Use State as outline" = Static, no palette colours checked - as in the user's Choosin Texas sequence).
- **Nellis Gnome = the male singer** (user): `--face "Nellis Gnome=Nellis Gnome w eyes:Auto:Lyrics:Static" --palette "Nellis Gnome="`.
  Use the gnome that matches the singer; leave the other dark. Re-run add_end_fade.py after (set_faces appends a row).
- Bulb colours: `set_faces.py SEQ --palette "Bulb Red=#FFFFFF,#FFFFFF,#FF0000,#FFC020"` (slots: mouth, eyes, outline,
  socket); vary them per bulb.
- Flakes/spinners: `python scripts/add_spinners_flakes.py SEQ --chorus "a-b;c-d;..."` (ChromaFlakes, EFlake46, SS Spinner
  L/R from the user's own moves in spinner_flake_moves.json).

## 5. Lyrics and audio fixes
- Flat trees: `python scripts/replace_vu.py SEQ` swaps enhance_layout's VU Meter blocks on Group - Flat Trees for the
  user's own moves (spirals / wave / bars in verses, climbing chases + fills + a pinwheel in choruses; user: too much VU).
  `--rows ... --style stakes` does another group with a different order.
- Pixel pole snowflakes (Pole 1..5 = Pole N Sflake 1-3 + Pole N Star): `python scripts/add_pole_flakes.py SEQ --chorus ...`
  - shockwaves climbing each pole (a wave along the row in verses, all poles together in choruses), star flashes.
- Triple arches (Group - Triple Arches): `python scripts/add_triple_arches.py SEQ --chorus "a-b;..."` - a variation on the
  arches from the user's own triple-arch moves (half-bar ping-pong chases, chorus fill/chase per beat + Morph per bar,
  Bars opening each chorus, a Shockwave after it), in the house outline's colours.
- Ornaments (Ornament Left/Right, spinner-like, 18 submodels): `python scripts/add_ornaments.py SEQ --chorus "a-b;..."`
  (the user's own ornament moves, ornament_moves.json; same timing scheme as the SS Spinners, L/R mirrored).
- Swear word: `python scripts/lyric_edit.py SEQ.xsq --scrub <word> --json F:/ShowFolderAI/SongWork/<name>/fixed.json --json .../words.json`
  and `python scripts/radio_edit.py <show>/Audio/<name>.mp3 --cut START-END` (demucs: drops only the vocal for the span,
  music continues; original kept as .explicit.mp3). Tighten START-END on the printed vocal levels. Do it for every
  copy of the audio/sequence (AI, QA, production).
- Where does the song end? Music videos run on (Patient Zero: music ends 4:52, file 5:12 of room tone). Check the
  level, then `python scripts/trim_sequence.py SEQ.xsq --end 295` (audio cut + 1.5 s fade, duration, effects trimmed)
  and re-run every matrix_scenes story - their endings (candle out, waltz out, globe star) count back from the end.
- A word Whisper split in two ("someone" heard as "some more"): `lyric_edit.py SEQ.xsq [AI.xsq] --merge "some more=someone"
  --json .../fixed.json` (word layer, phrase labels and the Text effects on the lyric matrices/TV). Read the chorus words
  back after the build - hook finders must tolerate a missed word (Fast Car chorus 2 had no 'city').
- A sung-out last word: `lyric_edit.py ... --hold zero=2.7` (Patient Zero's final "zero" fades for 2.7 s, Whisper had 0.4 s).

## 5b. End fade (always, last step before rendering)
`python scripts/add_end_fade.py SEQ.xsq` - the user's own fade-out: an On effect on "99 Whole House w Matrix (last
group)" over the last 0.65 s, black, layer blend Min, On end 0, 0.2 s fade out; that group must be the LAST model row in
the master view (the script moves it). Re-run it after any trim (it keys off sequenceDuration), after map_sequence and after any script that adds rows
(add_ornaments / add_spinners_flakes append rows below it) - it must be the very last step.

## 6. Render and review (QA), then production
- `switch_show`, close/open the sequence via automation, `render_clip(..., port=49913)` (no width/height: the user does not need HD review renders) to
  `<show>/HousePreviewVideos/<name> vN.mp4` - a NEW vN each time (the user may be watching the last one).
- **Let a render finish.** Cancelling render_clip does not stop xLights' export; a new request then leaves xLights deaf
  (restart it). Several xLights copies may be open: use the one listening on 49913.
- **Never render_model_frame an odd-sized model** (48x27, 13x27, 25x24, ChromaBulbs...): xLights' libx265 fallback crashes.
  Check those in the full house render.
- Production: `python scripts/map_sequence.py "<QA file>" E:/2023/ShowFolder3D --name "<Artist> - <Title>" --map scripts/maps_qa_to_production.json`,
  then re-stage what differs: Matrix Seeds is 28x41 there (`--size 28x41`), Matrix - ColL is 16x20 (re-run the columns
  story with `--layout E:/2023/ShowFolder3D/xlights_rgbeffects.xml`), add the drawn face def to production Matrix - 1L.
  **Check the production name first**: the user may already own a sequence of that song (Opalite: a 2025 album
  version `Taylor Swift - Opalite.xsq` with .m4a) - never overwrite it; name ours `<Artist> - <Title> (Video)`.
  Re-run add_end_fade.py on the production copy.
  After the copy the production file is the working copy (the user renames the QA one); later changes go there.

## Lessons (2026-11-30)
- **Solid red tree = a missing embedded picture.** matrix_scenes used to drop all of a prefix's pictures on every run,
  so running a story on the second tree deleted the first tree's size-specific pictures (Fast Car's road32x75). Fixed
  (only re-added pictures are replaced, unused ones pruned); check_xsq_refs.py now reports missing pictures too.
- **Colour story: give each role a different hue within a section** (user on Opalite v1: "very monotonic, each section
  pretty much one color" - every role had the same pair). Spread the palette across props (e.g. verse: teal outline, pink
  trees, lavender arches, purple floods) and mix Christmas red/green with the video's colours in choruses.
- Re-running song_to_package `--redo xsq` after a trim rebuilds at the untrimmed length: trim again, then redo the QA
  chain (move the old QA .xsq aside - map_sequence never overwrites).
- matrix_scenes refs: new EffectDB/palette entries must index by table position (files from map_sequence contain
  duplicate entries); a wrong ref showed solid red windows and missing pictures. Fixed - but always run check_xsq_refs.
- The copied "Lyrics" track used to upper-case phonemes: "ETC" matches no mouth and flashes red. Fixed in enhance_layout;
  27 older ShowFolderAI files were patched (backups .preetc).
- Floods used to be one static wash per section; enhance_layout now breathes/pulses them (`add_floods`).
- The user likes: drawn pixel art, hook words shown big (TV, columns), scenes echoing the video, each prop unique,
  things that cross between neighbouring matrices (the minis' wall).

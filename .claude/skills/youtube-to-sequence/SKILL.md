---
name: youtube-to-sequence
description: Turn a music video (YouTube link or a local mp4) into a full xLights sequence for the user's house, built and finished in the user's show folder (or a show folder the user names) - pixel-art storybook scenes on every matrix/window, a drawn singing face, flakes/spinners, moving floods, a radio edit of swear words. Use when asked to sequence a song/video "for my house" or "on ShowFolder3D", to add storybook scenes for the window/seed/mini/column matrices, to scrub a bad word from lyrics and audio, or to hold/stretch a sung word.
---

# Music video -> house show (base build -> target show, all work done there)

**Folders:** SHOW, AI, QA, WORK and FPP below are this computer's folders. `python scripts/local_paths.py` prints them. To change one, write
`scripts/local_paths.json` (not in the repo), e.g. `{"show": "D:/Lights/MyShow"}`. Never put a drive letter in a script: `import local_paths`.

**Read `docs/sequencing-rules.md` first.** It holds the style rules, this house's rules and the final checklist. This
skill covers how to build; where the two disagree, the rules file wins. New style feedback goes there, not here.

## Target show (decide first)
Everything after the base build happens in ONE target show folder - by default the production layout
**SHOW** (MCP show name "ShowFolder3D"). There is no QA stage any more (user 2026-12-11).
- Check `SHOW/xlights_rgbeffects.xml` exists. If it doesn't (drive missing, another machine), or the
  user names another show, **ask which show folder to use** (list_shows gives the registered ones) - never fall back
  to ShowFolderQA on your own.
- The map `scripts/maps_ai_to_production.json` is for ShowFolder3D's model names. A different target needs its own
  map: check every name in it against that layout's xlights_rgbeffects.xml and make `maps_ai_to_<show>.json`.
- ShowFolderAI is only the generator's scratch layout (song_to_package / enhance_layout write its model names: Mega
  Tree, Lyrics Matrix, Matrix 2 ...). Nothing is reviewed or finished there.
- Below, **TARGET** = the target show folder, **SEQ** = `TARGET/<Artist> - <Title>.xsq`.

Worked example: Taylor Swift "Patient Zero" (2026-11-30, local mp4, 312 s). Production result:
`SHOW\Taylor Swift - Patient Zero.xsq`; its stories are `scripts/stories/scenes/patient_zero_*.py`.
Use those files as the template for a new song: copy, rename, re-time to the new song's hook words.
Third example: Luke Combs "Fast Car" (live video, no story scenes in it): stories from the LYRICS
(`fastcar_*.py`: drive up the tree, traffic light, city skyline, night drive, the couple, the highway road trip),
the generic prop scripts (star, poles, spheres, tree layers) copied from Opalite with `fastcar_common.choruses()`
returning Opalite's hook key names. Male singer: `ghibli_face.py --look luke` (cap, beard, no long hair), no gnome.
Fourth example: 2WEI "Hit The Road Jack" (epic cover, YouTube; the video is ONE STILL title card): no Matrix 2 video
(user), stories from the lyrics (`hitroad_*.py`: door slam, Jack walking up the road, jazz club, street corner, the
break-up across the minis, noir city on 2R), fixed hook spans in `hitroad_common.SPANS` (the song is almost all hook,
enhance_layout's Song Parts were useless), drawn face `ghibli_face.py --look noir --name NoirJack`, Nelly Gnome.
Fifth example: Alex Sampson "Pretty Baby" (2026-12-01, B&W video on Matrix Garage Right, male singer) - the user asked
for it to be **more unique than the others**: candy canes lit (`pretty_canes.py`, the user's own cane moves - the
pipeline left Group - Candy Canes dark in every song before), a candy-cane mega tree in each chorus ('kiss'->'stars',
red/white Spirals Count 3 Thickness 50 in `pretty_tree_layers.py`), barber-pole Pixie Poles, display-wide Shape
hearts / stars / candy canes (`pretty_house.py`) instead of shockwaves, and **the singing face hopping 1L <-> 2R per
song part** (`set_faces.py --spans "Matrix - 1L=a-b;..."`, face def on both matrices; `pretty_1l.py` / `pretty_2r.py`
fill the free side with `--overlay`). 15 tree scenes (user after v1: "add a few more scenes on the mega trees").
Face: `ghibli_face.py --look alex` (the user rejected every alternative - a Ghibli redraw from his EP photo (`alex2`), photo faces from two photos with drawn or photo-painted mouths, a flat cartoon, a retro 8-bit sprite and a caricature - and kept this first face; draw from the video and stop there). Redrawing a face in place (same names in Faces/<Name>) updates every sequence without touching the face def.
**Group - PixStakes gets a move per song part** (user 2026-12-04: the pipeline's Shockwaves + VU Meter all song had no variety): `textme_stakes.py` (`--model "Group - PixStakes" --size 10x10`, replaces the row) - the user's own most-used stake settings: sine Wave, rotated rolling Wave, Fireworks-palette SingleStrand chase, Morph sweeps, 3D Pinwheel, Ripple, Meteors, Bars H-expand, Fill, Curtain. Copy it per song (or `add_forest_waves_snow.py` for a sea / snow look on the row submodels).
**Prop colours come from the song's story.json** (user 2026-12-04: every hook looked red / green / gold): the shared prop scripts (star, poles, spheres, canes, presents, tree_layers, shockwaves) take their colours from `song_palette.py` - `<song>_common.py` sets `PALETTE = load("AI/<name>.story.json")` and the scripts use `P.verse4 / verse_pairs / chorus_sets / chorus_pairs / burst / glow / sig / twinkle(sec)`. Copy the textme_* versions (the first ones done this way), never a script with hard-coded TEAL / PINK / LAV / RED / GREEN / GOLD. `python stories/scenes/song_palette.py STORY.json` prints what the props will get. Candy-cane stripes stay red / white.
**Light the props the pipeline leaves dark** (user, Pretty Baby): Group - Candy Canes (`pretty_canes.py`) and Group -
Presents = MediumPresent-1..4 + 3D Cube-1..4 (`pretty_presents.py`: the user's Fan / Stacked-Z chase / Per Preview
Shockwave / Bars-expand / thick 3-arm Spirals). Neither is in maps_ai_to_production.json - copy those scripts for every song,
and check the layout for other groups with no row in the sequence before the review render.
**Pictures that can read the wrong way** (user, Pretty Baby): no microphone (round head on a stick) on the mega trees
- the tree intro became a present that opens; no eye / smile sprites - 'light brown eyes / perfect smile' became her
portrait in a gold heart locket. Prefer objects (gifts, hearts, lockets, stars) over body parts.
Video matrix brightness: Pretty Baby's garage video went 150 -> 100 (user) - give the Video effect its own palette
entry when changing it (palettes are shared). Run the scripts with the system `python` (the repo .venv has no faster_whisper);
`--palettes` needs a full path. A re-run of an `--overlay` story stacks a second copy - clear its rows first.
Sixth example: The Killers "Mr. Brightside" (2026-12-02, video on the garage, male singer, `brightside_*.py`): a THEATRE
motif (red velvet curtains opening / closing on the matrices, gold-glitter twinkle, the cardinal and its cage), drawn
face `--look brandon`. Lessons: **Whisper missed most of a fast rock vocal** (lrclib similarity 0.40) - lrclib's synced
lines were 3.2 s early against the video's audio (find the shift that lines them up with the Whisper phrases), then
`lrc_to_words.py --offset 3.2` + `--lrclib-id N --redo fix`. **But check the result against words.whisper.json**: the aligner's held
last notes overshot the drift check, so every pre-chorus / chorus phrase kept the evenly spread lrclib words - 0.5-1 s
early at the start, 2-4 s by the end of a chorus (user: faces "not matching the words" at 0:42 and 1:18). Fix on the
finished song: `realign_tracks.py SEQ <every Lyrics track> --end-slack 6`, then `retext_lyrics.py SEQ --model TV-Right
--width 150 Lyrics`, blank_repeated_words, and re-run whatever keys off phrase times (add_gnome_eyes, faces_eyes_closed,
add_end_fade). **A loud rock song is "one long chorus"** to the loudness
section detector (17-202 s), so the verse colours never showed: pass the real parts with `song_to_package.py --sections
sections.json` ([[a, b, "intro|verse|pre|chorus|outro", energy]...]; "pre" uses the colour story's "pre" colours).
User liked a colour ARC over the song (warm red/gold/mint verses -> green creeping in on the pre-choruses -> green
on 'jealousy' -> a whole-house gold-white flash on the title word) and a colour unique to the song (mint, her dress).
**Never quote lyric lines** (chat, comments, docstrings) - key scenes off single hook words from the timing data.
Seventh example: Jason Mraz "Snow in San Diego" (2026-12-03, YouTube LYRIC video: he sits still before a red curtain,
male singer, `sandiego_*.py`, fixed hook spans in `sandiego_spans.json`): user chose **no video + a two-door garage
story** (beach -> snow on the beach -> mission lights go dark -> on to Mexico) and drawn face + Nellis Gnome
(`ghibli_face.py --look jason`, face name `JasonMraz`). Lessons: **Docker Desktop must be running** (spleeter is the
karaokeer container; `docker start karaokeer` failed until Desktop was started). lrclib had nothing and the YouTube
description was CREDITS, not lyrics (lyrics_align printed "similarity 0.06" - the Whisper words were kept): in a lyric
video read the doubtful lines off the frames (`ffmpeg -ss T -frames:v 1` at each phrase) and fix the words in
fixed.json before `--redo xsq` (Whisper: 'bur' -> 'Brr', 'boat' -> 'bone'). A verse-hook song (every stanza ends on
the title) has no loud chorus: hand-pick 3 hook runs for `--sections` and the stories. The music fades out by
itself (195-200 s): `add_end_fade.py --secs 4.65` follows it. User after v1: **no orange** (coral #FF5030 + gold
read orange on the flat trees / columns) -> sea-glass teal + white; **phrase-final words ended early** on TV-Right (the
aligner's ends are short on held notes) -> hold each word before a gap while the vocal stem stays within 18 dB, then
`--redo xsq` + copy_timing_tracks + retext_lyrics; **pixel forest**: `add_forest_waves_snow.py SEQ --chorus ...`
(waves rolling back->front in verses, snow falling down the stakes in hooks, on each PixStake-Rk's Row 1-5
submodels). Lesson: a whole-model effect on a model covers that model's own submodel rows - put the base on the
group row instead.
Eighth example: Straight No Chaser feat. Kristen Bell "Text Me Merry Christmas" (2026-12-04, stop-motion video on
the garage, a DUET, `textme_*.py`): Genius labels each section Kristen / Mike / both - turn that into `--cues
cues.json` ([[t, "female"|"male"|"all"]...]) and `--redo xsq`, so "Lyrics - Singing Tree Female/Male" split the
voices; her drawn face (`--look kristen`, KristenDoll) on 1L and his (`--look snc`, SNCGuy) on 2R with
`set_faces --spans` per singer, `textme_matrices.py --overlay` fills each matrix while its singer is quiet; Nelly
Gnome on the female track, Nellis on the male. Moving heads cut to a few pops, the mini trees lit and a background
under each face started here - now standard steps in section 4. yt-dlp gave AV1 (xLights can't play it): ask for
`vcodec^=avc1`.
Ninth example: Justin Bieber "Megamix" (2026-12-11, YouTube, the video is a title card, `bieber_*.py`): a MEGAMIX -
user chose **a scene set per song** and **no video, both garage doors carry the story**. `bieber_common.PARTS` names
the parts, `SONG` maps each part to its song (wdym / waun / aatw / bab / bf / hook / stl) and every story and prop plan
looks a part up by part name -> song -> kind; 2R is a DJ deck (each song's title flipping in, a record, an
equalizer). Genius had no page (sections by hand, one per song); Whisper looped on one song and went silent on
another - re-run medium.en on the vocal stem for just those spans. All prop moves in one file (`bieber_props.py`,
plan picked by --model). The music ended 4 s before the file: trim before the stories go on.
Second example: Taylor Swift "Opalite" (2026-11-30, video cut to start at 46.963 s, song trimmed to 3:59);
stories `scripts/stories/scenes/opalite_*.py` (shared art + `choruses()` hook finder in opalite_common.py).

```
song_to_package (base build, ShowFolderAI) -> map_sequence (-> TARGET) -> stories + faces + props (TARGET)
   -> lyric/audio fixes -> fit_story_pictures + end fade -> render + review (TARGET)
```
The worked examples below were built the old way (AI -> QA -> production); their scripts run the same on TARGET.
Run from the repo root with `PYTHONPATH=src`. xLights automation is on port **49913**. After EVERY edit of an .xsq run
`python scripts/check_xsq_refs.py SEQ.xsq` (must say "mismatched: none").

## 0. Cut the source video (when the song starts late)
**Keep the downloaded video file exactly as downloaded** (user 2026-12-02: no re-encoding / cropping of the file).
Black bars and the matrix's shape are handled in the Video effect: `python scripts/fit_video_crop.py SEQ [--model
"Matrix Garage Left"]` finds the bars (ffmpeg cropdetect) and sets a centred crop with the model's aspect. **The video
goes on Matrix Garage Left (48x27) since 2026-12-11** (user: "place the video on the left garage going forward");
Garage Right (66x44) gets the garage story + the shader-replacement effects instead. A late song start is the Video effect's
`E_TEXTCTRL_Video_Starttime` (seconds into the file, e.g. Opalite 46.963), not a cut file. The audio mp3 is still
made from the Opus stream as below. (The text below describes the old cut-file way - don't cut new files.)
Music videos often open with a skit. Find the exact first frame the user wants (`ffmpeg -ss A -t 4 -i V -vf
"select='gt(scene,0.2)',showinfo" -f null -` lists shot cuts; tile frames around it to check), then cut once and use
that file everywhere: `ffmpeg -ss <t> -i V -vf crop=<pillarbox> -c:v libx264 -crf 16 -c:a aac -b:a 256k
AI/Videos/<Artist>-<Title>.mp4` (`cropdetect` finds black side bars; Opalite: 640x360 with 4:3 content ->
`crop=480:360:80:0`), mp3 from that cut, open it for the user to check. Copy the video into TARGET/Videos too. The original stays in Downloads (user: not needed going forward).

## 1. Base build in ShowFolderAI
Flags, `--redo` steps, lyrics troubleshooting, enhance_layout options, colour-story roles and packaging: see
`base-build.md` in this skill's folder (it replaces the retired song-to-package and eclipse-song-pipeline skills).
- **Audio quality** (user, Fireball: "is the audio muffled?"): the mp4's AAC 128k track cuts off at ~16 kHz. Take the
  audio from YouTube's Opus stream instead: `yt_dlp -f 251` (opus 134k, 20 kHz), check its offset against the mp4's
  audio (Fireball: 35 ms early -> `adelay=35:all=1`), `-ar 44100 -c:a libmp3lame -b:a 320k`.
- Local video: `ffmpeg -i Videos/<file>.mp4 -vn -c:a libmp3lame -q:a 2 AI/<Artist>-<Title>.mp3`, then
  `python scripts/song_to_package.py AI/<Artist>-<Title>.mp3 --track "<Title>" --artist "<Artist>" --name <Artist>-<Title> --show AI --look-video <mp4> --palettes <name>.story.json --video-model "Matrix 2" --video-crop-x 12 --no-images --no-preview --port 49913`
  (`--look-video` = a video on disk sets the colour story and feeds `--video-model`; YouTube links work as before).
- Colour story (`<name>.story.json`, roles per section, see base-build.md): look at a contact sheet of the video
  (`ffmpeg -vf "fps=1/26,scale=160:90,tile=4x3"`) and blend its look with Christmas colours. Patient Zero: icy blue/white
  verses (snow scenes), red/gold and red/green choruses (candlelit ballroom), white/gold peak, ice outro.
- Matrix 2 is 40x30 (4:3): a 4:3 video needs no `--video-crop-x`; a 16:9 one takes `--video-crop-x 12`.
- **Where does the song end?** The build's lyrics_align prints the lrclib length - compare it with the audio. After the
  song a video may run into dialogue (Opalite: a talk show from 3:59), which Whisper transcribes as "lyrics" and the
  section detector calls a chorus. Check the vocal level / the Whisper words after the lrclib length, show the user the
  shot change, and `trim_sequence.py --end` at the time they hear the music end (step 5).
- `--no-images`: the shared lyric_icons.json uses emoji faces; the user wants **drawn pixel art, never emoji faces**.
- Check the shader rotation: a shader that draws one big object (Fire World's planet) looks bad on the tree; it was
  dropped from shader_pool.json. Tie Die.fs dropped too (user 2026-12-04: "lets not use the Tie Die.fs"). Great Ball of Fire.fs dropped 2026-12-07 (user, Frosty: not needed on the tree). Swap such a shader on the tree by pointing its effects at another shader's ref.

## 2. Map onto the target show
**Check the name first**: the user may already own a sequence of that song in TARGET (Opalite: a 2025 album version
`Taylor Swift - Opalite.xsq` with .m4a) - never overwrite it. Name ours `<Artist> - <Title> (2026)` (year in the title
always, even with no older version; not "(Video)"), never refer to another version or where it came from in our
names or notes. **No apostrophes** in sequence / audio names ("It's" -> `Its`; map_sequence strips them).
`python scripts/map_sequence.py AI/<name>.xsq SHOW --name "<Artist> - <Title> (2026)" --map scripts/maps_ai_to_production.json --face-def "ChromaBulb Face" --video-nocrop --os-font-text "TV-Right=150"`
(`--video-nocrop` only for a 16:9 video. A 4:3 video on the garage matrix: leave it off and fit it with
`fit_video_crop.py`, step 0.) map_sequence never overwrites: move an old copy aside before a re-map.
- maps_ai_to_production.json: Matrix 2 (video) -> Matrix Garage Left (48x27, since 2026-12-11); Lyrics Matrix -> TV-Right
  (150x100, bold Arial sized per word); Matrix -> Matrix Garage Right (66x44); Mega Tree -> AA Mega Super Tree; Mega Topper -> Mega Super
  Star; Trees/Trees Stars -> Flat Trees/Flat Tree Stars; Pixel Forest -> PixStakes; Arches -> Arches + Yard Boarders;
  House Outline -> House Outline + Spiral Trees; FloodLights -> Floods; SS Spinner -> SS Spinner M; the four
  singing props -> Bulb Red/Green/Blue (male)/Yellow (female). SS Snowflake has no match (dropped).
- `copy_rows.py SEQ "AA Mega Super Tree=>AA Mega Tree:20" "Mega Super Star=>Mega Star" "Group - Flat Trees=>Group - Column Matrices" "Group - Flat Trees=>Group - Pixel Tree" "Eaves - Icicles=>Group - Pixie Poles"`
  (`:20` drops the tree's story layers; rebuild the tree story at the AA tree's size - **AA Mega Tree is 28x50**, not
  32x75: run the tree story on it with `--size 28x50`). Right after mapping there are no story layers yet, so `:20`
  copies nothing - leave it off and run the tree story `--overlay` on both trees.
- Production sizes to stage the stories at: Matrix Seeds 28x41 (`--size 28x41`), Matrix - ColL 16x20 (run the columns
  story with `--layout SHOW/xlights_rgbeffects.xml`), Matrix Garage Right 66x44 (the story door), Matrix
  Garage Left 48x27 (the video door). replace_shaders `--rows` takes "Matrix Garage Right" now.
- Then the flakes/spinners and the faces (step 4) - they don't depend on the stories.

## 3. Storybook scenes (matrix-scenes skill; all drawn pixel art, one story per prop, each different)
| Prop (size; production sizes in step 2) | Patient Zero story file | idea |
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
mirror/wavy (Canvas on), blurred spiral pairs (no Pinwheel, Galaxy or Curtain on the mega trees: overused). **Spirals on the mega tree fade in and out over 0.3 s** (user, Hit The Road Jack); vary each spiral pair (arms, twist, thickness, speed, blur, 3D, grow/shrink) rather than repeating one.
**Layered spirals between the tree scenes** (user 2026-12-26, The End Of The World: turned down blocks of pink, orange, teal and
violet; "these are all better choices" about this set): `spiral_looks.py` has six designs (Fine wrap, Soft 3D ribbon, Ribbon and
falling light, Glitter sash, Soft lattice, Aurora) in two colour schemes; `end_of_the_world_v9.py` places them by song part.
- One deep base colour (blue so far; try another per song only on a preview sheet first), pale champagne or ice lines, small sparkles, plenty of dark.
- Base = Color Wash with HFade in sub-buffer 25-75 (the front half): dark at the tree's edges, so the spirals seem to jump out.
- Tick Spirals 3D so bands are not hard-edged, with Thickness 24 or more (it shades the band). Blend mode Normal: Max and Additive failed.
- Quiet parts: Aurora, Fine wrap. Choruses: the ribbons. Key change: the sash. The two trees get different line colours and wind opposite ways.
- Slim any old Morph on the tree (Start/EndLength 2) or it floods the tree with solid colour.
**Mind the tree's width** (user 2026-12-04, Brightside: the 30-wide taxi was "the yellow thing on the bottom" - "we
need to keep the width in mind when we place text on the tree"): a 360 mega tree shows the street only about half its
strings (~16 of 32, ~14 of 28). Words and objects wider than that wrap round the cone and can't be read. Put words on
a tree as a vertical stack of letters (or a 3-4 letter word), objects at most ~half the tree wide; only backgrounds
(curtains, waves, skylines) go all the way round. matrix_scenes prints a WARNING for every picture that wraps on a
Tree model - fix them before the review render.
**Not just spirals** (user 2026-12-03, Mr. Brightside: "change up the simple spiral effects"): give each verse slot its own
effect and the chorus something with punch - `brightside_tree_layers.py` VERSE_FX / CHORUS_FX (cage Bars,
Meteors up, star Ripple, Fireworks, Butterfly, 3D Bars; Fan blades in the choruses). The user's older files render
Galaxy / Fan radii in pixels - in current xLights set `..._Scale=1` and size them as % of the tree (Galaxy End_Radius
~110, Fan End_Radius ~220); Wave and Spirograph don't read on a 28-wide tree; keep colours off the shader's own colour.
On a finished song: `swap_tree_spirals.py SEQ --model <tree> --plan stories/scenes/<song>_tree_layers.py
[--swap-colours]`, then `fit_story_pictures.py SEQ` again (an older song still on story videos: run fit_story_pictures
first - it takes the video layers off).
**No video: Garage Right tells the complete story alone, Garage Left only adds details, no words** (user 2026-12-19;
house rule 1 in docs/sequencing-rules.md, template `sns_garage.py`; it replaces the split-stage way below).
**No video = the garage matrices need a story too** (user, Hit The Road Jack): Matrix Garage Left/Right (48x27, Custom
models - matrix_scenes' stage mode refuses them) get one story drawn on a virtual 96-wide stage, run once per door:
`hitroad_garage.py` + `hitroad_garage_left.py` / `_right.py` (`--size 48x27`); things cross the gap on a shared path.
Font-6 words wider than ~40 px clip on 48 wide (use the 3x5 font
or `letters()`); the 3x5 font has no digits.
**Painted look (the user liked it, 2026-12-26):** shaded, lit scenes with `led_paint.py`; see "Painted pictures" in the matrix-scenes
skill and `eotw_minis_v2.py`. Use it for new stories.
Shared sprites/timing: patient_zero_common.py (`ART` ASCII maps, `art()`, `runs()` = the chorus runs from the hook words).
Look at the music video for scenes worth echoing (Patient Zero: snow, ballroom, night drive at 3:07-4:09) and ask what
the user noticed. Make each window/matrix its own story - never copies of each other (user preference).

## 4. Faces and the rest of the props
- Drawn singing face: `python scripts/ghibli_face.py SHOW/Faces/<Name> --name <Name> --size WxH` (Ghibli-style, 10 mouths x
  eyes open/closed); `add_face_def.py SHOW --images SHOW/Faces/<Name> --name <Name> --models "Matrix - 1L"` (xLights must
  not have that show open); `set_faces.py SEQ --face "Matrix - 1L=<Name>:Auto:Lyrics"`. **xLights has TARGET open?**
  (Bieber Megamix 2026-12-11) don't juggle show folders (it can lose the House Preview viewpoint): copy
  `TARGET/xlights_rgbeffects.xml` to a temp folder, run add_face_def on that folder (image paths are absolute), then
  `embed_faces.py SEQ --face <Name> --layout TMP/xlights_rgbeffects.xml --model "Matrix - 1L"` - the sequence carries the
  face; add it to the real layout later with xLights closed. The user preferred the drawn face
  over the photo "Taylor" face (photo faces have no eyes-closed images: use `:Open` for them or they flash red).
  **Match the face to the video** (user, Opalite): `--look opalite --name OpaliteTaylor` draws her look in that video
  (wavy chestnut hair, bangs, opal hair clip, red dress neckline); add another entry to `LOOKS` in ghibli_face.py for a
  new video (hair colours + an extras function) and show the user a side-by-side before installing it.
- **Lyric matrix / singing face out of sync after an lrclib build** (Mariah Carey 2026-12-02, user: "the lyric matrix is
  not matched very well ... nor does the singing face"): on a video edit one lrclib offset may not hold all song, and
  the lines the aligner gives up on keep lrclib's time (9 lines 1-3.6 s off). After `--redo fix`, run
  `python scripts/whisper_anchor_words.py SongWork/<name>/fixed.json` (shifts each off line by its median offset to
  the same words in Whisper, anchors words to Whisper's word times, spreads the rest by letter count; counts only),
  `--redo xsq`, then for copies that already have stories: `copy_timing_tracks.py AI.xsq SEQ` (lyric
  tracks by name) + `retext_lyrics.py SEQ --model TV-Right --width 150 Lyrics`, and re-run the word-timed stories
  (strip the house group's moments first - it is an --overlay row).
- **Embed the face in the sequence** (user 2026-12-02; Sequence Settings > Faces): after set_faces, on TARGET
  `python scripts/embed_faces.py SEQ --face <Name>` - the 20 images go into <SequenceMedia> (Faces/<Name>/...) and the
  definition into <FaceDefinitions> (must follow SequenceMedia). The Faces effect uses the model's face of that name
  first, then the sequence's, so the song plays its face on any layout / from a package.
- **Face name collision** (Mariah Carey, 2026-12-02): the user may already own a face def with the singer's name
  (production 'Mariah' -> SHOW/Faces/Mariah). add_face_def then says "already has X" and keeps
  THEIRS - name ours `<Name>Drawn` and never write into an existing Faces/<Name> folder.
- **Gnomes** (Nelly = female singer, Nellis = male): everything - faces, eyes, song colours, brims, duets - is in the
  **singing-gnomes** skill. Each gnome sings only its own singer's parts: one singer = the other gnome stays dark, a duet = both.
- **No male singer but a call-and-response?** (Hit The Road Jack, user chose a duet) measure each phrase's pitch
  (librosa.pyin on the vocal stem: lead ~230-330 Hz, answers ~400+ Hz), split the Lyrics track into "Lyrics - Lead" /
  "Lyrics - Backing" (phrase, word and phoneme layers by phrase), Nelly Gnome sings Lead, Nellis Gnome sings Backing.
- **Eyes shut through some words** (user, Mr. Brightside): `python scripts/faces_eyes_closed.py SEQ --models "Bulb Red" "Bulb Green"
  "Bulb Yellow" "Bulb Blue" --closed "cant look"` (splits each Faces effect, Eyes=Closed through the phrase).
- Bulb colours: `set_faces.py SEQ --palette "Bulb Red=#FFFFFF,#FFFFFF,#FF0000,#FFC020"` (slots: mouth, eyes, outline,
  socket); vary them per bulb.
- Flakes/spinners: `python scripts/add_spinners_flakes.py SEQ --chorus "a-b;c-d;..."` (ChromaFlakes, EFlake46, SS Spinner
  L/R from the user's own moves in spinner_flake_moves.json), then ALWAYS the submodel passes (user 2026-12-02, "great
  improvements" - the standard for every new song; they detect the middle spinner under either of its model names):
  `add_ornaments.py`, then `add_spinner_submodels.py SEQ --chorus ...` (SS L/M/R + ornaments) and
  `add_flake_submodels.py SEQ --chorus ...` (ChromaFlakes + EFlake46) - details in step 5. Re-run them on the
  TARGET copy after mapping (or check its spinner/flake rows came across), then add_end_fade.
- **Spiral X NSR trees** (user 2026-12-02; dark in every pipeline song before - not in maps_ai_to_production.json):
  `python scripts/add_nsr_trees.py SEQ --chorus "a-b;..." --hook <word>` on TARGET. Verses DECORATE the
  tree (green body, the 12 balls light one per bar from the top and stay, slow spiral climbs taking turns); choruses
  a stage per 2 bars (both climb to the star / ball cascade + front swoosh / outline fall / a ball-per-beat race /
  call and response); both stars burst together only on the hook word (Brightside 'brightside', Carly 'cries',
  Mariah 'wish'). `--ornaments "#hex,..."` = the ball colours from the SONG'S THEME (user; repeats fine), with
  Sparkle to music on the balls (user). Moves in spinner_designs.py NSR; parts: Spiral Big / Front Spiral climb from the base (y 0->100),
  Ball 1-12 in rows from the top. Tree 2's 'Spiral and Star' was vertical (tree 1 horizontal) - fixed in both layouts.
- **Mini trees** (user 2026-12-04: "do we sequence the mini trees?" - Lg/Md 360 Mini Tree Coro - 01L/02R were dark
  in every song before): a 3-line `<song>_minitrees.py` wrapper around `stories/scenes/minitrees_generic.py`
  (`make_build(choruses, song_palette.load(STORY), pins=..., rings=...)`, see brightside_minitrees.py; a duet passes
  `cues_path=` so the Md pair sings with her, the Lg pair with him). Run it once per tree, on the tree models (Group -
  Mini Trees L/R also hold the FlatTrees: never the groups). They are Tree models, so pass `--size`: Md 10x10, Lg 10x17.
- **Moving heads: only a few pops** (user 2026-12-04: "only use it when the sequence really needs a pop"):
  `python scripts/mh_pops.py SEQ --pops "61.43:burst:2,113.33:cross:2.5,...,211.38:fan:4.5"` clears every MH-1..8
  effect and fires 4-6 white pops (burst / cross / rise / fan). Pick the first chorus downbeat, the biggest loudness
  lift (mean dB of the 2 s after vs the 2 s before), the last chorus, the last hook word and a slow fan on the held
  final word; snap each to the Beats track. Works on the AI build before mapping or on a finished TARGET
  copy; a re-run keeps the first `.premh` backup. Each gap before a pop is a dark LINKED Moving Head effect (pan/tilt only,
  "Link end position to next" on) holding the pop's start pose, so the heads are in place before they light (user). A new build can skip the heads with `enhance_layout --no-heads`.
- **Whole-show Shockwaves on single hits** (user 2026-12-04, Brightside's two intro cymbals): find stand-alone crashes
  as high-band (> 6 kHz) onsets in a quiet stretch, then `python scripts/add_house_shockwaves.py SEQ --hits
  "1.387,3.016"` puts one white-to-gold ring (1.1 s) per hit on the top layer of the "(last group)" row so it sweeps
  across the whole house. A re-run replaces its own rings; backup `.preshock`.
- **A background behind each singing face** (user 2026-12-04): `python scripts/face_backgrounds.py SEQ --palette
  STORY.json --bg "Matrix - 1L"` (dark wash of the song's verse colours + a dim twinkle under every Faces span), or
  hand-picked `--bg "Matrix - 1L=#4A0610,#2A0308:#A07818,#605020"` (Brightside: theatre velvet + gold glitter). Keep
  it dark so the face reads. The drawn faces are transparent PNGs (`face_transparent.py` for older folders); the face
  def is `ImagePlacement="Scaled"` (add_face_def), so it fits any matrix size.
- **House outline variety** (user 2026-12-04: the outline ran one Left-Right / Right-Left chase per bar all song):
  `python scripts/add_house_hv.py SEQ --chorus "a-b;..." --story STORY.json --seed <song>` - the whole outline takes
  turns with Group - House Horizontals + Verticals (8-bar phrases in verses, 4-bar blocks in hooks) and each stretch
  uses another SingleStrand variation from the user's own (call and response by beat, mirrored whole-house sweeps,
  From/To Middle, Dual Chase, Bounce, Skips, 3-chase Color Mix, Group All verticals). Then add_end_fade.
- **"99 Whole House w Matrix (last group)" must stay the LAST row in the master view** (user): its Min-blend fade
  renders last. matrix_scenes now adds new rows above it; any other script that adds a row -> re-run add_end_fade.
- **Singing-face matrices stay live effects** (user 2026-12-04): Faces + the background are never baked. Since
  2026-12-07 nothing is baked at all - fit_story_pictures.py converts the pictures on a singing matrix (Matrix - 1L)
  too and leaves its Faces effects alone (Garth 1L: bit-exact vs before).

## 5. Lyrics and audio fixes
- **Eaves - Icicles: no `wave` / `wave2` looks** in add_icicle_looks plans (user 2026-12-11, Rivers of Babylon at 3:10:
  "that squiggle ... looks wrong" - the mined Wave ran up and down the 16-row icicles; even run lengthwise it reads as
  chain links). Use drip / drip2 / sparkle / twinkle / garlands / comets / fireworks / chase / marquee.
- Flat trees: `python scripts/replace_vu.py SEQ` swaps enhance_layout's VU Meter blocks on Group - Flat Trees for the
  user's own moves (spirals / wave / bars in verses, climbing chases + fills + a pinwheel in choruses; user: too much VU).
  `--rows ... --style stakes` does another group with a different order.
  Then `python scripts/pair_flat_trees.py SEQ` (user: pair them up rather than all 6 doing the same thing): the moves
  go onto FlatTree-1..6 by neighbour pairs 1+2 / 3+4 / 5+6 (user; not mirror 1+6) - a different move per pair in the 2-bar blocks, beat chases
  ping-pong pair 1 -> 2 -> 3 -> 2, Morphs pair by pair; the group keeps its Shockwave layer. Re-run add_end_fade.
- Pixel pole snowflakes (Pole 1..5 = Pole N Sflake 1-3 + Pole N Star): `python scripts/add_pole_flakes.py SEQ --chorus ...`
  - shockwaves on the flakes in a pattern per 2 bars (user: not always the same direction): up / down the pole (climb,
  fall, bounce, middle out, sparkle - Sflake 1 is the TOP flake in the layout) x along the row (waves both ways,
  odd / even, outside in, centre out, together); stars flash on chorus downbeats. `--seed <song>` keeps re-runs the same.
- Triple arches (Group - Triple Arches): `python scripts/add_triple_arches.py SEQ --chorus "a-b;..."` - a variation on the
  arches from the user's own triple-arch moves (half-bar ping-pong chases, chorus fill/chase per beat + Morph per bar,
  Bars opening each chorus, a Shockwave after it), in the house outline's colours.
- Arch chase variety: `python scripts/vary_chases.py SEQ` (user: not always Left-Right / Right-Left) - every 3rd chase on
  Group - Arches / Yard Boarders / Triple Arches (by ping-pong pair) becomes Bounce / From-To Middle / Dual Chase, some
  with 2 chases or a Head-and-Tail fade; rows start the cycle at different places so arches and borders differ.
- Ornaments (Ornament Left/Right, spinner-like, 18 submodels): `python scripts/add_ornaments.py SEQ --chorus "a-b;..."`
  (the user's own ornament moves, ornament_moves.json; same timing scheme as the SS Spinners, L/R mirrored).
- **Spinners + ornaments on submodels** (user 2026-12-02, Pretty Baby v2): `python scripts/add_spinner_submodels.py SEQ
  --chorus "a-b;..."` replaces SS Spinner L/M/R (the middle one has another name on QA) and Ornament L/R rows: chases, hits and
  beds on ~20 submodels per spinner / 10 per ornament (spinner_submodel_moves.json from mine_submodel_moves.py), a new
  submodel set per section, and a STAGE per 2-bar block so only some of the 5 props play (centre solo, L/R pair,
  ornament pair, call/response, walk across, outside-in; choruses add trio, even/odd petals, all five on the opening).
  User: **no submodel groups** (Group - Spinners etc.) - single submodels give more distinction - and not all 3 / 5 at
  once. Fades on (beds 0.5 s in/out, chases 0.25 s out, hits 0.2 s out). Run it after add_spinners_flakes/add_ornaments.
  Props that sit a block out keep a slow bed (user: v2 "too empty"). Small centre parts never alone (user): ornament
  Center Flake / Ring 1 Inner / Center Star and spinner 60/61/63/64/53-55/58/59/62/Inner Bands share the move with an
  outer part (Outer Ring, Petals, 70 Outline, 35 Outer Rings, 65 Outer Balls, the outer twin). Geometry-designed moves
  (`spinner_designs.py`, user liked all): ornament breathing rings, centre burst, clock hand, firework, ring walk,
  little wheels, weave, flower open, ticking rim, heartbeat; spinner rings step, bands close/open, swirl turn, star
  sparkle, explosion, diamond walk, spoke burst - stages design_orn / design_ss / design_mix / design_all.
  See a prop's parts: `python scripts/draw_submodels.py "SS Spinner L" OUT --scale 1.5 --match '^\d\d '`; preview the
  designs: `python scripts/build_design_preview.py BASE.xsq "<show>/Spinner Designed Moves.xsq"` + render_model_clip.
- **Flakes on submodels** (user 2026-12-02): `python scripts/add_flake_submodels.py SEQ --chorus "a-b;..."` after
  add_spinners_flakes - replaces ChromaFlake 01L/02R + EFlake46 rows: designed moves (CF arm clock / snowburst /
  spoke swap / heartbeat / frost; EF burst out / star size / weave / bloom / arm clock / backlight glow) + the user's
  own chases, stages (ChromaFlake pair, EFlake solo, arm relay L -> R, call/response, all three, burst together), a
  whole-flake Shockwave only on each chorus's first downbeat (was 82 per flake), quiet beds for flakes sitting out,
  Inner Star / Petals always with Tips. Preview: build_design_preview.py ... --families CF EF.
- Swear word: `python scripts/lyric_edit.py SEQ.xsq --scrub <word> --json WORK/<name>/fixed.json --json .../words.json`
  and `python scripts/radio_edit.py <show>/Audio/<name>.mp3 --cut START-END` (demucs: drops only the vocal for the span,
  music continues; original kept as .explicit.mp3). Tighten START-END on the printed vocal levels. Do it for every
  copy of the audio/sequence (AI build and TARGET).
- Where does the song end? Music videos run on (Patient Zero: music ends 4:52, file 5:12 of room tone). Check the
  level, then `python scripts/trim_sequence.py SEQ.xsq --end 295` (audio cut + 1.5 s fade, duration, effects trimmed)
  and re-run every matrix_scenes story - their endings (candle out, waltz out, globe star) count back from the end.
- A word Whisper split in two ("someone" heard as "some more"): `lyric_edit.py SEQ.xsq [AI.xsq] --merge "some more=someone"
  --json .../fixed.json` (word layer, phrase labels and the Text effects on the lyric matrices/TV). Read the chorus words
  back after the build - hook finders must tolerate a missed word (Fast Car chorus 2 had no 'city').
- **Repeated words on the text matrix** (user, Beat Farmers 'Happy Boy': 'hubba hubba hubba' read as one held word -
  each word's Text effect ended where the next began): `python scripts/blank_repeated_words.py SEQ --model TV-Right`
  (AI copy: `--model "Lyrics Matrix"`) ends each repeat 80 ms early so the word blinks. Do it on every song.
- **Faces trading words back and forth** (user, Teknova 'Popcorn 2k18' instrumental: "each of the singing faces doing
  the pops back n forth"): `python scripts/pingpong_faces.py SEQ --faces "Nelly Gnome,Nellis Gnome,Bulb Yellow,Bulb Red,
  Bulb Green,Bulb Blue"` (yard order, left to right) gives each word to ONE face, bouncing end to end; `--group a-b=faces`
  limits a span to some faces (Popcorn: bulbs in intro/builds, the two gnomes trade in the breaks), `--together t,...`
  = every face at once (the drop hits). Writes "Pops - <face>" tracks and repoints the Faces effects; give the gnomes
  their Faces first with set_faces (track "Pops - Nelly Gnome"), then re-run add_end_fade with --also on all six.
- **Instrumental 'pops' from the melody stem** (EON Popcorn, user: "when do the pop words show - they seem somewhat
  random" - full-mix onsets left 6-12 s gaps in the drops): demucs htdemucs 'other' stem, then
  `python scripts/melody_pops.py stems/other.wav SEQ.xsq SongWork/<name>/fixed.json --rel 0.5` (onsets snapped to
  the Beats track's eighths, one threshold for the whole song), then `--redo xsq` and the TARGET chain again.
  Spiral X balls pop with them: `add_nsr_trees.py ... --pops Lyrics` (a ball bursts white -> its colour with sparks
  on each pop, the trees taking turns; the ball's own effect is cut around the burst - submodel rows have one layer).
  Pictures that are just a blob of colour (Popcorn's big yellow kernel on 1L) don't read - draw a recognisable
  object (a microwave with a puffing bag) instead. One garage door dark: run the two-door story on the other
  door alone (popcorn_garage.py 'both').
- A sung-out last word: `lyric_edit.py ... --hold zero=2.7` (Patient Zero's final "zero" fades for 2.7 s, Whisper had 0.4 s).

## 5b. End fade (always, last step before rendering)
Fade-in (user, Mariah Carey): `--fade-in SECS` brings the whole house up from black over the intro (a white Min-blend
On ramping 0 -> 100) - use it on songs with a quiet intro, ending just before the first sung word.
`python scripts/add_end_fade.py SEQ.xsq` - the user's own fade-out: an On effect on "99 Whole House w Matrix (last
group)" over the last 0.65 s, black, layer blend Min, On end 0, 0.2 s fade out; that group must be the LAST model row in
the master view (the script moves it). Hit The Road Jack (user): the fade starts ~5 s sooner - `--secs 5.65`; the script keeps the group's other layers (display-wide shockwaves, `hitroad_shockwaves.py`: bass-band onset peaks, radius 0->135, width 6->16 with Scale on for a whole-display buffer). **Dance tracks** (Fireball, user: 67 were too many): the bass-hit rule fires every few seconds on a constant kick - put the display-wide shockwaves on the title hook word only (`fireball_shockwaves.py`: the 8 sung 'fireball's). Props outside that group (singing bulbs, gnomes) need `--also "Bulb Red" ... "Nelly Gnome" "Nellis Gnome"` (user: they stayed lit through the fade). Re-run it after any trim (it keys off sequenceDuration), after map_sequence and after any script that adds rows
(add_ornaments / add_spinners_flakes / add_spinner_submodels / add_flake_submodels append rows below it) - it must be the very last step.

## 6. Render and review (TARGET)
- **Last step before the render - fit the story pictures** (user 2026-12-07; replaces the story .mov videos of 2026-12-02,
  made because someone importing a song onto a different-size matrix got small, misplaced pictures - our story Pictures
  are 'No Scaling' + 'Offsets In Pixels', pixel-exact for OUR sizes). With the sequence closed in xLights:
  `python scripts/fit_story_pictures.py SEQ.xsq` then `check_xsq_refs.py`. It finds every story row (pixel-exact
  MatrixScenes pictures, or a leftover story video layer, which it removes first), reads each row's buffer size from the
  layout (Matrix / Tree / Custom; `--size "MODEL=WxH"` overrides) and redraws each Pictures effect on a full-matrix
  transparent canvas with 'Scale To Fit', offsets 0: a still = one PNG; a slide / hop / pop-zoom = an embedded frame
  series (`<Image><Frame time="25">`, xLights 2026.21+), one frame per sequence frame - Scale To Fit ignores Start/End
  Scale and % offsets step 1%, so the motion is drawn in. Unused video entries and replaced sprites are pruned, so
  map_sequence / packaging carry no .mov. Checked on Garth (Friends In Low Places v2): own layout bit-exact except
  0.1-0.3 s pop zooms (1-px resampler differences); on QA sizes the scenes scale into place, but a different aspect
  (ColL 16x20 -> 8x40) squashes them, as the Video effect did. Re-running is safe. `scripts/refresh_story_songs.py`
  does it (plus the current prop passes) for finished songs. story_to_video_layer.py is no longer part of the pipeline.
- `switch_show`, close/open the sequence via automation, `render_clip(..., port=49913)` (no width/height: the user does not need HD review renders) to
  `<show>/HousePreviewVideos/<name> vN.mp4` - a NEW vN each time (the user may be watching the last one).
- **Let a render finish.** Cancelling render_clip does not stop xLights' export; a new request then leaves xLights deaf
  (restart it). Several xLights copies may be open: use the one listening on 49913.
- **Never render_model_frame an odd-sized model** (48x27, 13x27, 25x24, ChromaBulbs...): xLights' libx265 fallback crashes.
  Check those in the full house render.
- Before rendering: xLights must have TARGET open - `changeShowFolder` to TARGET (sent ALONE, read the result) AND
  `switch_show("ShowFolder3D")` (or the target's MCP name), openSequence by full path, check getOpenSequence.
  Other sessions may be driving xLights on 49913/49914: check before switching folders.

## 7. YouTube upload (optional, last - only once the user approves the review render; ask if they want it)
- Render once more in HD at the SHAPE of the House Preview pane: ffprobe a review render (no width/height), keep its
  ratio (1066x526 -> `width=2560, height=1264`). Forcing 1920x1080 on a wider pane crops both sides (2026-12-20). Save to `<name> vN HD.mp4` on the SAME xLights instance as the review
  renders (its House Preview viewpoint is the right one), check a mid frame, and copy it to
  `HousePreviewVideos/YouTube Uploads/<Artist> - <Title> - House Preview.mp4`.
- Write the `.txt` beside it (TITLE / DESCRIPTION / TAGS / SETTINGS with `Playlist: House Previews 2026`,
  `Audience: Not made for kids`; copy an earlier one). The description ends with the user's line (2026-12-11):
  "Want this sequence for your own display? Find it at https://xlightsseq.com. If you enjoyed the show, you can leave
  a tip at https://buymeacoffee.com/DarylE - thank you!". "What to watch for" comes from the song's story scripts;
  **check which matrix carries the music video** (Video effect rows in the .xsq: Garage Right before 2026-12-11,
  Garage Left from Boney M on) - a Jonas description said "left" and had to be fixed.
- Let the user watch it, then `python scripts/youtube_upload.py "<mp4>"` only when they say so (or they right-click >
  Send to > YouTube upload). Private by default (unverified API project); the user makes it public in Studio.
- **Quota: ~6 uploads/day** (10,000 units; an upload is 1,600). For more, the user uploads the .mp4s in YouTube Studio
  (no API quota) and we set title / description / tags from the .txt with `videos().update` + add to the playlist
  (~100 units each; `--fill` stops cleanly at the quota and re-running finishes the rest). A fresh update can read back
  stale for ~20 s. **The channel also caps uploads at ~15/day** (Studio and API together - hit on 2026-12-11), so a
  big batch is rendered and staged at once but uploaded over several days.
- OAuth files live in `%APPDATA%\xlights-youtube\` (channel "xLights Sequence Previews"), never in the repo. Not the
  browser: Claude in Chrome's file upload stops at 10 MB.

## Lessons (2026-11-30)
- **Compare the repeated lines with each other** (The End Of The World: the last "don't they know it's" came out as "don't blame don't
  it's", found by the user at 2:14). If a returning line differs from its earlier versions, listen again before the review render.
  `end_of_the_world_v11.py` fixes the line, words, mouth shapes and TV words of a finished sequence.
- **Whisper mishears a repetitive cover** (Hit The Road Jack: 'hit the road' -> 'check me out' / 'check your arms',
  a 90-word loop in 2 s) and lyrics_align only fixes phrases already >= 0.5 similar. If lrclib has synced lyrics whose
  times match the vocals, build words.json from the lrclib lines (backup words.whisper.json), `--lrclib-id N --redo fix`,
  then check the 'missed lines filled' - drop a filled line stretched over silence from fixed.json and `--redo xsq`.
- **Face def on TARGET while xLights has TARGET open**: close the sequence, `changeShowFolder` (automation command,
  force=false) to AI, add_face_def, change back, openSequence by FULL path. Never call the MCP's
  `switch_show` for this: it changes the show the render tools resolve `sequence_name` in, so render_clip then opened
  the AI copy of the song into the target layout - a dark house with only moving heads lit (v1-v4 of Hit The Road Jack).
  After any show juggling: `switch_show` back to the target show and check `getOpenSequence` shows the TARGET path before rendering.
- **changeShowFolder can be refused** ("Layout has unsaved changes", Mr. Brightside 2026-12-02): send it ALONE, read the
  result, and only then switch_show / openSequence / render. Sent in one batch, the production sequence opened in the
  wrong layout and rendered there (deleted). Never force it - the unsaved layout changes may be the user's; ask.
- **Solid red tree = a missing embedded picture.** matrix_scenes used to drop all of a prefix's pictures on every run,
  so running a story on the second tree deleted the first tree's size-specific pictures (Fast Car's road32x75). Fixed
  (only re-added pictures are replaced, unused ones pruned); check_xsq_refs.py now reports missing pictures too.
- **Colour story: give each role a different hue within a section** (user on Opalite v1: "very monotonic, each section
  pretty much one color" - every role had the same pair). Spread the palette across props (e.g. verse: teal outline, pink
  trees, lavender arches, purple floods). Christmas red/green goes into the choruses of Christmas songs only.
- Re-running song_to_package `--redo xsq` after a trim rebuilds at the untrimmed length: trim again, then redo the TARGET
  chain (move the old TARGET .xsq aside - map_sequence never overwrites).
- matrix_scenes refs: new EffectDB/palette entries must index by table position (files from map_sequence contain
  duplicate entries); a wrong ref showed solid red windows and missing pictures. Fixed - but always run check_xsq_refs.
- The copied "Lyrics" track used to upper-case phonemes: "ETC" matches no mouth and flashes red. Fixed in enhance_layout;
  27 older ShowFolderAI files were patched (backups .preetc).
- Floods used to be one static wash per section; enhance_layout now breathes/pulses them (`add_floods`).
- The user likes: drawn pixel art, hook words shown big (TV, columns), scenes echoing the video, each prop unique,
  things that cross between neighbouring matrices (the minis' wall).

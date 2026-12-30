# Base build reference (step 1): song_to_package.py + enhance_layout.py

**Folders:** SHOW, AI, QA, WORK and FPP below are this computer's folders. `python scripts/local_paths.py` prints them. To change one, write
`scripts/local_paths.json` (not in the repo), e.g. `{"show": "D:/Lights/MyShow"}`. Never put a drive letter in a script: `import local_paths`.

Folded in 2026-12-11 from the retired song-to-package and eclipse-song-pipeline skills. `song-history.md` step 1 gives the
command used for house songs; this file is the detail behind it.

## song_to_package.py
```
python scripts/song_to_package.py <YouTube URL | mp3> [--name "Artist-Title"] [--track T] [--artist A] [--show AI]
    [--look-video mp4] [--palettes story.json] [--video-model "Matrix 2" --video-crop-x 12] [--cues cues.json]
    [--lrclib-id N] [--lyrics-file f] [--source-url URL] [--faces-only] [--with-media] [--no-images] [--no-preview]
    [--dancer] [--port 49913] [--redo words|fix|xsq|sections|preview|package]
```
Pipeline: `fetch_video` -> `transcribe_words` (Whisper) -> `lyrics_align` -> `song_to_singing_props` -> `enhance_layout`
-> `song_sections` + `lyric_images` -> render preview -> `package_xsqz`. Each step is skipped when its output exists;
`--redo STEP` re-runs from that step on (`--redo fix` after changing lyrics, `--redo xsq` after editing fixed.json).
About 2.5 min for a 2-4 min song. Writes into the show folder:
- `<name>.mp3`, `<name>.xsq`: 4 lyric timing tracks + one Faces effect per singing prop (Singing Tree Male/Female split
  phrases by pitch; Singing bulb Red/Green sing everything). `--cues cues.json` (`[[t, "female"|"male"|"all"], ...]`) forces voices.
- `SongWork/<name>/`: `words.json` (Whisper), `fixed.json` (corrected + aligned), `song16k.wav` (the vocal stem), `lyrics.txt`.
- `packages/<name>.xsqz`: rgbeffects, networks, the .xsq; **no audio** unless `--with-media` (buyers supply the song;
  use `--with-media` for review builds the user imports into xLights).
- **Docker Desktop must be running** (karaokeer container: Spleeter + NUSAutoLyrixAlign).
- Name / lrclib lookup: YouTube music tags, else the cleaned video title; check the printed `lrclib track=... artist=...`
  line and override with `--track/--artist/--name`.
- Music video on a matrix: `--video-model "Matrix 2" --video-crop-x 12` (Matrix 2 is 40x30, 4:3; Matrix is 2:1 ->
  `--video-crop 6`); copied to `<show>/Videos/<name>.mp4`. Video colour-panel brightness 150 (`--video-brightness`).
- Local video instead of a link: extract the mp3 and pass `--look-video video.mp4` (its hues set the colour story).
- `--dancer`: line-dance pixel dancer on the Mega Tree / Matrix (Cupid Shuffle). `--faces-only`: singing props only.

### Lyrics: what goes wrong and how to fix it
- Whisper decides *what was sung and in what order*; lrclib only fixes words inside phrases that clearly match a lyric
  line (similarity >= 0.5 with >= 3 shared words, or >= 0.4 with >= 4), stretches <= 5 words with counts within 2.
  Covers differ from the original recording, so lrclib text is never forced in whole. Below 0.35 lrclib is ignored.
- Uploader lyrics come first: the video's manual captions, else lyrics in its description -> `SongWork/<name>/lyrics.txt`.
  Description lyrics written as paragraphs (lines > 80 chars) are skipped ("lrclib: no close match"): type the lyrics
  one sung line per row and `--redo words`. Text-speak (u/ur/im) in a description: clean to normal spelling, `--redo fix`.
- `fill_gaps` puts missed lyric lines where the vocal stem shows singing - check every "missed lines filled" entry by
  ear: it can put a verse over scat ("ba ba ba") or silence. Drop bad ones from fixed.json, `--redo xsq`.
- Words the aligner still gets wrong: edit fixed.json directly (keep each word's s/e, spread new words over the old
  span) and `--redo xsq`. Words missing from the aligner dictionary come back as `BREATH*`; our word is kept as the label.
- Diff fixed.json against Genius before the first preview (see memory: genius-lyric-diff); on repetitive songs see
  `song-history.md` Lessons (lrclib synced lines + `--lrclib-id N --redo fix`).
- Trimming: re-encode from the untouched original mp3 in one pass, then `--redo words`; to cut only the end, drop the
  phrases past the cut from fixed.json and `--redo xsq`. Cut where the audio decays to silence, not mid-note.
- Aligner runs in the container via `scripts/nus_small_align.sh` (lang dir of only the song's words: 2-3 GB instead of
  ~14.5 GB RAM). From Git Bash set `MSYS_NO_PATHCONV=1`. lrclib `q=` search often 503s; track/artist search retries.
- Sections track (`song_sections.py`): labels from the Genius page via headless Chromium (Genius has no lyrics API and
  403s scripts); `--genius-url` when the guessed URL is wrong; cached in SongWork/<name>/genius.txt.

## enhance_layout.py (the house props in the base build)
`python scripts/enhance_layout.py <xsq> [--palettes story.json] [...]` - makes `<xsq>.bak` once; to re-run copy the
.bak over the .xsq first (never on a file the user has edited by hand - patch that in place instead).
- From detected bars/sections: Outline chase per bar; Trees VU Meter per section + chorus Shockwaves; Tree Stars
  ping-pong; Mega Tree / Matrix shader per Trees block under an Average-blend one-colour On tint (the user's technique;
  changes only when the Trees block changes); Arches chase + Ripple; Stars / Topper Shockwave on chorus downbeats;
  Icicles wash; Floods breathe per 2 bars / pulse on chorus beats; Music Sparkles ("reflect music" only, never a
  frequency, not on floods or the tint); Radio_EFL "NOW PLAYING" text with the real artist; Lyrics Matrix one Text effect
  per sung word (from a timing track named exactly "Lyrics"); SS Spinner chases; moving heads (white, pre-positioned with
  "Link end position to next" dark moves; pan patterns, speed capped at 120 deg/s).
- Per-song look: the song name seeds the shader rotation from `scripts/shader_pool.json`; `--look-video` takes the
  video's hues; `--classic-look` = the old fixed look.
- Colour story (`--palettes <full path>/story.json`): sections verse, pre, chorusA, chorusB, peak, outro, each with roles
  outline, trees, arches, stars, topper, icicles, flood, megatree (3 colours), plus `sparkle` per section. Default = amber
  verses, red/gold and green choruses, white/gold peak, red/white outro.
- Options: `--half-time` (tempo detected double), `--sections sections.json` (`[[start, end, "verse|chorus|...", energy]]`
  when detection misplaces the chorus), `--drops auto|22.5,67.3` (whole-house flash + one solid white ring per bass drop),
  `--more-moves` (extra MH patterns, Meteors on icicles), `--mh-hits` (heads flash on drum accents), `--no-heads`,
  `--no-radio`, `--no-lyrics`, `--no-ss-props`.
- Never put two overlapping effects on one layer; section boundaries sit a little BEFORE the grid bar. The first
  EffectLayer in the xsq is the top layer. Tempo/section detection is unverified: if bars look half/double speed, say so.
- `lyric_images.py` (emoji lyric pictures) is skipped for house songs (`--no-images`): the user wants drawn pixel art.

## Rendering from ShowFolderAI (rarely needed now - review renders are on the target show, SKILL.md section 5)
- xLights must be on that show folder with the normal house preview selected (not "MH Preview"; the API cannot select
  it). Check which instance listens on 49913 / 49914 first. Renders run about real time; xLights exports one at a time.
- After regenerating an .xsq, close and reopen it in xLights before rendering (it keeps the old copy in memory).
- A stalled render can leave a truncated mp4 ("moov atom not found"): ffprobe it and re-run.
- To check moving-head motion: select MH Preview, render a clip to the scratchpad, crop the head row; switch back after.

## Selling packages (status 2026-10-25, not built)
The .xsqz goes to xlightsseq.com (the user posts it; YouTube descriptions link there - `song-history.md` section 7).
Ideas parked: Vimeo upload (token lacks upload scope), Google Drive via rclone (`rclone config create gdrive drive`),
a Playwright fill of the xlightsseq.com add-resource form stopping before Submit. Credentials would live in `.env`.

---
name: video-to-moving-heads
description: Reproduce the moving head (MH) beams of a fixed-camera light show video (YouTube URL or file) as an xLights .xsq on the MH-n models. Use when asked to analyze a show video's moving heads, convert beams to a sequence, match head pans/tilts to a source video, or "try another video".
---

# Video -> Moving Head sequence

**Folders:** SHOW, AI, QA, WORK and FPP below are this computer's folders. `python scripts/local_paths.py` prints them. To change one, write
`scripts/local_paths.json` (not in the repo), e.g. `{"show": "D:/Lights/MyShow"}`. Never put a drive letter in a script: `import local_paths`.

Pipeline (all in `scripts/`, run from the repo root):

```
fetch_video.py  ->  video_beam_analysis.py  ->  video_head_facing.py  ->  video_beams_to_xsq.py  ->  render + compare
 (video, mp3)       (beams.json: lean/colour    (facing.json: lens        (.xsq on MH-n and the     (render_clip, then
                     /intensity per head/frame)   visibility per head)      Moving Heads Group)       look at head bodies)
```

Keep source videos and analysis JSON in `test_videos/` (git-ignored; `MANIFEST.txt` lists the flags that worked per video).
Finished sequences go in `AI`; superseded versions get moved to `archive_beam_work\`, never deleted.

## Prerequisites
- xLights running with xFade automation: `xlights_status` must say reachable (`render_clip` needs it).
- `ffmpeg` on PATH. For YouTube: recent yt-dlp (`pip install -U yt-dlp`) **and Node.js** on PATH. Without them a download
  starts and then 403s partway; `fetch_video.py` already enables Node.
- The show layout needs `MH-1..MH-8` (DmxMovingHeadAdv) and a "Moving Heads Group", plus a layout group **"MH Preview"** framed on the
  head row. `render_clip` exports the **House Preview pane**: the *selected preview* in that pane sets the camera and framing, and the pane's
  pixel size sets the output size unless you pass `width`/`height` (xLights then renders that size regardless of the window). Always render
  with `width=1920, height=1058`. The user must have **"MH Preview" selected** in the House Preview pane; that cannot be set from the API
  (no automation command selects a preview or resizes the pane, and window enumeration is blocked).
  **Always verify the framing before comparing**: `python scripts/mh_frame_check.py write`, render `MH Frame Calibration` (0-6000 ms,
  width 1920, height 1058), then `python scripts/mh_frame_check.py check VIDEO`. It must print OK. "WRONG FRAME SIZE" = no width/height was
  passed and the pane is not maximised; a lens-position MISMATCH at 1920x1058 means the wrong preview is selected (the frame then shows the
  whole house layout instead of the head row). Head-row crop of a good frame (MH-2..MH-7): `crop=1100:110:340:870`.
  Beam length scales with model size (`DmxBeamLength` x scale).

## Naming
Name every sequence `<Title> MH vN` (new version number per revision). Older finals keep the names they were made with.

## Steps
1. **Get the video**: `python scripts/fetch_video.py URL --audio` (cached in `~/.cache/xlights-mcp/videos`), then copy the mp4/mp3
   into `test_videos/` with a descriptive name and add a MANIFEST entry. Only download videos the user may use.
2. **Find the heads** (1280x720 coordinates). Rig A, the 6-head roofline with teal-lens heads: `426,180;474,180;522,180;570,180;618,180;666,180`.
   For a new rig, find a frame where beams are vertical, measure the beam x positions (even spacing), and use those, not eyeballed
   head positions (hand estimates were off by 3-6 px and dropped beams). Head count != 8 maps to the middle models (6 heads = MH-2..MH-7).
3. **Window test** a 10-20 s stretch with `--overlay` and look at it before the full run:
   `python scripts/video_beam_analysis.py VIDEO out.json --heads "..." --background --max-angle 85 --min-score 8 --cover-level 5 --base-slack 9 --base-cover 0 --start S --duration D --overlay ov.mp4`
   Flags: `--background` for a lit sky; `--max-angle` for near-horizontal beams; `--base-cover 0` when beams fade in away from the
   lens and heads are well spaced (keep the default 0.75 and `--base-slack 7` in tight layouts like I Knew It, 27 px apart).
   Then run it for the full video (about 10 min per 4 minutes of video; run in the background and use Monitor).
4. **Facing pass** (rig A style heads with a teal lens): `python scripts/video_head_facing.py VIDEO facing.json`.
5. **Choose the pan mode**. A beam's lean cannot reveal the pan (many pan/tilt pairs lean the same), and the sources never hold a fixed
   pan. For rig A videos use `--pan-mode orient --facing facing.json`. The facing pass measures two cues per head and frame:
   the **lens** share (teal pixels: visible = toward the camera) and the **yoke spread** (mean |dx| of the dark body pixels: ~10 px =
   arms either side = pan ~0/180, ~3.6 px = the arch = pan ~90). Look at the yoke, not just the beam: this is how heads are posed.
   `--hidden edge|away` is only the legacy fallback for a facing file without yoke data (re-run `video_head_facing.py` instead).
   - The yoke constants (YOKE_ARCH/ARMS, rows, columns) are measured on the rig A head mesh at 1280x720; another rig needs its own.
   - Other rigs (e.g. the 4K I Knew It, different head mesh): `--pan-mode lean` (or `fixed`), group fans on (`--fan-banks 4,4`).
   - Black-silhouette heads with no lens or yoke to read (I Knew It, Dancing With My Elf: 8 heads, 45 px apart at 1920 wide): skip the facing pass and use
     `--pan-mode lean`. The grey backdrop panel in that video gave phantom beams until `--background --min-score 40 --cover-level 60` was used;
     heads that are off must show as off in the `--overlay` test before the full run. Approved as is. Fan pan + fan tilt was probed on this video
     (4-head banks, every 10th frame with all 4 lit): tilt fan fits 28%, a fixed-tilt pan fan adds only 6% (mostly degenerate), 66% fit neither, i.e.
     the heads move independently there, so per-head effects are right. A combined pan+tilt fan has 4 parameters for 4 heads and cannot be
     validated from lean alone. Not worth building without specific moments to target.
   - `steer` is the cruder version of orient (tilt ~45, pan steers). Fans are tilt fans at pan 90, so steer/orient skip them.
6. **Build**: `python scripts/video_beams_to_xsq.py beams.json "Name vN" --audio ABSOLUTE_OR_REPO_PATH.mp3 --pan-mode orient --facing facing.json [--hidden away]`.
   `--audio` is written as an absolute existing path (a missing media file makes xLights wait on a prompt and `render_clip` hangs).
   Use a **new sequence name for every revision**: xLights renders a same-named sequence from its stale open copy.
7. **Render**: `render_clip` with the full range and an `output_path` in the scratchpad.
8. **Verify** (do all of these, then show the user a side-by-side and open it):
   - Head bodies at several timestamps: crop the source heads (`scale=1280:720,crop=300:60:390:160`, then `scale=1650:330`) and the replica heads
     (`crop=1100:110:340:870`, then `scale=1650:165`) and stack them.
     Check lens visible / arch / housing-with-arms and the tilt direction. Pick moments with different facing states (see `facing.json`).
   - Flicker: count dark effects <= 200 ms in the .xsq (should be near 0), and compare beam turn-offs per head in the beams JSON
     (gaps <= 0.2 s bridged) with those in the sequence. A short dark gap in a steady beam is a detector dropout, never real, unless the
     source shimmers (1-frame alternating strobe is kept as a dense dimmer curve).
   - Pan jumps > 120 deg between consecutive effects should happen almost only while a head is dark.
   - Media exists and the sequence type is Media.
9. **Iterate on the user's timestamps.** Typical feedback is "at 1:27 the pans look off": compare that moment's head bodies and the
   effect list for that head (parse the .xsq EffectDB: effect settings contain `&comma;`, and a regex stopping at `;` truncates the dimmer).
10. **Wrap up**: save the finals, archive the rest, update `MANIFEST.txt` (and the project memory), commit scripts (not videos).

## How orient mode works (so you can debug it)
With r = lens fraction / 0.115 (share of the beam toward the camera), the yoke |cos pan| c, and the measured lean L, a candidate pan p fixes
the tilt (`tan t = tan L / sin p`) and predicts the toward-camera share `bc = sin t cos p`. `viterbi_pose` picks, per run of lit frames, the pan
path whose bc best matches r and whose |cos p| best matches c, over pans -175..175 (a head turning from facing the camera through sideways to
facing away keeps rotating, 85 -> 135; a -90..90 range could only flip to pan -80 / tilt -59 in ~125 ms, seen at Fireflies 49.7 s).
Costs: `PAN_LAMBDA` per 90 deg of pan change; `PAN_JUMP` for > 45 deg in one video frame; `PAN_START_BACK` for a run starting beyond +-90.
(p, t) and (p +- 180, -t) show the same lean and lens share, so without those two a short beam dropout starts a piece of a path on the
mirror pose at random (Fireflies 131.4 s). A **group pull** (`GROUP_WEIGHT`, `--no-group` to disable) nudges each head's pan toward the median
pan of its *peers*, the other heads whose lean, lens and yoke currently read alike (never the all-head median: the halves of a symmetric fan
differ). Dark gaps park the head like the source, then move to the next beam's pose for the last 1.5 s. A dark lens facing the camera is the same
gray as a head's back, so colour cannot separate them; the yoke can.

## Shimmer and strobe
The source flickers some beams: 1-frame alternation (Fireflies ~21 s, 20 Hz) and longer patterns (Bow Wow Wow 1:52: 3 frames on, 3 off,
neighbouring heads in opposite phase). A repeating short gap (>= 2 other gaps within 0.6 s, each <= 0.3 s) keeps the beam as one run with
zero intensity in the dark frames, and a dense dimmer curve (up to 400 points, sampled on the effect's own frame grid) reproduces it.
Lone gaps up to 0.2 s are detector dropouts and are bridged. Check shimmer by comparing each head's per-frame on/off pattern with the
source's (should match 100%). Layering an On effect with Shimmer over the MH effect was tried and does not work on these models: it
writes every channel, so Brightness kills the beam and Min/Max swing the pan/tilt.

## Rig B: 8 silhouette heads on a roofline
Todo list: `test_videos/PRO_VIDEOS_TODO.md`. Same 8-head rig in every one, but x spacing and the head row's y differ
per video (1000 vs 1080 high): find the vertical-beam frame, measure beam x, head y = beam bottom + 12 px (1280x720), confirm with a 16 s `--overlay` test.
- **Analysis**: `--background --max-angle 60 --min-score 8 --cover-level 5 --base-slack 7`. Real beams never exceed ~45 deg; at 85 the lit **roofline outline** is
  taken for near-horizontal beams (303 false detections in Halloween Is Here). Check the angle histogram: nothing between ~45 and 80 means the cap is safe.
- **Converter**: `--pan-mode upright --upright-full 20 --upright-cap 45`. Vertical beam = tilt 0, pan 0 (head looks straight up, yoke arms either side, no lens face).
  Pan takes the lean's sign, tilt stays positive (negative tilt shows the head's back). Dark heads stand at pan 0 / tilt 0 and only move for the last 0.5 s before a beam.
  `steer` holds tilt 45, which is a head tipped at the camera, not "straight up". Fans are skipped.
- **Colour**: the source beams are often white; beams cross coloured house outlines, which tinted them (green at 17 s). Use `--white` for white shows. Coloured shows
  (Addams Family: magenta/red/green): the analysis takes the median lit pixel along the ray (not > 0.5 * max, which keeps only the outline), and the converter
  snaps each colour to the layout's **colour wheel** (`--palette wheel`, read from MH-1's `DmxColorWheelColorN`). The MH models show only wheel colours, any
  other hue renders white. Check real colours first: raw pixels of a beam in the source, not the analysis JSON.
- **Linked effects set only pan and tilt** (`E_CHECKBOX_MHLinkToNext=1`, slot `Pan: ..;Tilt: ..;Heads: 1`): xLights blends the other settings toward the next effect, and a
  linked effect with an explicit dark `Dimmer` leaked a stray beam (Halloween 60.75 s). Earlier finals made with colour/dimmer in linked effects may have the same leak.
- **Viewing**: the source heads are ~21/255 on black: brighten the source half (`lutyuv=y='clip(val*10-80,0,255)'`, not for coloured shows) to see the yokes.
  MH Preview must frame all 8 heads: `mh_frame_check.py write --heads 8`, render, `check VIDEO --heads 8`; head-row crop `crop=1500:110:190:870`.
- **Package** each approved sequence: `python scripts/package_xsqz.py "<Title> MH vN"` -> `AI\packages` (the .xsqz includes the layout, so the colour wheel travels with it).

### Measuring the heads and sanity-checking the analysis (rig B)
- **Use `scripts/roofline8_pipeline.py`** (`prep ID SLUG`, `reanalyze SLUG`, `build SLUG "<Title> MH v1"`, `side SLUG RENDER.mp4 OUT`). The head finder needs a frame whose 8 beams are
  vertical: the same x at two heights (150 and 200) within 2 px. A looser test picked a wrong frame twice: Beetlejuice (heads 7 px too wide, outer beams missed) and
  White Christmas (x 415-620 instead of the real 366-571, whole analysis invalid). Never borrow another video's head x: the rig shifts a few px per video.
- **Sanity check after every analysis: detection share per head** (frames with a beam / frames). The 8 heads should be close to each other (Beetlejuice outer heads were
  0.03-0.06 against 0.38 for the inner four = wrong x). A frame from the video at a beam's flash is the proof: heads you see lit must be detected.
- `--max-angle 70` (pipeline default): real fans reach ~60 deg (White Christmas); the roofline false beams sit at ~84 deg.
- **Colour wheel**: now white, red, green, blue, magenta, orange, cyan, yellow (slots 0-7; the repeated slots 8-24 are leftovers). Add a colour on the wheel before
  expecting it to render; the converter reads the wheel from the layout.

### More head-finding cases, y tuning, ground-truth scoring (2026-10-04)
- **No frame with 8 vertical beams** (beams rarely all lit, or never vertical): `roofline8_pipeline.py` falls back to clustering the x of every tall beam over the whole
  video and fitting an even spacing (a head that never fires is filled in). If the beams are never vertical (Billie Eilish), fit an even 8-head grid to the head
  silhouettes in a median of several dark frames and pass the x list: `roofline8_pipeline.py reanalyze SLUG --xs x1,...,x8 --bottom N`.
- **Tune the head y per video** (`tune_y` runs 13 y values on a 3 s fan window and picks the best): with strongly leaning beams a ~10 px y error shifts the expected
  ray sideways past the detector tolerance and the outer heads of a fan vanish (Wrap Me Up 27 s).
- **Converter fixes**: whole beam runs down to 50 ms are kept (`MIN_RUN_MS`; strobe/chase flashes were dropped by the 100 ms rule); dim frames with a faint tint
  count as white (`DIM_V`/`DIM_SAT`; a fade-in frame made stray green flashes).
- **Render one clip at a time** (`render_clip` calls started together timed out after 30 min) and make sure only ONE xLights is running (a second instance steals the automation port).
- **Rig A videos** use the 6-head rig (426..666 step 48, y 180 at 1280x720; models MH-2..MH-7), `--pan-mode orient --facing`.
- **Ground truth**: when a reference MH sequence of DMX effects exists, `mh_dmx_decode.py` decodes it (ch 9 pan, 11 tilt, 1 dimmer, "MH Intensity" sub-layer = lit;
  layer 1 is the baseline, layer 0 on top) and `compare_to_reference.py` scores a conversion. Geometry: pan = DMX*540/255, tilt = DMX*220/255 - 110, beam = (sin t sin p, cos t,
  sin t cos p); the reference motors slew at 120 deg/s. Reference 6-head song: lit F1 0.948, screen lean median 1.95 deg, 3D direction median 7.3 deg (depth is the weak part).

## Rig C: 4 beam-only heads above the roof peak (no head bodies drawn)
- First seen in a 169 s video (details in the local MANIFEST): 4 white heads above the roof peak, beams start at y 230 (1280x720), x 558/655/739/838 (uneven spacing; measured from
  the all-vertical frame at 41.45 s). Analysis: `--max-angle 85 --min-score 8 --cover-level 5 --base-slack 9` (black sky; leans reach ~80 deg, real).
- Converter: `--models MH-3,MH-4,MH-5,MH-6 --pan-mode upright --upright-full 20 --upright-cap 45 --white --no-park`.
  **`--no-park`**: the user does not want dark heads to return home (pan 0 / tilt 0) between beams; they go straight to the next beam's pose and wait there.
  Prefer it for any source whose heads are not drawn (nothing shows where they rest).
- With no head bodies the MH Preview framing check is not needed; the whole-house view works for a beam comparison (crop `crop=760:434:140:0` of the 1920x1058 render).
- xLights may be on another show folder: when no sequence is open, `{"cmd":"changeShowFolder","folder":"AI","force":"false"}` to `/xlDoAutomation`,
  and `switch_show ShowFolderAI` in the MCP (render_clip resolves the sequence path from the MCP's active show).

## Rig D: 8 beam-only heads on the roof top edge (no head bodies drawn)
- First seen in a 256 s medley video (approved v1 2026-12-18; details in the local MANIFEST): 8 white heads, beams start at y 153 (1280x720), x 461/531/584/639/694/749/794/850 (uneven).
  Beams come in short bursts only, so the camera frame is mostly dark: find them with a per-frame count of bright pixels in the sky band
  (y 10-140, threshold 60), not with a contact sheet (16 evenly spaced frames showed none). `roofline8_pipeline.py` head finding does not fit
  (it reads rows 150/200, below these beam starts); measure x from beam bottoms in a fan frame and extrapolate near-vertical beams to y 153.
- Analysis and converter as rig C (`--max-angle 85 --min-score 8 --cover-level 5 --base-slack 9`; `--pan-mode upright --upright-full 20
  --upright-cap 45 --white --no-park`, default MH-1..MH-8). Whole-house render works; side-by-side: source `scale=1280:720,crop=660:175:330:0`
  over render `crop=1200:320:150:0` (1920x1058), both scaled to 1200 wide and stacked.
- In the render the left bank of four leans a little less than the source in wide fans; the user judged it a good match.
- yt-dlp 2026.11.23 got YouTube's "sign in, not a bot" error; `pip install -U yt-dlp` (2026.12.12) fixed it.

## Rig E: 8 white heads on a roof ridge next to a lit topper (letterboxed video)
- First seen in a 125 s video (details in the local MANIFEST): 8 heads drawn as dark bumps on the ridge (no lens or yoke to read), evenly spaced 29.5 px, beams
  converge at y 310 (1280x720). Measure the spacing from parallel beams (their horizontal gap = head spacing at every height), then find the y where a
  symmetric fan's neighbouring beams are that far apart.
- A **lit coloured prop at the heads** (a blue snowflake topper beside heads 6/7) passed the base test for a neighbour's wide beam: phantom beams, and those
  heads' detection share was twice the others'. `--white-only` (brightness = weakest RGB channel) drops coloured lights; `--min-cover 0.8` drops the rest
  (phantoms cover ~0.65 of the ray, real beams ~0.95). Check: even detection share per head, and every extra detection over a stricter run sits next to a real beam.
- Analysis: `--background --white-only --min-cover 0.8 --max-angle 85 --min-score 25 --cover-level 60 --base-slack 9`. Strict levels (40/100) lose dim beams
  (chase flashes, slow fade-outs); 15/30 recovers more of the fade tails. Converter as rig D (`--pan-mode upright --upright-full 20 --upright-cap 45 --white --no-park`).
- Render: the default preview frames the heads near the top; side-by-side source `scale=1280:720,crop=760:325:245:0` over render `crop=1000:300:60:0`, both 1200 wide.

## Traps seen so far
- Dropping short path segments left holes that the dark gap-fill turned into flicker; the converter now merges them.
- Preview `SlewLimit` is a speed cap on how the head is *drawn* (deg/s per motor; not the DMX values). It was 100 and the source sweeps
  reach ~185 deg/s, so fast moves lagged in renders; on 2026-10-03 the user's layout was changed to 250 for all 16 motors (backups in
  `archive_beam_work\layout_backups`). Do not change it again without asking. **2026-10-04: the user set it to 0 (no limit) on all 16 motors** (`PanMotor`/`TiltMotor` `SlewLimit` in the layout; backup in `layout_backups`, `before_slew0`), because 250 left the render ~0.2 s behind very fast sequences (Jingle Bell Rock 73 s); with 0 it tracks the source frame by frame. xLights' `setModelProperty` automation call only worked for
  MH-1 (other models silently unchanged), so layout edits were made in the file with xLights closed, after a backup, and verified by diff.
- Replica beams start at the lens, which shifts as heads tilt, so measuring replica angles by casting rays from fixed head positions is
  unreliable in dense fans; judge by eye (head bodies and beams).
- **Sharing / importing**: every effect must carry the complete xLights Moving Head key set (`mh_effect_settings`: the layer blend `T_CHOICE_LayerMethod`,
  `T_SLIDER_EffectLayerMix`, `T_CHECKBOX_LayerMorph`, the shutter/pattern keys and the MH1-8 slots). Generated files used to leave 22 of them out;
  a package of such a file (xLights re-saves it with the slot moved to the head's own number but does NOT add the missing keys) imported with MH-2 -> MH-1
  and MH-7 -> MH-8 needed a click on every effect. The same sequence regenerated with the full key set imports with no clicks, whether the package is
  built from the generated file (`.xsqz` = zip of `xlights_rgbeffects.xml`, `xlights_networks.xml`, the `.xsq` with a bare `mediaFile` name and the mp3;
  see `AI\packages`) or packaged by xLights after a render (verified by the user 2026-10-03). The slot form (slot 1 / `Heads: 1` as
  generated, or slot n as xLights re-saves it) does not matter. Never drop keys from `mh_effect_settings` to "match what xLights saves".
- `git status` shows unrelated files (CLAUDE.md, other scripts): stage only your own.

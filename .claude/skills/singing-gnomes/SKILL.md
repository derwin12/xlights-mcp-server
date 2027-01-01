---
name: singing-gnomes
description: Make the user's singing gnomes (Nelly Gnome = female singer, Nellis Gnome = male singer) sing a song in an xLights sequence on ShowFolder3D - Faces effect, eyes, song-coloured submodels, hat brim that lifts while singing, end fade. Use when a sequence needs the gnomes to sing, recolour the gnomes for a song, fix gnome eyes / brim / colours, or split a duet between the two gnomes.
---

# Singing gnomes (Nelly + Nellis)

**Folders:** SHOW, AI, QA, WORK and FPP below are this computer's folders. `python scripts/local_paths.py` prints them. To change one, write
`scripts/local_paths.json` (not in the repo), e.g. `{"show": "D:/Lights/MyShow"}`. Never put a drive letter in a script: `import local_paths`.

Two Custom node-range props in the production layout SHOW. Use the gnome that matches the singer and
leave the other dark; a duet (or lead + backing) uses both. Run from the repo root with `PYTHONPATH=src`, with the
sequence closed in xLights; `check_xsq_refs.py SEQ` after every step.

## Rules (user)
- **Never edit the shared layout face defs or states for one song** - the user's older sequences use them. Adding eyes
  to "Nellis Gnome w eyes" broke them (2026-12-11); the user made a separate def instead. Ask the user for layout
  changes (new submodels / defs); they make them in xLights.
- **Colours come from the song, on submodels** - no new states (user, Rivers of Babylon 2026-12-11).
- **Faces only while singing**: Suppress When Not Singing + Fade on the Faces effect.
- **Hat brim**: light one brim at a time - Hi Brim (lifted) while singing, Lo Brim when quiet; brims take the hat colour.
- Pale colours (gold, mint) read as white on the small bodies - use saturated ones.

## Nelly Gnome (female)
- Face: `set_faces.py SEQ --face "Nelly Gnome=Nelly Gnome:Auto:Lyrics:Static" --palette "Nelly Gnome="` (as in the
  user's Choosin Texas sequence).
- Eyes: her `Eyes` state, `python scripts/add_gnome_eyes.py SEQ --model "Nelly Gnome" --state Eyes --track <track>
  --gap 2.0` (a State layer over each sung stretch).
- Submodels: Hat, Hair, Bows, Feet, Nose, Hi Brim, Lo Brim.

## Nellis Gnome (male)
- Face def **"Nellis Gnome w eye usage"** (the user's, 2026-12-11) draws the eyes itself: Eyes-Open 83-89,93-98 =
  whites (palette 2), Eyes-Open2 90,92 = irises (palette 5), mouth palette 1, Mouth-rest 118-125,165.
  `set_faces.py SEQ --face "Nellis Gnome=Nellis Gnome w eye usage:Open:Lyrics:Static" --palette "Nellis
  Gnome=#C46740,#FFFFFF,#FFFFFF,#FFFFFF,#008080"`. Eyes **Open** (no blinks - user: a blink leaves a hole under the lifted brim).
  No add_gnome_eyes for him.
- The old def "Nellis Gnome w eyes" (no eye nodes) + his `eyes` state is for the user's older sequences: that state
  paints the raised brim red and the lower brim black (black is transparent in a layer, so the hat stays lit).
- Submodels: hat (33-78), Hi Brim (79-82,99-102), Lo Brim (103-105,166-168), body, beard, feet, nose, outline.

## Song colours (both)
`python scripts/gnome_colors.py SEQ --model "<gnome>" --sing-track <track> --sing-gap 2.0 --brims "Hi Brim,Lo Brim"
--parts "a-b=hat:#H,Hi Brim:#H,Lo Brim:#H,body:#B,...;c-d=..."` - Faces state outline off, an On effect per span per
submodel (a new colour pair per song part), Hi Brim on the sung stretches, Lo Brim between. Nelly lists Hat, Hair,
Bows, Feet, Nose, Hi Brim, Lo Brim. A gnome still on a State for its eyes: add `--eyes-state <state>` after
add_gnome_eyes, so the brims follow the State effects exactly (off the lyric track the Hi Brim ended 0.2 s early
and Nellis's red state row flashed). Example: Bieber Megamix build_prod.sh (`nellis()` helper: hat + brims from
the song pair, white beard, teal boots, skin nose).

## Afterwards
- `add_end_fade.py SEQ ... --also "Nelly Gnome" "Nellis Gnome"` - the gnomes are outside the whole-house group.
- Eyes shut through some words: `faces_eyes_closed.py SEQ --models "Nellis Gnome" ... --closed "<words>"`.
- Duet: split the lyric track by singer (`--cues`, or pitch per phrase: lead ~230-330 Hz, answers ~400+ Hz), Nelly
  on the female/lead track, Nellis on the male/backing track. Instrumental pops: `pingpong_faces.py`.
- A sung bit with no lyric marks makes nobody sing: add it with `add_lyric_phrase.py` (time the words off the vocal
  stem), then re-run gnome_colors and add_end_fade.

## How xLights draws them (why the tricks above)
- A model's own layers render first, then its submodel rows, then single-node rows (RenderEngine OutputFrameAll):
  a submodel colour draws over a State/Faces layer, and a mask on the model's layers cannot hide a submodel.
- A State effect always uses the state's custom colours when it has them; Faces "Use State" too.
- A node-range face def kept only in the .xsq draws nothing - node-range faces read their nodes from the layout
  (picture faces can live in the sequence).
- Model blending is on in our sequences: a submodel effect can blend with what is under it (e.g. "2 is Mask" shows
  the submodel only where the layers below are dark).

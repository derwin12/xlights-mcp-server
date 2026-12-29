#!/usr/bin/env bash
# Justin Bieber 'Baby': ShowFolderAI base build -> ShowFolder3D, the whole chain (re-runnable).
# The 2010 video on Matrix Garage Left; lots of drawn pictures everywhere else (baby_*.py); the singing face is a
# younger, 2010-look Justin (ghibli_face.py --look babybieber, face BabyBieber) on Matrix - 1L; Nellis Gnome sings.
# Moves any existing production copy aside first (map_sequence never overwrites).
set -euo pipefail
cd "$(dirname "$0")/../../.."
export PYTHONPATH=src
T=E:/2023/ShowFolder3D
NAME="Justin Bieber - Baby (2026)"
SEQ="$T/$NAME.xsq"
AI=F:/ShowFolderAI/Justin-Bieber-Baby.xsq
STORY=F:/ShowFolderAI/Justin-Bieber-Baby.story.json
SC=scripts/stories/scenes
MS="python scripts/matrix_scenes.py"
CH="43.49-73.0;102.56-133.93;163.4-193.0"      # the three 'baby' choruses (baby_common.SPANS)
STAMP=$(date +%Y%m%d%H%M%S)

[ -f "$SEQ" ] && mv "$SEQ" "$SEQ.old$STAMP"
[ -f "$T/Audio/$NAME.mp3" ] && mv "$T/Audio/$NAME.mp3" "$T/Audio/$NAME.mp3.old$STAMP"

python scripts/map_sequence.py "$AI" "$T" --name "$NAME" --map scripts/maps_ai_to_production.json \
    --face-def "ChromaBulb Face" --video-nocrop --os-font-text "TV-Right=150"
mkdir -p "$T/Videos"
[ -f "$T/Videos/Justin-Bieber-Baby.mp4" ] || cp F:/ShowFolderAI/Videos/Justin-Bieber-Baby.mp4 "$T/Videos/"
python scripts/fit_video_crop.py "$SEQ" --model "Matrix Garage Left"
python scripts/trim_sequence.py "$SEQ" --end 208.8 --fade 0.3 | tail -1     # the audio was cut at 208.8 (the upload runs on into another track)

python scripts/copy_rows.py "$SEQ" "Mega Super Star=>Mega Star" "Group - Flat Trees=>Group - Column Matrices" \
    "Group - Flat Trees=>Group - Pixel Tree" "Eaves - Icicles=>Group - Pixie Poles"

# singing faces: young Justin on 1L (+ a dark background), Nellis Gnome. Bulbs (user 2026-12-17): Justin solo on
# Bulb Blue, Ludacris's rap solo on Bulb Red (gold/green), all four back for the choruses + the outro
python scripts/set_faces.py "$SEQ" --face "Matrix - 1L=BabyBieber:Auto:Lyrics" \
    --face "Nellis Gnome=Nellis Gnome w eye usage:Open:Lyrics:Static" \
    --palette "Nellis Gnome=#C46740,#FFFFFF,#FFFFFF,#FFFFFF,#008080" \
    --face "Bulb Red=ChromaBulb Face:Auto:Lyrics" --face "Bulb Green=ChromaBulb Face:Auto:Lyrics" \
    --face "Bulb Blue=ChromaBulb Face:Auto:Lyrics" --face "Bulb Yellow=ChromaBulb Face:Auto:Lyrics" \
    --spans "Bulb Blue=0-133.93;163.4-208.8" --spans "Bulb Red=43.49-73.0;102.56-208.8" \
    --spans "Bulb Green=43.49-73.0;102.56-133.93;163.4-208.8" --spans "Bulb Yellow=43.49-73.0;102.56-133.93;163.4-208.8" \
    --palette "Bulb Red=#FFFFFF,#FFFFFF,#FFC83C,#18B848" --palette "Bulb Green=#FFFFFF,#FFFFFF,#18B848,#48DCFF" \
    --palette "Bulb Blue=#FFFFFF,#FFFFFF,#1E64FF,#FF3CA0" --palette "Bulb Yellow=#FFFFFF,#FFFFFF,#A88CF0,#E8F0FF"
# the bulbs' colour is the face OUTLINE (palette 3/4): set_faces turns Outline off when no state is named -
# put the user's bulb settings back (as in the Megamix): Outline on, Fade, Suppress When Not Singing
python - "$SEQ" <<'PY'
import re, sys, xml.etree.ElementTree as ET
p = sys.argv[1]; tree = ET.parse(p); r = tree.getroot(); db = r.find("EffectDB"); n = 0
for el in r.find("ElementEffects"):
    if el.get("name") in ("Bulb Red", "Bulb Green", "Bulb Blue", "Bulb Yellow"):
        for e in el.iter("Effect"):
            if e.get("name") != "Faces":
                continue
            s = db[int(e.get("ref"))].text
            for k, v in (("Outline", 1), ("Fade", 1), ("SuppressWhenNotSinging", 1)):
                s = re.sub(rf"E_CHECKBOX_Faces_{k}=\d", f"E_CHECKBOX_Faces_{k}={v}", s)
                if f"E_CHECKBOX_Faces_{k}=" not in s:
                    s += f",E_CHECKBOX_Faces_{k}={v}"
            # suppressed singing props fade in/out over 120 lead frames (user)
            s = re.sub(r",?E_SPINCTRL_Faces_LeadFrames=\d+", "", s) + ",E_SPINCTRL_Faces_LeadFrames=120"
            ET.SubElement(db, "Effect").text = s
            e.set("ref", str(len(db) - 1)); n += 1
tree.write(p, encoding="UTF-8", xml_declaration=True)
print(f"bulb faces: outline on for {n} effects")
PY
python scripts/embed_faces.py "$SEQ" --face BabyBieber
python scripts/face_backgrounds.py "$SEQ" --palette "$STORY" --bg "Matrix - 1L"
python scripts/gnome_colors.py "$SEQ" --model "Nellis Gnome" --sing-track Lyrics --sing-gap 2.0 \
    --brims "Hi Brim,Lo Brim" \
    --parts "0-43.49=hat:#A88CF0,Hi Brim:#A88CF0,Lo Brim:#A88CF0,body:#1E64FF,beard:#FFFFFF,feet:#008080,nose:#F0A080;43.49-73=hat:#E0102A,Hi Brim:#E0102A,Lo Brim:#E0102A,body:#18B848,beard:#FFFFFF,feet:#008080,nose:#F0A080;73-102.56=hat:#48DCFF,Hi Brim:#48DCFF,Lo Brim:#48DCFF,body:#A88CF0,beard:#FFFFFF,feet:#008080,nose:#F0A080;102.56-133.93=hat:#18B848,Hi Brim:#18B848,Lo Brim:#18B848,body:#E0102A,beard:#FFFFFF,feet:#008080,nose:#F0A080;133.93-163.4=hat:#FF3CA0,Hi Brim:#FF3CA0,Lo Brim:#FF3CA0,body:#1E64FF,beard:#FFFFFF,feet:#008080,nose:#F0A080;163.4-209=hat:#E0102A,Hi Brim:#E0102A,Lo Brim:#E0102A,body:#FF3CA0,beard:#FFFFFF,feet:#008080,nose:#F0A080"

# spinners, flakes, ornaments, NSR trees
python scripts/add_spinners_flakes.py "$SEQ" --chorus "$CH" --seed baby
python scripts/add_ornaments.py "$SEQ" --chorus "$CH"
python scripts/add_spinner_submodels.py "$SEQ" --chorus "$CH" --seed baby
python scripts/add_flake_submodels.py "$SEQ" --chorus "$CH" --seed baby
python scripts/add_nsr_trees.py "$SEQ" --chorus "$CH" --hook mine --seed baby \
    --ornaments "#E0102A,#FFFFFF,#1E64FF,#18B848,#FF3CA0,#A88CF0,#48DCFF"

# storybook scenes (lots of pictures: every prop its own story)
$MS $SC/baby_tree.py "$SEQ" --model "AA Mega Super Tree" --size 32x75 --overlay --out "$SEQ"
$MS $SC/baby_tree.py "$SEQ" --model "AA Mega Tree" --size 28x50 --overlay --out "$SEQ"
$MS $SC/baby_tree_layers.py "$SEQ" --model "AA Mega Super Tree" --size 32x75 --overlay --out "$SEQ"
$MS $SC/baby_tree_layers.py "$SEQ" --model "AA Mega Tree" --size 28x50 --overlay --out "$SEQ"

# no shaders on the tree (user 2026-12-17: "the shader at 1:03 is overused ... new effects rather than shaders all the
# time"): drop the shaders' On colour tint (Average blend) and refill every shader slot with native layered effects
python - "$SEQ" <<'PY'
import sys, xml.etree.ElementTree as ET
p = sys.argv[1]; tree = ET.parse(p); r = tree.getroot(); n = 0
for el in r.find("ElementEffects"):
    if el.get("name") == "AA Mega Super Tree":
        layers = el.findall("EffectLayer")
        spans = {(e.get("startTime"), e.get("endTime")) for L in layers for e in L if e.get("name") == "Shader"}
        for L in layers:
            for e in list(L):
                if e.get("name") == "On" and (e.get("startTime"), e.get("endTime")) in spans:
                    L.remove(e); n += 1
tree.write(p, encoding="UTF-8", xml_declaration=True)
print(f"shader tint: {n} On effects removed")
PY
python scripts/replace_shaders.py "$SEQ" --rows "AA Mega Super Tree" --story F:/ShowFolderAI/Justin-Bieber-Baby.story.json \
    --sections F:/ShowFolderAI/Justin-Bieber-Baby.sections.json --seed baby --avoid spirals,spirals_fast,pinwheel \
    --extra "chorus=fireworks,liquid,circles,butterfly;verse=lines,garlands,plasma;pre=butterfly,lines;outro=garlands"
$MS $SC/baby_garage.py "$SEQ" --model "Matrix Garage Right" --size 66x44 --out "$SEQ"
$MS $SC/baby_matrices.py "$SEQ" --model "Matrix - 2R" --size 48x32 --out "$SEQ"
$MS $SC/baby_matrices.py "$SEQ" --model "Matrix - 1L" --size 48x32 --overlay --out "$SEQ"
$MS $SC/baby_windows.py "$SEQ" --model "Window Frame-Upper-1 Matrix" --size 13x27 --out "$SEQ"
$MS $SC/baby_windows.py "$SEQ" --model "Window Frame-Upper-3 Matrix" --size 17x27 --out "$SEQ"
$MS $SC/baby_windows.py "$SEQ" --model "Matrix Seeds" --size 28x41 --out "$SEQ"
$MS $SC/baby_minis.py "$SEQ" --model "Matrix-mini-left,Matrix-mini-right" --out "$SEQ"
$MS $SC/baby_columns.py "$SEQ" --model "Matrix - ColL,Matrix - ColR" --layout "$T/xlights_rgbeffects.xml" --out "$SEQ"

# props (colours from the story.json)
$MS $SC/baby_star.py "$SEQ" --model "Mega Super Star" --size 30x30 --out "$SEQ"
$MS $SC/baby_star.py "$SEQ" --model "Mega Star" --size 30x30 --out "$SEQ"
$MS $SC/baby_poles.py "$SEQ" --model "Group - Pixie Poles" --size 6x50 --out "$SEQ"
$MS $SC/baby_spheres.py "$SEQ" --model "Group - Pixie Spheres" --size 10x5 --out "$SEQ"
$MS $SC/baby_canes.py "$SEQ" --model "Group - Candy Canes" --size 51x100 --out "$SEQ"
$MS $SC/baby_presents.py "$SEQ" --model "Group - Presents" --size 11x11 --out "$SEQ"
$MS $SC/baby_stakes.py "$SEQ" --model "Group - PixStakes" --size 10x10 --out "$SEQ"
$MS $SC/baby_minitrees.py "$SEQ" --model "Md 360 Mini Tree Coro - 01L" --size 10x10 --out "$SEQ"
$MS $SC/baby_minitrees.py "$SEQ" --model "Md 360 Mini Tree Coro - 02R" --size 10x10 --out "$SEQ"
$MS $SC/baby_minitrees.py "$SEQ" --model "Lg 360 Mini Tree Coro - 01L" --size 10x17 --out "$SEQ"
$MS $SC/baby_minitrees.py "$SEQ" --model "Lg 360 Mini Tree Coro - 02R" --size 10x17 --out "$SEQ"

# house: flat trees, poles, arches, outline variety
python scripts/replace_vu.py "$SEQ"
python scripts/pair_flat_trees.py "$SEQ"
python scripts/add_pole_flakes.py "$SEQ" --chorus "$CH" --seed baby
python scripts/add_triple_arches.py "$SEQ" --chorus "$CH"
python scripts/vary_chases.py "$SEQ"
python scripts/add_house_hv.py "$SEQ" --chorus "$CH" --story "$STORY" --seed baby

# B-A-B-Y across the four 3D cubes (one letter per cube, both street-facing faces) on each 'baby' run (user)
python scripts/cube_letters.py "$SEQ" --word BABY --prefix baby --spans "$CH"

# shape outlines on the three spinners through an image mask (user 2026-12-17): a beating heart on every 'mine',
# the moon on 'dream', a star hopping L-M-R on 'starstruck', the Christmas tree to the end
SS="SS Spinner L,SS Spinner M,SS Spinner R"
python scripts/spinner_masks.py "$SEQ" --layout "$T/xlights_rgbeffects.xml" \
    --moment "57.81-60.1:heart:$SS:beat" --moment "72.45-74.75:heart:$SS:beat" \
    --moment "117.81-120.1:heart:$SS:beat" --moment "132.59-134.9:heart:$SS:beat" \
    --moment "176.99-179.3:heart:$SS:beat" --moment "191.39-193.7:heart:$SS:beat" \
    --moment "95.5-98.2:moon:$SS:all" --moment "144.0-147.6:star:$SS:hop" --moment "203.5-208.15:tree:$SS:all"

# moving heads: a few white pops - first chorus, chorus 2, the rap, the last chorus, a slow fan on the last 'mine'
python scripts/mh_pops.py "$SEQ" --pops "43.49:burst:2,102.56:cross:2.5,133.93:rise:2,163.4:burst:2,191.49:fan:4.5"
python scripts/blank_repeated_words.py "$SEQ" --model TV-Right
python scripts/fit_story_pictures.py "$SEQ"
python scripts/add_end_fade.py "$SEQ" --also "Bulb Red" "Bulb Green" "Bulb Blue" "Bulb Yellow" "Nellis Gnome"
python scripts/check_xsq_refs.py "$SEQ"

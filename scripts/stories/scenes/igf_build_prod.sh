#!/usr/bin/env bash
# The Black Eyed Peas 'I Gotta Feeling (Edit)' (user 2026-12-18: replaced the 186 s short version): ShowFolderAI base build -> ShowFolder3D, the whole chain
# (re-runnable). No video (the upload's picture is a still): ONE NIGHT OUT across both
# garage doors (igf_garage.py), every other prop its own piece of the night (igf_*.py). The singing face on
# Matrix - 1L is the drawn lead singer (ghibli_face.py --look will, face FeelingSinger); Nellis Gnome sings.
# Moves any existing production copy aside first (map_sequence never overwrites).
set -euo pipefail
cd "$(dirname "$0")/../../.."
export PYTHONPATH=src
T=E:/2023/ShowFolder3D
NAME="Black Eyed Peas - I Gotta Feeling (2026)"
SEQ="$T/$NAME.xsq"
AI=F:/ShowFolderAI/Black-Eyed-Peas-I-Gotta-Feeling.xsq
STORY=F:/ShowFolderAI/Black-Eyed-Peas-I-Gotta-Feeling.story.json
SECTIONS=F:/ShowFolderAI/SongWork/Black-Eyed-Peas-I-Gotta-Feeling/sections.json
SC=scripts/stories/scenes
MS="python scripts/matrix_scenes.py"
CH="32.2-46.8;106.5-135.1;211.0-239.7"           # the 'good night' hooks (igf_common.HOOKS)
# hooks + the chants, rap and weekday run: the prop passes play at chorus pace there too (user 2026-12-18: "the
# effects dont seem fast paced like the song calls for"; the vendor version hits every beat)
DRIVE="32.2-46.8;90.5-106.5;106.5-135.1;165.5-211.0;211.0-239.7"
STAMP=$(date +%Y%m%d%H%M%S)
TMP=$(mktemp -d)

[ -f "$SEQ" ] && mv "$SEQ" "$SEQ.old$STAMP"
[ -f "$T/Audio/$NAME.mp3" ] && mv "$T/Audio/$NAME.mp3" "$T/Audio/$NAME.mp3.old$STAMP"

python scripts/map_sequence.py "$AI" "$T" --name "$NAME" --map scripts/maps_ai_to_production.json \
    --face-def "ChromaBulb Face" --os-font-text "TV-Right=150"

python scripts/copy_rows.py "$SEQ" "Mega Super Star=>Mega Star" "Group - Flat Trees=>Group - Column Matrices" \
    "Group - Flat Trees=>Group - Pixel Tree" "Eaves - Icicles=>Group - Pixie Poles"

# singing faces: the drawn singer on 1L (+ a dark background), Nellis Gnome, the four bulbs
F="$T/Faces/FeelingSinger"
if [ ! -f "$F/FeelingSinger_AI_EO.png" ]; then
  python scripts/ghibli_face.py "$F" --name FeelingSinger --size 48x32 --look will
fi
cp "$T/xlights_rgbeffects.xml" "$TMP/"      # xLights may have the show open: the face def goes in the sequence
grep -q 'Name="FeelingSinger"' "$T/xlights_rgbeffects.xml" || \
    python scripts/add_face_def.py "$TMP" --images "$F" --name FeelingSinger --models "Matrix - 1L"
# voices (user 2026-12-18: Fergie is the female singer + backing vocals, her solo at 1:00): cues.json from the
# Will I Am / Fergie tracks of the user's own vendor version -> "Lyrics - Singing Tree Female" (Fergie + shared lines) and
# "Lyrics - Singing Tree Male" (will.i.am + shared). Nelly Gnome + Bulb Yellow = Fergie; Nellis + Bulb Blue + 1L = will.i.am
python scripts/set_faces.py "$SEQ" --face "Matrix - 1L=FeelingSinger:Auto:Lyrics - Singing Tree Male" \
    --face "Nellis Gnome=Nellis Gnome w eye usage:Open:Lyrics - Singing Tree Male:Static" \
    --face "Nelly Gnome=Nelly Gnome:Auto:Lyrics - Singing Tree Female:Static" --palette "Nelly Gnome=" \
    --palette "Nellis Gnome=#C46740,#FFFFFF,#FFFFFF,#FFFFFF,#008080" \
    --face "Bulb Red=ChromaBulb Face:Auto:Lyrics" --face "Bulb Green=ChromaBulb Face:Auto:Lyrics" \
    --face "Bulb Blue=ChromaBulb Face:Auto:Lyrics - Singing Tree Male" --face "Bulb Yellow=ChromaBulb Face:Auto:Lyrics - Singing Tree Female" \
    --palette "Bulb Red=#FFFFFF,#FFFFFF,#E0102A,#FFC83C" --palette "Bulb Green=#FFFFFF,#FFFFFF,#18B848,#D8FF20" \
    --palette "Bulb Blue=#FFFFFF,#FFFFFF,#1E64FF,#FF3CA0" --palette "Bulb Yellow=#FFFFFF,#FFFFFF,#D8FF20,#FF6A00"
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
            s = re.sub(r",?E_SPINCTRL_Faces_LeadFrames=\d+", "", s) + ",E_SPINCTRL_Faces_LeadFrames=120"
            ET.SubElement(db, "Effect").text = s
            e.set("ref", str(len(db) - 1)); n += 1
tree.write(p, encoding="UTF-8", xml_declaration=True)
print(f"bulb faces: outline on for {n} effects")
PY
python scripts/embed_faces.py "$SEQ" --face FeelingSinger --layout "$TMP/xlights_rgbeffects.xml" --model "Matrix - 1L"
python scripts/face_backgrounds.py "$SEQ" --palette "$STORY" --bg "Matrix - 1L"
python $SC/igf_solo_gap.py "$SEQ"      # no will.i.am face on 1L through Fergie's solo (user)
# Nellis Gnome in party colours: UV hat, neon-green body in the first half, magenta in chants/rap, gold at the end
NP="beard:#FFFFFF,feet:#5A3418,nose:#F0A080"
python scripts/add_gnome_eyes.py "$SEQ" --model "Nelly Gnome" --state Eyes --track "Lyrics - Singing Tree Female" --gap 2.0
python scripts/gnome_colors.py "$SEQ" --model "Nelly Gnome" --sing-track "Lyrics - Singing Tree Female" --sing-gap 2.0 \
    --brims "Hi Brim,Lo Brim" --eyes-state Eyes \
    --parts "0-135.1=Hat:#FF1FB4,Hi Brim:#00E5FF,Lo Brim:#00E5FF,Hair:#FFC860,Bows:#39FF14,Feet:#6A20FF,Nose:#F0A080;135.1-211=Hat:#6A20FF,Hi Brim:#FF1FB4,Lo Brim:#FF1FB4,Hair:#FFC860,Bows:#00E5FF,Feet:#FF1FB4,Nose:#F0A080;211-244=Hat:#18B848,Hi Brim:#FFFFFF,Lo Brim:#FFFFFF,Hair:#FFC860,Bows:#E0102A,Feet:#FFC83C,Nose:#F0A080"
python scripts/gnome_colors.py "$SEQ" --model "Nellis Gnome" --sing-track "Lyrics - Singing Tree Male" --sing-gap 2.0 \
    --brims "Hi Brim,Lo Brim" \
    --parts "0-135.1=hat:#6A20FF,Hi Brim:#00E5FF,Lo Brim:#00E5FF,body:#39FF14,$NP;135.1-211=hat:#6A20FF,Hi Brim:#39FF14,Lo Brim:#39FF14,body:#FF1FB4,$NP;211-244=hat:#E0102A,Hi Brim:#FFFFFF,Lo Brim:#FFFFFF,body:#FFC83C,$NP"

# spinners, flakes, ornaments, NSR trees
python scripts/add_spinners_flakes.py "$SEQ" --chorus "$DRIVE" --seed igf
python scripts/add_ornaments.py "$SEQ" --chorus "$DRIVE"
python scripts/add_spinner_submodels.py "$SEQ" --chorus "$DRIVE" --seed igf
python scripts/add_flake_submodels.py "$SEQ" --chorus "$DRIVE" --seed igf
python scripts/add_nsr_trees.py "$SEQ" --chorus "$CH" --hook night --seed igf \
    --ornaments "#39FF14,#00E5FF,#FF1FB4,#6A20FF,#E0102A,#18B848,#FFC83C"

# storybook scenes: the night out on both garage doors, every prop its own story
$MS $SC/igf_tree.py "$SEQ" --model "AA Mega Super Tree" --size 32x75 --overlay --out "$SEQ"
$MS $SC/igf_tree.py "$SEQ" --model "AA Mega Tree" --size 28x50 --overlay --out "$SEQ"
# no shaders on the tree (user 2026-12-17: new effects rather than shaders all the time): drop the shaders' On tint
# and refill every shader slot with native layered effects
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
python scripts/replace_shaders.py "$SEQ" --rows "AA Mega Super Tree" --story "$STORY" --sections "$SECTIONS" --seed igf \
    --avoid spirals,spirals_fast,pinwheel \
    --extra "chorus=fireworks,circles,butterfly;verse=lines,garlands,plasma;pre=liquid,lines;outro=garlands"
$MS $SC/igf_tree_layers.py "$SEQ" --model "AA Mega Super Tree" --size 32x75 --overlay --out "$SEQ"
$MS $SC/igf_tree_layers.py "$SEQ" --model "AA Mega Tree" --size 28x50 --overlay --out "$SEQ"
$MS $SC/igf_tree_good.py "$SEQ" --model "AA Mega Super Tree" --size 32x75 --overlay --out "$SEQ"
$MS $SC/igf_tree_good.py "$SEQ" --model "AA Mega Tree" --size 28x50 --overlay --out "$SEQ"
$MS $SC/igf_garage_left.py "$SEQ" --model "Matrix Garage Left" --size 48x27 --out "$SEQ"
$MS $SC/igf_garage_right.py "$SEQ" --model "Matrix Garage Right" --size 66x44 --out "$SEQ"
$MS $SC/igf_matrices.py "$SEQ" --model "Matrix - 2R" --size 48x32 --out "$SEQ"
$MS $SC/igf_windows.py "$SEQ" --model "Window Frame-Upper-1 Matrix" --size 13x27 --out "$SEQ"
$MS $SC/igf_windows.py "$SEQ" --model "Window Frame-Upper-3 Matrix" --size 17x27 --out "$SEQ"
$MS $SC/igf_windows.py "$SEQ" --model "Matrix Seeds" --size 28x41 --out "$SEQ"
$MS $SC/igf_minis.py "$SEQ" --model "Matrix-mini-left,Matrix-mini-right" --out "$SEQ"
$MS $SC/igf_columns.py "$SEQ" --model "Matrix - ColL,Matrix - ColR" --layout "$T/xlights_rgbeffects.xml" --out "$SEQ"

# props (colours from the story.json)
$MS $SC/igf_star.py "$SEQ" --model "Mega Super Star" --size 30x30 --out "$SEQ"
$MS $SC/igf_star.py "$SEQ" --model "Mega Star" --size 30x30 --out "$SEQ"
# the big finish: the whole cone is the Christmas tree, gold stars, poppers + snowmen on the minis (user 2026-12-20)
$MS $SC/igf_finale.py "$SEQ" --model "AA Mega Super Tree" --size 32x75 --overlay --out "$SEQ"
$MS $SC/igf_finale.py "$SEQ" --model "AA Mega Tree" --size 28x50 --overlay --out "$SEQ"
$MS $SC/igf_finale.py "$SEQ" --model "Mega Super Star" --size 30x30 --overlay --out "$SEQ"
$MS $SC/igf_finale.py "$SEQ" --model "Mega Star" --size 30x30 --overlay --out "$SEQ"
$MS $SC/igf_finale.py "$SEQ" --model "Matrix-mini-left,Matrix-mini-right" --overlay --out "$SEQ"
$MS $SC/igf_poles.py "$SEQ" --model "Group - Pixie Poles" --size 6x50 --out "$SEQ"
$MS $SC/igf_spheres.py "$SEQ" --model "Group - Pixie Spheres" --size 10x5 --out "$SEQ"
$MS $SC/igf_canes.py "$SEQ" --model "Group - Candy Canes" --size 51x100 --out "$SEQ"
$MS $SC/igf_presents.py "$SEQ" --model "Group - Presents" --size 11x11 --out "$SEQ"
$MS $SC/igf_stakes.py "$SEQ" --model "Group - PixStakes" --size 10x10 --out "$SEQ"
$MS $SC/igf_minitrees.py "$SEQ" --model "Md 360 Mini Tree Coro - 01L" --size 10x10 --out "$SEQ"
$MS $SC/igf_minitrees.py "$SEQ" --model "Md 360 Mini Tree Coro - 02R" --size 10x10 --out "$SEQ"
$MS $SC/igf_minitrees.py "$SEQ" --model "Lg 360 Mini Tree Coro - 01L" --size 10x17 --out "$SEQ"
$MS $SC/igf_minitrees.py "$SEQ" --model "Lg 360 Mini Tree Coro - 02R" --size 10x17 --out "$SEQ"

# house: flat trees, poles, arches, outline variety
# user 2026-12-18: no VU meters on the pixel tree / column matrices either - a different style per group
python scripts/replace_vu.py "$SEQ" --rows "Group - Flat Trees" "Group - Pixel Tree" "Group - Column Matrices" \
    --style flat stakes columns
python scripts/pair_flat_trees.py "$SEQ"
python scripts/add_pole_flakes.py "$SEQ" --chorus "$DRIVE" --seed igf
python scripts/add_triple_arches.py "$SEQ" --chorus "$DRIVE"
python scripts/vary_chases.py "$SEQ"
python $SC/igf_fast_arches.py "$SEQ" --until 243.3   # user: quicker arches (intro + verse 1, then all song)
python scripts/add_house_hv.py "$SEQ" --chorus "$DRIVE" --story "$STORY" --seed igf
python $SC/igf_intro.py "$SEQ"      # back-and-forth intro, one pass per beat (user 2026-12-19)

# N-I-T-E across the four 3D cubes on each 'night' run
python scripts/cube_letters.py "$SEQ" --word NITE --prefix night --spans "$CH"
# U-P on cubes 1+2 and again on 3+4 at every sung 'up' (user 2026-12-19)
python scripts/cube_letters.py "$SEQ" --word UP --prefix up --spans "0-243" --add --edge --colours "#FFFFFF,#FFC83C"

python scripts/add_end_fade.py "$SEQ"
# a whole-house ring on each toast word (the glasses clink on the garage) and the big last 'night'
python scripts/add_house_shockwaves.py "$SEQ" --hits "56.75,59.52,75.94,78.17,82.0,149.45,150.93,153.11,156.99,234.62"   # cups + the sung 'off's (user)

# moving heads: eight short moments, each a different move (user 2026-12-20: "more variety"): one head per weekday in
# the bridge, a tree of beams over the roof when the Christmas tree lights up
python scripts/mh_pops.py "$SEQ" --pops "32.39:wave:2:iceblue,45.95:close:1.8:white,107.39:scissor:2.8:orange+white,180.4:trade:3.72:yellow+iceblue,195.15/196.0/196.97/198.0/198.72/199.65/200.6/201.45:count:8.6:white,212.39:search:2.8:iceblue,223.75:open:2.2:orange,234.62:peak:4.8:yellow"
python scripts/blank_repeated_words.py "$SEQ" --model TV-Right
python scripts/fit_story_pictures.py "$SEQ"
python scripts/add_end_fade.py "$SEQ" --also "Bulb Red" "Bulb Green" "Bulb Blue" "Bulb Yellow" "Nelly Gnome" "Nellis Gnome"
# 'shut it down': the dark comes down the house, roof to yard, and holds until the next line (user 2026-12-19)
python scripts/add_house_shutdown.py "$SEQ" --drops "84.7-85.675-86.45,159.7-160.6-160.65,160.65-161.2-161.425"
python scripts/check_xsq_refs.py "$SEQ"
rm -rf "$TMP"

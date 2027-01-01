#!/usr/bin/env bash
# Stella Lefty 'Boston' (2026): ShowFolderAI base build -> ShowFolder3D, the whole chain (re-runnable).
# A CHRISTMAS TRAIN TO BOSTON, no video (user): the story on the right garage door, a town street on the left (boston_garage.py),
# boards and windows boston_boards.py, mega trees boston_tree.py, prop moves boston_props.py. Colours: Christmas blend (user).
# Female solo: drawn StellaDoll (ghibli_face.py --look stella) on Matrix - 1L, Nelly Gnome, Bulb Yellow; Red / Green join on the hooks.
set -euo pipefail
cd "$(dirname "$0")/../../.."
export PYTHONPATH=src PYTHONIOENCODING=utf-8
eval "$(python - <<'PY'
import sys
sys.path.insert(0, "scripts")
from local_paths import AI, SHOW, WORK
print(f'T="{SHOW}"; AID="{AI}"; WK="{WORK}"'.replace("\\", "/"))
PY
)"
NAME="Stella Lefty - Boston (2026)"
SEQ="$T/$NAME.xsq"
A="$AID/Stella-Lefty-Boston"; W="$WK/Stella-Lefty-Boston"
STORY="$A.story.json"; SECTIONS="$A.sections.json"
SC=scripts/stories/scenes
FACE=StellaDoll
CH=$(cd $SC && python -c "import boston_common as C; print(C.CH)")
STAMP=$(date +%Y%m%d%H%M%S)
TMP=$(mktemp -d)
ms() { f=$1; m=$2; z=$3; shift 3; python scripts/matrix_scenes.py "$SC/$f" "$SEQ" --model "$m" ${z:+--size $z} "$@" --out "$SEQ" > "$TMP/ms.log" 2>&1 || { cat "$TMP/ms.log"; exit 1; }; grep -v "^ *stage" "$TMP/ms.log" | cut -c1-200 | sed -n 1,4p; }
step() { echo "== $(date +%T) $*"; }

# boston_build_prod.sh prod = keep the base build, redo the production part only
if [ "${1:-}" != prod ]; then
step base
python $SC/boston_base.py
rm -f "$A.xsq.bak"
python scripts/song_to_singing_props.py --audio "$A.mp3" --wav16k "$W/song16k.wav" --words "$W/fixed.json" --show "$AID" \
    --out "$A.xsq" --title "Boston" --artist "Stella Lefty" --cues "$W/cues.json" | tail -n 2
python scripts/enhance_layout.py "$A.xsq" --mp3 "$A.mp3" --artist "Stella Lefty" --palettes "$STORY" --sections "$SECTIONS" \
    --beats "$W/beats.json" --no-heads | tail -n 5
fi

[ -f "$SEQ" ] && mv "$SEQ" "$SEQ.old$STAMP"
[ -f "$T/Audio/$NAME.mp3" ] && mv "$T/Audio/$NAME.mp3" "$T/Audio/$NAME.mp3.old$STAMP"

step map
python scripts/map_sequence.py "$A.xsq" "$T" --name "$NAME" --map scripts/maps_ai_to_production.json --face-def "ChromaBulb Face" \
    --os-font-text "TV-Right=150" | tail -n 3
python scripts/trim_sequence.py "$SEQ" --end 159.15 --fade 0.4 | tail -n 1      # the base build adds 2 s after the last word
python scripts/copy_rows.py "$SEQ" "Mega Super Star=>Mega Star" "Group - Flat Trees=>Group - Column Matrices" \
    "Group - Flat Trees=>Group - Pixel Tree" "Eaves - Icicles=>Group - Pixie Poles"

step faces
F="$T/Faces/$FACE"
[ -f "$F/${FACE}_AI_EO.png" ] || python scripts/ghibli_face.py "$F" --name $FACE --size 48x32 --look stella
cp "$T/xlights_rgbeffects.xml" "$TMP/"                    # xLights may have the show open: the def goes in the sequence only
python scripts/add_face_def.py "$TMP" --images "$F" --name $FACE --models "Matrix - 1L"
python scripts/set_faces.py "$SEQ" --face "Matrix - 1L=$FACE:Auto:Lyrics" \
    --face "Nelly Gnome=Nelly Gnome:Auto:Lyrics:Static" --palette "Nelly Gnome=" \
    --face "Bulb Yellow=ChromaBulb Face:Auto:Lyrics" --face "Bulb Red=ChromaBulb Face:Auto:Lyrics" --face "Bulb Green=ChromaBulb Face:Auto:Lyrics" \
    --spans "Bulb Red=$CH" --spans "Bulb Green=$CH" \
    --palette "Bulb Red=#FFFFFF,#FFFFFF,#E81824,#FFBE28" --palette "Bulb Green=#FFFFFF,#FFFFFF,#10A83C,#E81824" \
    --palette "Bulb Yellow=#FFFFFF,#FFFFFF,#FFBE28,#5ABEFF"
python - "$SEQ" <<'PY'
import re, sys, xml.etree.ElementTree as ET
p = sys.argv[1]; tree = ET.parse(p); r = tree.getroot(); db = r.find("EffectDB"); n = d = 0
for el in r.find("ElementEffects"):
    if el.get("name") == "Bulb Blue":                     # one female singer: the male bulb stays dark
        for L in el.findall("EffectLayer"):
            for e in list(L):
                L.remove(e); d += 1
    if el.get("name") in ("Bulb Red", "Bulb Green", "Bulb Yellow", "Matrix - 1L"):
        for e in el.iter("Effect"):
            if e.get("name") != "Faces":
                continue
            s = db[int(e.get("ref"))].text
            for k in ("Fade", "SuppressWhenNotSinging") + (("Outline",) if "Bulb" in el.get("name") else ()):
                s = re.sub(rf",?E_CHECKBOX_Faces_{k}=\d", "", s) + f",E_CHECKBOX_Faces_{k}=1"
            s = re.sub(r",?E_SPINCTRL_Faces_LeadFrames=\d+", "", s) + ",E_SPINCTRL_Faces_LeadFrames=120"
            ET.SubElement(db, "Effect").text = s
            e.set("ref", str(len(db) - 1)); n += 1
tree.write(p, encoding="UTF-8", xml_declaration=True)
print(f"faces only while singing: {n} effects, {d} removed from Bulb Blue")
PY
python scripts/embed_faces.py "$SEQ" --face $FACE --layout "$TMP/xlights_rgbeffects.xml" --model "Matrix - 1L"
python scripts/face_backgrounds.py "$SEQ" --bg "Matrix - 1L=#0A2A60,#0A4A2A:#8A6018,#5A7AA8"
python scripts/add_gnome_eyes.py "$SEQ" --model "Nelly Gnome" --state Eyes --track Lyrics --gap 2.0
python scripts/gnome_colors.py "$SEQ" --model "Nelly Gnome" --sing-track Lyrics --sing-gap 2.0 --brims "Hi Brim,Lo Brim" --eyes-state Eyes \
    --parts "0-46.25=Hat:#5ABEFF,Hi Brim:#5ABEFF,Lo Brim:#5ABEFF,Hair:#A0603A,Bows:#FFFFFF,Feet:#1846D2,Nose:#F0A080;46.25-99.6=Hat:#E81824,Hi Brim:#E81824,Lo Brim:#E81824,Hair:#A0603A,Bows:#10A83C,Feet:#FFBE28,Nose:#F0A080;99.6-159=Hat:#10A83C,Hi Brim:#10A83C,Lo Brim:#10A83C,Hair:#A0603A,Bows:#E81824,Feet:#FFBE28,Nose:#F0A080"

step "spinners, flakes, ornaments, spiral trees"
python scripts/add_spinners_flakes.py "$SEQ" --chorus "$CH" --seed boston | tail -n 1
python scripts/add_ornaments.py "$SEQ" --chorus "$CH" | tail -n 1
python scripts/add_spinner_submodels.py "$SEQ" --chorus "$CH" --seed boston | tail -n 1
python scripts/add_flake_submodels.py "$SEQ" --chorus "$CH" --seed boston | tail -n 1
python scripts/add_nsr_trees.py "$SEQ" --chorus "$CH" --hook boston --seed boston --body "#10A83C,#1846D2,#10A83C,#0A6E3C" \
    --ornaments "#E81824,#FFBE28,#FFFFFF,#E81824,#5ABEFF,#FFBE28" | tail -n 1

step "mega trees: native layers for the shader slots, then the scenes"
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
python scripts/replace_shaders.py "$SEQ" --rows "AA Mega Super Tree" --story "$STORY" --sections "$SECTIONS" --seed boston \
    --avoid tendril,galaxy,pinwheel,curtain,spirals,spirals_fast,snowwash,snowstorm,circles,fireworks,spirograph,ripple \
    --extra "intro=garlands;verse=garlands;chorus=garlands,lines;peak=garlands;outro=garlands" | tail -n 2
python scripts/copy_rows.py "$SEQ" "AA Mega Super Tree=>AA Mega Tree"
ms boston_tree.py "AA Mega Super Tree" 32x75 --overlay
ms boston_tree.py "AA Mega Tree" 28x50 --overlay

step "scenes on the matrices"
ms boston_garage.py "Matrix Garage Right" 66x44
ms boston_garage.py "Matrix Garage Left" 48x27
ms boston_boards.py "Matrix - 1L" 48x32 --overlay
ms boston_boards.py "Matrix - 2R" 48x32
ms boston_boards.py "Window Frame-Upper-1 Matrix" 13x27
ms boston_boards.py "Window Frame-Upper-3 Matrix" 17x27
ms boston_boards.py "Matrix Seeds" 28x41
ms boston_boards.py "Matrix-mini-left,Matrix-mini-right" ""
ms boston_boards.py "Matrix - ColL,Matrix - ColR" "" --layout "$T/xlights_rgbeffects.xml"

step props
ms boston_props.py "Mega Super Star" 30x30
ms boston_props.py "Mega Star" 30x30
ms boston_props.py "Group - Pixel Tree Stars" 10x10
for m in "Lg Star - 01" "Lg Star - 02" "Md Star - 01" "Md Star - 02"; do ms boston_props.py "$m" 10x10; done
ms boston_props.py "Group - Pixie Poles" 6x50
ms boston_props.py "Group - Pixie Spheres" 10x5
ms boston_props.py "Group - Candy Canes" 51x100
ms boston_props.py "Group - Presents" 11x11
ms boston_props.py "Group - PixStakes" 10x10
for m in "Md 360 Mini Tree Coro - 01L" "Md 360 Mini Tree Coro - 02R"; do ms boston_props.py "$m" 10x10; done
for m in "Lg 360 Mini Tree Coro - 01L" "Lg 360 Mini Tree Coro - 02R"; do ms boston_props.py "$m" 10x17; done
python scripts/add_icicle_looks.py "$SEQ" --plan "0-15.6=twinkle;15.6-30.7=drip;30.7-46.25=grow;46.25-61.55=candy;61.55-76.2=marquee;76.2-91.9=fall;91.9-99.6=expand;99.6-114.8=chase;114.8-129.55=garlands;129.55-145.3=fireworks;145.3-159=sparkle" \
    --colours "#5ABEFF,#FFBE28,#E81824" | tail -n 1

step "house: flat trees, poles, arches, outline, cubes"
python scripts/replace_vu.py "$SEQ" --rows "Group - Flat Trees" "Group - Pixel Tree" "Group - Column Matrices" --style flat stakes columns | tail -n 1
python scripts/pair_flat_trees.py "$SEQ" | tail -n 1
python scripts/add_triple_arches.py "$SEQ" --chorus "$CH" | tail -n 1
for m in "Group - House Outline" "Group - Arches" "Group - Yard Boarders" "Group - Spiral Trees" "Group - Floods" "Group - Flat Trees" \
         "Group - Stars" "Group - Flat Tree Stars" "Wreath-Inner" "Wreath-Outer"; do ms boston_house.py "$m" 50x10; done
for n in 1 2 3 4 5; do for f in "Sflake 1" "Sflake 2" "Sflake 3" Star; do ms boston_house.py "Pole $n $f" 10x10; done; done
python scripts/cube_letters.py "$SEQ" --word NICE --prefix nice --spans "$CH" --edge --hold 1.2 --colours "#FFFFFF,#FFBE28,#FF3040,#30E060" | tail -n 1
python $SC/boston_lift.py "$SEQ"

for m in "Group - Floods" "Group - Arches" "Group - Candy Canes" "Group - PixStakes" "Group - Presents" "Group - Pixie Spheres" "Group - Triple Arches" "Mega Super Star" \
         "Mega Star" "Group - Flat Tree Stars"; do ms boston_claps.py "$m" 50x10 --overlay; done

step "quiet parts: props rest, then join step by step until the first chorus"
LAST="Group - PixStakes,Group - Presents,Group - Triple Arches,SS Spinner *"
MID="$LAST,Group - Arches,Group - Candy Canes,Group - Pixie *,Ornament *,Group - Pixel Tree Stars,?? Star - *"
FIRST="$MID,!Group - Floods,FlatTree-*,Group - Flat Tree*,Group - Spiral Trees,Group - Pixel Tree,Group - Column Matrices,Pole *,Spiral X *,ChromaFlake *,EFlake46,?? 360 Mini Tree *"
python scripts/rest_props.py "$SEQ" --rest "0-15.6=$FIRST" --rest "15.6-30.7=$MID" --rest "30.7-46.2=$LAST" \
    --rest "147.3-153=$LAST,FlatTree-*,Group - Flat Tree*,Group - Pixie Spheres" --rest "153-159.15=$MID,FlatTree-*,Group - Flat Tree*,Spiral X *,?? 360 Mini Tree *"
python $SC/boston_hand_edits.py "$SEQ"

step "whole house + moving heads"
python scripts/add_end_fade.py "$SEQ" --secs 1
ms boston_props.py "99 Whole House w Matrix (last group)" 1000x400 --overlay
python scripts/mh_pops.py "$SEQ" --beat 0.488 \
    --pops "$(cd $SC && python -c "
import json, sys
b = [t for t, _ in json.load(open(sys.argv[1]))]
print(','.join(f'{min(b, key=lambda x: abs(x - t)):.3f}:{s}' for t, s in ((61.55, 'burst:2'), (99.6, 'fall:2.4'), (114.8, 'trade:2.4'), (129.55, 'close:2.4'), (137.3, 'waveL:2.2'), (153.0, 'fan:4.5'))))" "$W/beats.json")" | tail -n 1
python scripts/blank_repeated_words.py "$SEQ" --model TV-Right | tail -n 1
python scripts/set_author.py "$SEQ"
python scripts/fit_story_pictures.py "$SEQ" | tail -n 3
python scripts/add_end_fade.py "$SEQ" --secs 1 --also "Bulb Red" "Bulb Green" "Bulb Yellow" "Nelly Gnome"
step check
python scripts/check_xsq_refs.py "$SEQ"
python scripts/compare_songs.py "$SEQ"
python scripts/find_dark_props.py "$SEQ"
rm -rf "$TMP"
step done

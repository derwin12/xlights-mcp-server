#!/usr/bin/env bash
# 'That Time Of Year' (2026): ShowFolderAI base build (adv_base.sh) -> ShowFolder3D, the whole chain (re-runnable).
# A GIANT ADVENT CALENDAR on the right garage door, a toy carousel on the left (no film clip), boards and windows in
# adv_boards.py, mega trees adv_tree.py, prop moves adv_props.py. All drawn art is original.
# Duet: his lines = Pip the snowman (adv_face.py, embedded in the sequence) on Matrix - 1L, Nellis Gnome, Bulb Blue;
# the families = Nelly Gnome, Bulbs Yellow / Red / Green.
set -euo pipefail
cd "$(dirname "$0")/../../.."
export PYTHONPATH=src PYTHONIOENCODING=utf-8
T=E:/2023/ShowFolder3D
NAME="Olaf - That Time Of Year (2026)"
SEQ="$T/$NAME.xsq"
AI=F:/ShowFolderAI/Olaf-That-Time-Of-Year.xsq
STORY=F:/ShowFolderAI/Olaf-That-Time-Of-Year.story.json
SECTIONS=F:/ShowFolderAI/Olaf-That-Time-Of-Year.sections.json
SC=scripts/stories/scenes
CH=$(cd $SC && python -c "import adv_common as C; print(C.CH)")
HE="Lyrics - Singing Tree Male"; THEY="Lyrics - Singing Tree Female"
STAMP=$(date +%Y%m%d%H%M%S)
ms() { f=$1; m=$2; z=$3; shift 3; python scripts/matrix_scenes.py "$SC/$f" "$SEQ" --model "$m" ${z:+--size $z} "$@" --out "$SEQ" | grep -v "^ *stage" | head -n 4; }
step() { echo "== $(date +%T) $*"; }

[ -f "$SEQ" ] && mv "$SEQ" "$SEQ.old$STAMP"
[ -f "$T/Audio/$NAME.mp3" ] && mv "$T/Audio/$NAME.mp3" "$T/Audio/$NAME.mp3.old$STAMP"

step map
python scripts/map_sequence.py "$AI" "$T" --name "$NAME" --map scripts/maps_ai_to_production.json --face-def "ChromaBulb Face" | tail -n 3
python scripts/copy_rows.py "$SEQ" "Mega Super Star=>Mega Star" "Group - Flat Trees=>Group - Column Matrices" \
    "Group - Flat Trees=>Group - Pixel Tree" "Eaves - Icicles=>Group - Pixie Poles"

step faces
F="$T/Faces/PipSnowman"; TMP=$(mktemp -d)
[ -f "$F/PipSnowman_AI_EO.png" ] || python $SC/adv_face.py "$F"
cp "$T/xlights_rgbeffects.xml" "$TMP/"                    # xLights has the show open: the def goes in the sequence only
python scripts/add_face_def.py "$TMP" --images "$F" --name PipSnowman --models "Matrix - 1L"
python scripts/set_faces.py "$SEQ" --face "Matrix - 1L=PipSnowman:Auto:$HE" \
    --face "Nellis Gnome=Nellis Gnome w eye usage:Open:$HE:Static" --palette "Nellis Gnome=#C46740,#FFFFFF,#FFFFFF,#FFFFFF,#008080" \
    --face "Nelly Gnome=Nelly Gnome:Auto:$THEY:Static" --palette "Nelly Gnome=" \
    --face "Bulb Blue=ChromaBulb Face:Auto:$HE" --face "Bulb Yellow=ChromaBulb Face:Auto:$THEY" \
    --face "Bulb Red=ChromaBulb Face:Auto:$THEY" --face "Bulb Green=ChromaBulb Face:Auto:$THEY" \
    --palette "Bulb Red=#FFFFFF,#FFFFFF,#FF4A23,#DCD99B" --palette "Bulb Green=#FFFFFF,#FFFFFF,#86B500,#51DC88" \
    --palette "Bulb Blue=#FFFFFF,#FFFFFF,#237DDC,#CF5FE3" --palette "Bulb Yellow=#FFFFFF,#FFFFFF,#DCD99B,#FF4A23"
python - "$SEQ" <<'PY'
import re, sys, xml.etree.ElementTree as ET
p = sys.argv[1]; tree = ET.parse(p); r = tree.getroot(); db = r.find("EffectDB"); n = 0
for el in r.find("ElementEffects"):
    if el.get("name") in ("Bulb Red", "Bulb Green", "Bulb Blue", "Bulb Yellow", "Matrix - 1L"):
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
print(f"faces only while singing: {n} effects")
PY
python scripts/embed_faces.py "$SEQ" --face PipSnowman --layout "$TMP/xlights_rgbeffects.xml" --model "Matrix - 1L"
python scripts/face_backgrounds.py "$SEQ" --bg "Matrix - 1L=#0A2A50,#3A0A48:#5A6A20,#7A3A88"
python scripts/add_gnome_eyes.py "$SEQ" --model "Nelly Gnome" --state Eyes --track "$THEY" --gap 2.0
python scripts/gnome_colors.py "$SEQ" --model "Nelly Gnome" --sing-track "$THEY" --sing-gap 2.0 \
    --parts "0-107.8=Hat:#FF4A23,Hi Brim:#FF4A23,Lo Brim:#FF4A23,Hair:#FFC860,Bows:#23AB7D,Feet:#860090,Nose:#F0A080;107.8-214.2=Hat:#CF5FE3,Hi Brim:#CF5FE3,Lo Brim:#CF5FE3,Hair:#FFC860,Bows:#237DDC,Feet:#86B500,Nose:#F0A080"
python scripts/gnome_colors.py "$SEQ" --model "Nellis Gnome" --sing-track "$HE" --sing-gap 2.0 --brims "Hi Brim,Lo Brim" \
    --parts "0-93.9=hat:#86B500,Hi Brim:#86B500,Lo Brim:#86B500,body:#860090,beard:#FFFFFF,feet:#FF4A23,nose:#F0A080;93.9-182.7=hat:#237DDC,Hi Brim:#237DDC,Lo Brim:#237DDC,body:#FF4A23,beard:#FFFFFF,feet:#23AB7D,nose:#F0A080;182.7-214.2=hat:#FF4A23,Hi Brim:#FF4A23,Lo Brim:#FF4A23,body:#86B500,beard:#FFFFFF,feet:#860090,nose:#F0A080"

step "spinners (the middle one has its own part), flakes, ornaments, spiral trees"
python scripts/add_spinners_flakes.py "$SEQ" --chorus "$CH" --seed advent | tail -n 2
python scripts/add_ornaments.py "$SEQ" --chorus "$CH" | tail -n 1
python scripts/add_spinner_submodels.py "$SEQ" --chorus "$CH" --seed advent
python scripts/add_flake_submodels.py "$SEQ" --chorus "$CH" --seed advent | tail -n 1
python scripts/add_nsr_trees.py "$SEQ" --chorus "$CH" --hook-times "44.98,79.35,127.12,182.7,204.4" --seed advent \
    --body "#23AB7D,#CF5FE3,#237DDC,#86B500" --ornaments "#FF4A23,#DCD99B,#CF5FE3,#86B500,#237DDC,#FF4A23" | tail -n 1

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
python scripts/replace_shaders.py "$SEQ" --rows "AA Mega Super Tree" --story "$STORY" --sections "$SECTIONS" --seed advent \
    --avoid galaxy,pinwheel,curtain,spirals,spirals_fast,snowwash,snowstorm,circles,fireworks,butterfly,spirograph,tendril \
    --extra "intro=garlands;verse=garlands,ripple;chorus=ripple,garlands,lines;peak=ripple;outro=garlands" | tail -n 3
python scripts/copy_rows.py "$SEQ" "AA Mega Super Tree=>AA Mega Tree"
ms adv_tree.py "AA Mega Super Tree" 32x75 --overlay
ms adv_tree.py "AA Mega Tree" 28x50 --overlay

step "scenes on the matrices"
ms adv_garage.py "Matrix Garage Right" 66x44
ms adv_garage.py "Matrix Garage Left" 48x27
ms adv_boards.py "Matrix - 1L" 48x32 --overlay
ms adv_boards.py "Matrix - 2R" 48x32
ms adv_boards.py "Window Frame-Upper-1 Matrix" 13x27
ms adv_boards.py "Window Frame-Upper-3 Matrix" 17x27
ms adv_boards.py "Matrix Seeds" 28x41
ms adv_boards.py "TV-Right" 150x100
ms adv_boards.py "Matrix-mini-left,Matrix-mini-right" ""
ms adv_boards.py "Matrix - ColL,Matrix - ColR" "" --layout "$T/xlights_rgbeffects.xml"

step props
ms adv_props.py "Mega Super Star" 30x30
ms adv_props.py "Mega Star" 30x30
ms adv_props.py "Group - Pixel Tree Stars" 10x10
for m in "Lg Star - 01" "Lg Star - 02" "Md Star - 01" "Md Star - 02"; do ms adv_props.py "$m" 10x10; done
ms adv_props.py "Group - Pixie Poles" 6x50
ms adv_props.py "Group - Pixie Spheres" 10x5
ms adv_props.py "Group - Candy Canes" 51x100
ms adv_props.py "Group - Presents" 11x11
ms adv_props.py "Group - PixStakes" 10x10
for m in "Md 360 Mini Tree Coro - 01L" "Md 360 Mini Tree Coro - 02R"; do ms adv_props.py "$m" 10x10; done
for m in "Lg 360 Mini Tree Coro - 01L" "Lg 360 Mini Tree Coro - 02R"; do ms adv_props.py "$m" 10x17; done
python scripts/add_icicle_looks.py "$SEQ" --plan "0-34.3=twinkle;34.3-44.98=grow;44.98-59.8=marquee;59.8-79.3=candy;79.3-93.97=expand;93.97-107.86=chase;107.86-127.1=garlands;127.1-138.5=shock;138.5-160.4=drip;160.4-182.7=sparkle;182.7-204.4=fireworks;204.4-214.2=fall" \
    --colours "#FF4A23,#86B500,#237DDC" | tail -n 1

step "house: flat trees, poles, arches, outline, cubes"
python scripts/replace_vu.py "$SEQ" --rows "Group - Flat Trees" "Group - Pixel Tree" "Group - Column Matrices" --style flat stakes columns | tail -n 1
python scripts/pair_flat_trees.py "$SEQ" | tail -n 1
python scripts/add_pole_flakes.py "$SEQ" --chorus "$CH" --seed advent | tail -n 1
python scripts/add_triple_arches.py "$SEQ" --chorus "$CH" | tail -n 1
python scripts/vary_chases.py "$SEQ" | tail -n 1
python scripts/add_house_hv.py "$SEQ" --chorus "$CH" --story "$STORY" --seed advent | tail -n 1
python scripts/cube_letters.py "$SEQ" --track "$HE" --word SNOW --times "36;83.6;117.15;190;206" --spans "$CH" --edge --hold 2.4 --colours "#FF4A23,#DCD99B,#86B500,#CF5FE3" | tail -n 1
python $SC/adv_lift.py "$SEQ"

step "whole house + moving heads"
python scripts/add_end_fade.py "$SEQ" --secs 1.6
ms adv_props.py "99 Whole House w Matrix (last group)" 1000x400 --overlay
python scripts/mh_pops.py "$SEQ" --beat 0.455 --pops "34.3:open:2.6:white,79.35:scissor:2.2:white,107.86:wave:2.2:white,127.12:cross:2:white,160.4:search:4:white,182.7:rise:2.6:white,204.4:peak:4.5:white" | tail -n 1
python scripts/set_author.py "$SEQ"
python scripts/fit_story_pictures.py "$SEQ" | tail -n 3
python scripts/add_end_fade.py "$SEQ" --secs 1.6 --fade-in 2 --also "Bulb Red" "Bulb Green" "Bulb Blue" "Bulb Yellow" "Nelly Gnome" "Nellis Gnome"
step check
python scripts/check_xsq_refs.py "$SEQ"
step done

#!/usr/bin/env bash
# Random Rob 'Silent Night Shift' (deep house carol medley, no video): ShowFolderAI base build -> ShowFolder3D, the whole
# chain (re-runnable). THE NIGHT SHIFT AT THE NORTH POLE across both garage doors (sns_garage.py); the trees, boards,
# windows and minis each play their own part (sns_tree.py, sns_boards.py); prop moves per carol in sns_props.py.
# Female lead: the drawn NightShiftSinger on Matrix - 1L, Nelly Gnome, Bulb Yellow; the other bulbs join the shared lines.
set -euo pipefail
cd "$(dirname "$0")/../../.."
export PYTHONPATH=src PYTHONIOENCODING=utf-8
T=E:/2023/ShowFolder3D
NAME="Random Rob - Silent Night Shift (2026)"
SEQ="$T/$NAME.xsq"
AI=F:/ShowFolderAI/Random-Rob-Silent-Night-Shift.xsq
STORY=F:/ShowFolderAI/Random-Rob-Silent-Night-Shift.story.json
SECTIONS=F:/ShowFolderAI/Random-Rob-Silent-Night-Shift.sections.json
SC=scripts/stories/scenes
FACE=NightShiftSinger
CH=$(cd $SC && python -c "import sns_common as C; print(C.CH)")
STAMP=$(date +%Y%m%d%H%M%S)
TMP=$(mktemp -d)
ms() { f=$1; m=$2; z=$3; shift 3; python scripts/matrix_scenes.py "$SC/$f" "$SEQ" --model "$m" ${z:+--size $z} "$@" --out "$SEQ" | head -n 4; }
step() { echo "== $(date +%T) $*"; }

[ -f "$SEQ" ] && mv "$SEQ" "$SEQ.old$STAMP"
[ -f "$T/Audio/$NAME.mp3" ] && mv "$T/Audio/$NAME.mp3" "$T/Audio/$NAME.mp3.old$STAMP"

step map
python scripts/map_sequence.py "$AI" "$T" --name "$NAME" --map scripts/maps_ai_to_production.json \
    --face-def "ChromaBulb Face" --os-font-text "TV-Right=150" | tail -n 5
python scripts/trim_sequence.py "$SEQ" --end 447          # the music is out by 446, the file runs to 452
python scripts/copy_rows.py "$SEQ" "Mega Super Star=>Mega Star" "Group - Flat Trees=>Group - Column Matrices" \
    "Group - Flat Trees=>Group - Pixel Tree" "Eaves - Icicles=>Group - Pixie Poles"

step faces
F="$T/Faces/$FACE"
[ -f "$F/${FACE}_AI_EO.png" ] || python scripts/ghibli_face.py "$F" --name $FACE --size 48x32 --look nightshift
cp "$T/xlights_rgbeffects.xml" "$TMP/"                    # xLights may have the show open: the def goes in the sequence
python scripts/add_face_def.py "$TMP" --images "$F" --name $FACE --models "Matrix - 1L"
LEAD="Lyrics - Singing Tree Female"; ALL="Lyrics - Singing Tree Male"
python scripts/set_faces.py "$SEQ" --face "Matrix - 1L=$FACE:Auto:Lyrics" \
    --face "Nelly Gnome=Nelly Gnome:Auto:$LEAD:Static" --palette "Nelly Gnome=" \
    --face "Bulb Yellow=ChromaBulb Face:Auto:$LEAD" --face "Bulb Red=ChromaBulb Face:Auto:$ALL" \
    --face "Bulb Green=ChromaBulb Face:Auto:$ALL" --face "Bulb Blue=ChromaBulb Face:Auto:$ALL" \
    --palette "Bulb Red=#FFFFFF,#FFFFFF,#FF0066,#B2FF66" --palette "Bulb Green=#FFFFFF,#FFFFFF,#5BE539,#FF99FF" \
    --palette "Bulb Blue=#FFFFFF,#FFFFFF,#1900FF,#E5775B" --palette "Bulb Yellow=#FFFFFF,#FFFFFF,#B2FF66,#D100D1"
python - "$SEQ" <<'PY'
import re, sys, xml.etree.ElementTree as ET
p = sys.argv[1]; tree = ET.parse(p); r = tree.getroot(); db = r.find("EffectDB"); n = 0
for el in r.find("ElementEffects"):
    if el.get("name") in ("Bulb Red", "Bulb Green", "Bulb Blue", "Bulb Yellow"):
        for e in el.iter("Effect"):
            if e.get("name") != "Faces":
                continue
            s = db[int(e.get("ref"))].text
            for k in ("Outline", "Fade", "SuppressWhenNotSinging"):
                s = re.sub(rf",?E_CHECKBOX_Faces_{k}=\d", "", s) + f",E_CHECKBOX_Faces_{k}=1"
            s = re.sub(r",?E_SPINCTRL_Faces_LeadFrames=\d+", "", s) + ",E_SPINCTRL_Faces_LeadFrames=120"
            ET.SubElement(db, "Effect").text = s
            e.set("ref", str(len(db) - 1)); n += 1
tree.write(p, encoding="UTF-8", xml_declaration=True)
print(f"bulb faces: outline on for {n} effects")
PY
python scripts/embed_faces.py "$SEQ" --face $FACE --layout "$TMP/xlights_rgbeffects.xml" --model "Matrix - 1L"
python scripts/face_backgrounds.py "$SEQ" --palette "$STORY" --bg "Matrix - 1L"
python scripts/add_gnome_eyes.py "$SEQ" --model "Nelly Gnome" --state Eyes --track "$LEAD" --gap 2.0
python scripts/gnome_colors.py "$SEQ" --model "Nelly Gnome" --sing-track "$LEAD" --sing-gap 2.0 \
    --brims "Hi Brim,Lo Brim" --eyes-state Eyes \
    --parts "0-138.8=Hat:#FF0066,Hi Brim:#FFFFFF,Lo Brim:#FFFFFF,Hair:#E5775B,Bows:#5BE539,Feet:#1900FF,Nose:#F0A080;138.8-264.4=Hat:#1900FF,Hi Brim:#FF99FF,Lo Brim:#FF99FF,Hair:#E5775B,Bows:#B2FF66,Feet:#D100D1,Nose:#F0A080;264.4-447=Hat:#009E8E,Hi Brim:#B2FF66,Lo Brim:#B2FF66,Hair:#E5775B,Bows:#FF0066,Feet:#5BE539,Nose:#F0A080"

step "spinners, flakes, ornaments, spiral trees"
python scripts/add_spinners_flakes.py "$SEQ" --chorus "$CH" --seed sns
python scripts/add_ornaments.py "$SEQ" --chorus "$CH"
python scripts/add_spinner_submodels.py "$SEQ" --chorus "$CH" --seed sns
python scripts/add_flake_submodels.py "$SEQ" --chorus "$CH" --seed sns
python scripts/add_nsr_trees.py "$SEQ" --chorus "$CH" --hook night --seed sns \
    --ornaments "#5BE539,#FF0066,#1900FF,#B2FF66,#D100D1,#FF99FF,#E5775B"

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
python scripts/replace_shaders.py "$SEQ" --rows "AA Mega Super Tree" --story "$STORY" --sections "$SECTIONS" --seed sns \
    --avoid galaxy,pinwheel,curtain,spirals,spirals_fast \
    --extra "chorus=circles,bars,ripple,fireworks;verse=garlands,lines,snowstorm;pre=liquid,lines;outro=garlands"
python scripts/copy_rows.py "$SEQ" "AA Mega Super Tree=>AA Mega Tree"
ms sns_props.py "AA Mega Super Tree" 32x75 --overlay
ms sns_props.py "AA Mega Tree" 28x50 --overlay
ms sns_tree.py "AA Mega Super Tree" 32x75 --overlay
ms sns_tree.py "AA Mega Tree" 28x50 --overlay

step "scenes on the matrices"
ms sns_garage.py "Matrix Garage Left" 48x27
ms sns_garage.py "Matrix Garage Right" 66x44
ms sns_boards.py "Matrix - 2R" 48x32
ms sns_boards.py "Matrix - 1L" 48x32 --overlay
ms sns_boards.py "Window Frame-Upper-1 Matrix" 13x27
ms sns_boards.py "Window Frame-Upper-3 Matrix" 17x27
ms sns_boards.py "Matrix Seeds" 28x41
ms sns_boards.py "Matrix-mini-left,Matrix-mini-right" ""
ms sns_boards.py "Matrix - ColL,Matrix - ColR" "" --layout "$T/xlights_rgbeffects.xml"

step props
ms sns_props.py "Mega Super Star" 30x30
ms sns_props.py "Mega Star" 30x30
ms sns_props.py "Group - Pixel Tree Stars" 10x10
for m in "Lg Star - 01" "Lg Star - 02" "Md Star - 01" "Md Star - 02"; do ms sns_props.py "$m" 10x10; done
ms sns_props.py "Group - Pixie Poles" 6x50
ms sns_props.py "Group - Pixie Spheres" 10x5
ms sns_props.py "Group - Candy Canes" 51x100
ms sns_props.py "Group - Presents" 11x11
ms sns_props.py "Group - PixStakes" 10x10
for m in "Md 360 Mini Tree Coro - 01L" "Md 360 Mini Tree Coro - 02R"; do ms sns_props.py "$m" 10x10; done
for m in "Lg 360 Mini Tree Coro - 01L" "Lg 360 Mini Tree Coro - 02R"; do ms sns_props.py "$m" 10x17; done
python scripts/add_icicle_looks.py "$SEQ" --plan "0-11.3=twinkle;11.3-20.2=marquee;20.2-30.7=garlands;30.7-58.2=twinkle;58.2-75.8=sparkle;75.8-92.9=comets;92.9-107.9=drip;107.9-128.7=marquee;128.7-138.8=fireworks;138.8-156.4=twinkle;156.4-173.6=comets;173.6-193.3=drip;193.3-207.4=fireworks;207.4-225.6=twinkle;225.6-264.4=drip2;264.4-300.4=comets;300.4-323=drip;323-349.3=sparkle;349.3-366.9=marquee;366.9-386.4=twinkle;386.4-394=fireworks;394-410.4=garlands;410.4-436=comets;436-447=drip" | tail -n 1
ms sns_props.py "Eaves - Icicles" 172x16 --overlay

step "house: flat trees, poles, arches, outline"
python scripts/replace_vu.py "$SEQ" --rows "Group - Flat Trees" "Group - Pixel Tree" "Group - Column Matrices" \
    --style flat stakes columns
python scripts/pair_flat_trees.py "$SEQ"
python scripts/add_pole_flakes.py "$SEQ" --chorus "$CH" --seed sns
python scripts/add_triple_arches.py "$SEQ" --chorus "$CH"
python scripts/vary_chases.py "$SEQ"
python scripts/add_house_hv.py "$SEQ" --chorus "$CH" --story "$STORY" --seed sns
python scripts/cube_letters.py "$SEQ" --word NITE --prefix night --spans "47.4-58.2;173.6-193.3;207.4-225.6"

step "whole house + moving heads"
python scripts/add_end_fade.py "$SEQ" --secs 2.5
ms sns_props.py "99 Whole House w Matrix (last group)" 1000x400 --overlay
python scripts/mh_pops.py "$SEQ" --pops "$(cat F:/ShowFolderAI/SongWork/Random-Rob-Silent-Night-Shift/pops.txt)"
python scripts/blank_repeated_words.py "$SEQ" --model TV-Right
python scripts/set_author.py "$SEQ"
python scripts/fit_story_pictures.py "$SEQ" --size "Eaves - Icicles=172x16" | tail -n 4
python scripts/add_end_fade.py "$SEQ" --secs 2.5 --also "Bulb Red" "Bulb Green" "Bulb Blue" "Bulb Yellow" "Nelly Gnome"
step check
python scripts/check_xsq_refs.py "$SEQ"
rm -rf "$TMP"
step done

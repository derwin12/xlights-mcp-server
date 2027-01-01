#!/usr/bin/env bash
# Carly Rae Jepsen 'Run Away With Me (Avello Remix)' (audio upload; the video is a palm-tree visualizer): ShowFolderAI
# base build -> ShowFolder3D, the whole chain (re-runnable). A BOUNCY CALIFORNIA GETAWAY: both garage doors
# (rawm_garage.py), the boards and windows (rawm_boards.py), the mega trees (rawm_tree.py), prop moves (rawm_props.py).
# Female lead: the drawn CarlyRunAway (ghibli_face.py --look carlyrun, from the user's photo) on Matrix - 1L, Nelly
# Gnome, Bulb Yellow; Bulb Red / Green / Blue only on the chopped hook (rawm_hook_track.py). Words: rawm_fix_words.py (run before the base build's --redo xsq).
set -euo pipefail
cd "$(dirname "$0")/../../.."
export PYTHONPATH=src PYTHONIOENCODING=utf-8
T=E:/2023/ShowFolder3D
NAME="Carly Rae Jepsen - Run Away With Me (2026)"
SEQ="$T/$NAME.xsq"
AI=F:/ShowFolderAI/Carly-Rae-Jepsen-Run-Away-With-Me.xsq
STORY=F:/ShowFolderAI/Carly-Rae-Jepsen-Run-Away-With-Me.story.json
SECTIONS=F:/ShowFolderAI/Carly-Rae-Jepsen-Run-Away-With-Me.sections.json
SC=scripts/stories/scenes
FACE=CarlyRunAway
CH=$(cd $SC && python -c "import rawm_common as C; print(C.CH)")
END=$(cd $SC && python -c "import rawm_common as C; print(C.END)")
STAMP=$(date +%Y%m%d%H%M%S)
TMP=$(mktemp -d)
ms() { f=$1; m=$2; z=$3; shift 3; python scripts/matrix_scenes.py "$SC/$f" "$SEQ" --model "$m" ${z:+--size $z} "$@" --out "$SEQ" | grep -v "^ *stage" | head -n 4; }
step() { echo "== $(date +%T) $*"; }

[ -f "$SEQ" ] && mv "$SEQ" "$SEQ.old$STAMP"
[ -f "$T/Audio/$NAME.mp3" ] && mv "$T/Audio/$NAME.mp3" "$T/Audio/$NAME.mp3.old$STAMP"

step map
python scripts/map_sequence.py "$AI" "$T" --name "$NAME" --map scripts/maps_ai_to_production.json \
    --face-def "ChromaBulb Face" --os-font-text "TV-Right=150" | tail -n 5
python scripts/trim_sequence.py "$SEQ" --end "$END"          # the music has died away; the upload runs to 218.9
python scripts/copy_rows.py "$SEQ" "Mega Super Star=>Mega Star" "Group - Flat Trees=>Group - Column Matrices" \
    "Group - Flat Trees=>Group - Pixel Tree" "Eaves - Icicles=>Group - Pixie Poles"

step faces
F="$T/Faces/$FACE"
[ -f "$F/${FACE}_AI_EO.png" ] || python scripts/ghibli_face.py "$F" --name $FACE --size 48x32 --look carlyrun
cp "$T/xlights_rgbeffects.xml" "$TMP/"                    # xLights may have the show open: the def goes in the sequence
python scripts/add_face_def.py "$TMP" --images "$F" --name $FACE --models "Matrix - 1L"
# one bulb (Yellow) + Nelly Gnome sing Carly's solo lines; Red / Green / Blue join only on the chopped hook (user)
python $SC/rawm_hook_track.py "$SEQ"
python scripts/set_faces.py "$SEQ" --face "Matrix - 1L=$FACE:Auto:Lyrics" \
    --face "Nelly Gnome=Nelly Gnome:Auto:Lyrics:Static" --palette "Nelly Gnome=" \
    --face "Bulb Yellow=ChromaBulb Face:Auto:Lyrics" --face "Bulb Red=ChromaBulb Face:Auto:Lyrics - Hooks" \
    --face "Bulb Green=ChromaBulb Face:Auto:Lyrics - Talk Green" --face "Bulb Blue=ChromaBulb Face:Auto:Lyrics - Talk Blue" \
    --palette "Bulb Red=#FFFFFF,#FFFFFF,#DD4082,#EEFF99" --palette "Bulb Green=#FFFFFF,#FFFFFF,#6DE363,#67CEE4" \
    --palette "Bulb Blue=#FFFFFF,#FFFFFF,#23658B,#D47425" --palette "Bulb Yellow=#FFFFFF,#FFFFFF,#EEFF99,#8A51F6"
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
python scripts/add_gnome_eyes.py "$SEQ" --model "Nelly Gnome" --state Eyes --track Lyrics --gap 2.0
# Nelly Gnome on holiday: flamingo hat + aqua brims, then violet / lemon in the second half, mango at the sunset
python scripts/gnome_colors.py "$SEQ" --model "Nelly Gnome" --sing-track Lyrics --sing-gap 2.0 \
    --brims "Hi Brim,Lo Brim" --eyes-state Eyes \
    --parts "0-130.2=Hat:#DD4082,Hi Brim:#67CEE4,Lo Brim:#67CEE4,Hair:#B07A4C,Bows:#EEFF99,Feet:#8A51F6,Nose:#F0A080;130.2-191.6=Hat:#8A51F6,Hi Brim:#EEFF99,Lo Brim:#EEFF99,Hair:#B07A4C,Bows:#6DE363,Feet:#DD4082,Nose:#F0A080;191.6-212=Hat:#D47425,Hi Brim:#DD4082,Lo Brim:#DD4082,Hair:#B07A4C,Bows:#67CEE4,Feet:#EEFF99,Nose:#F0A080"

step "spinners, flakes, ornaments, spiral trees"
python scripts/add_spinners_flakes.py "$SEQ" --chorus "$CH" --seed rawm
python scripts/add_ornaments.py "$SEQ" --chorus "$CH"
python scripts/add_spinner_submodels.py "$SEQ" --chorus "$CH" --seed rawm
python scripts/add_flake_submodels.py "$SEQ" --chorus "$CH" --seed rawm
python scripts/add_nsr_trees.py "$SEQ" --chorus "$CH" --hook away --seed rawm --body "#6DE363,#67CEE4,#8A51F6,#DD4082" \
    --ornaments "#DD4082,#EEFF99,#67CEE4,#6DE363,#D47425,#8A51F6"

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
python scripts/replace_shaders.py "$SEQ" --rows "AA Mega Super Tree" --story "$STORY" --sections "$SECTIONS" --seed rawm \
    --avoid galaxy,pinwheel,curtain,spirals,spirals_fast \
    --extra "verse=lines,garlands,plasma;pre=liquid,ripple;chorus=circles,fireworks,butterfly;intro=liquid,lines;outro=garlands"
python scripts/copy_rows.py "$SEQ" "AA Mega Super Tree=>AA Mega Tree"
ms rawm_tree.py "AA Mega Super Tree" 32x75 --overlay
ms rawm_tree.py "AA Mega Tree" 28x50 --overlay

step "scenes on the matrices"
ms rawm_garage.py "Matrix Garage Left" 48x27
ms rawm_garage.py "Matrix Garage Right" 66x44
ms rawm_boards.py "Matrix - 2R" 48x32
ms rawm_boards.py "Matrix - 1L" 48x32 --overlay
ms rawm_boards.py "Window Frame-Upper-1 Matrix" 13x27
ms rawm_boards.py "Window Frame-Upper-3 Matrix" 17x27
ms rawm_boards.py "Matrix Seeds" 28x41
ms rawm_boards.py "Matrix-mini-left,Matrix-mini-right" ""
ms rawm_boards.py "Matrix - ColL,Matrix - ColR" "" --layout "$T/xlights_rgbeffects.xml"

step props
ms rawm_props.py "Mega Super Star" 30x30
ms rawm_props.py "Mega Star" 30x30
ms rawm_props.py "Group - Pixel Tree Stars" 10x10
for m in "Lg Star - 01" "Lg Star - 02" "Md Star - 01" "Md Star - 02"; do ms rawm_props.py "$m" 10x10; done
ms rawm_props.py "Group - Pixie Poles" 6x50
ms rawm_props.py "Group - Pixie Spheres" 10x5
ms rawm_props.py "Group - Candy Canes" 51x100
ms rawm_props.py "Group - Presents" 11x11
ms rawm_props.py "Group - PixStakes" 10x10
for m in "Md 360 Mini Tree Coro - 01L" "Md 360 Mini Tree Coro - 02R"; do ms rawm_props.py "$m" 10x10; done
for m in "Lg 360 Mini Tree Coro - 01L" "Lg 360 Mini Tree Coro - 02R"; do ms rawm_props.py "$m" 10x17; done
python scripts/add_icicle_looks.py "$SEQ" --plan "0-30.35=twinkle;30.35-49.48=sparkle;49.48-72.52=drip;72.52-95.55=comets;95.55-126.5=chase;126.5-130.19=twinkle;130.19-143.57=garlands;143.57-158.92=drip2;158.92-164.68=comets;164.68-191.56=marquee;191.56-207.17=fireworks;207.17-212=twinkle" | tail -n 1

step "house: flat trees, poles, arches, outline"
python scripts/replace_vu.py "$SEQ" --rows "Group - Flat Trees" "Group - Pixel Tree" "Group - Column Matrices" \
    --style flat stakes columns
python scripts/pair_flat_trees.py "$SEQ"
python scripts/add_pole_flakes.py "$SEQ" --chorus "$CH" --seed rawm
python scripts/add_triple_arches.py "$SEQ" --chorus "$CH"
python scripts/vary_chases.py "$SEQ"
python scripts/add_house_hv.py "$SEQ" --chorus "$CH" --story "$STORY" --seed rawm
python scripts/cube_letters.py "$SEQ" --word AWAY --prefix away --spans "$CH" \
    --colours "#DD4082,#67CEE4,#EEFF99,#8A51F6"

step "whole house + moving heads"
python scripts/add_end_fade.py "$SEQ" --secs 3
ms rawm_props.py "99 Whole House w Matrix (last group)" 1000x400 --overlay
# seven short moments, each a different move (not Dream On's burst / cross / rise / fan): the drops, 'up in the
# clouds', the plane's take-off, the last run, the held end
python scripts/mh_pops.py "$SEQ" --pops "95.55:open:2:white,109.67:wave:2:iceblue,131.18:search:2.5:yellow,161.0:scissor:2.2:orange+white,164.68:peak:2.5:white,191.56:trade:3:yellow+iceblue,205.97:close:2.4:orange"
python scripts/blank_repeated_words.py "$SEQ" --model TV-Right
python scripts/set_author.py "$SEQ"
python scripts/fit_story_pictures.py "$SEQ" | tail -n 4
# the song title hand-written by the Sketch pen on the front of both mega trees through the build (user)
python $SC/rawm_sketch.py "$SEQ"
python scripts/add_end_fade.py "$SEQ" --secs 3 --also "Bulb Red" "Bulb Green" "Bulb Blue" "Bulb Yellow" "Nelly Gnome"
step check
python scripts/check_xsq_refs.py "$SEQ"
rm -rf "$TMP"
step done

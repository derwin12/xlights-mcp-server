#!/usr/bin/env bash
# The Cure 'Pictures of You' (the 1989 TV performance) as a NEW YEAR'S sequence: ShowFolderAI base build ->
# ShowFolder3D, the whole chain (re-runnable). A YEAR IN PICTURES: a polaroid for every month on the right garage door
# (poy_garage.py), the clock creeping to midnight, a 10..1 countdown, HAPPY NEW YEAR 2027 and fireworks over the whole
# house (poy_tree.py, poy_boards.py, poy_props.py). The music video plays on the left garage door.
# Male lead: the drawn CureSinger on Matrix - 1L, Nellis Gnome, Bulb Blue; Red and Green join the bridge and last verse.
set -euo pipefail
cd "$(dirname "$0")/../../.."
export PYTHONPATH=src PYTHONIOENCODING=utf-8
T=E:/2023/ShowFolder3D
NAME="The Cure - Pictures Of You (2026)"
SEQ="$T/$NAME.xsq"
AI=F:/ShowFolderAI/The-Cure-Pictures-Of-You.xsq
STORY=F:/ShowFolderAI/The-Cure-Pictures-Of-You.story.json
SECTIONS=F:/ShowFolderAI/The-Cure-Pictures-Of-You.sections.json
SC=scripts/stories/scenes
FACE=CureSingerFlat     # the flat poster-style face (user 2026-12-20); CureSinger = the first drawn one
CH=$(cd $SC && python -c "import poy_common as C; print(C.CH)")
STAMP=$(date +%Y%m%d%H%M%S)
TMP=$(mktemp -d)
ms() { f=$1; m=$2; z=$3; shift 3; python scripts/matrix_scenes.py "$SC/$f" "$SEQ" --model "$m" ${z:+--size $z} "$@" --out "$SEQ" | grep -v "^ *stage" | head -n 4; }
step() { echo "== $(date +%T) $*"; }

[ -f "$SEQ" ] && mv "$SEQ" "$SEQ.old$STAMP"
[ -f "$T/Audio/$NAME.mp3" ] && mv "$T/Audio/$NAME.mp3" "$T/Audio/$NAME.mp3.old$STAMP"

step map
python scripts/map_sequence.py "$AI" "$T" --name "$NAME" --map scripts/maps_ai_to_production.json \
    --face-def "ChromaBulb Face" --video-nocrop --os-font-text "TV-Right=150" | tail -n 3
python scripts/copy_rows.py "$SEQ" "Mega Super Star=>Mega Star" "Group - Flat Trees=>Group - Column Matrices" \
    "Group - Flat Trees=>Group - Pixel Tree" "Eaves - Icicles=>Group - Pixie Poles"

# the live show's clapping and cheering under the music's tail: fade the audio out 242.9-244.4 s, silence after
# (length kept, so the midnight scenes keep their times; the lights' end fade starts at 244.35)
ffmpeg -v error -y -i "$T/Audio/$NAME.mp3" -af "afade=t=out:st=242.9:d=1.5" -c:a libmp3lame -b:a 320k "$TMP/fade.mp3" \
    && mv "$TMP/fade.mp3" "$T/Audio/$NAME.mp3" && echo "audio: applause faded out from 242.9 s"

step faces
F="$T/Faces/$FACE"
[ -f "$F/${FACE}_AI_EO.png" ] || python scripts/ghibli_face.py "$F" --name $FACE --size 48x32 --look cure_flat
cp "$T/xlights_rgbeffects.xml" "$TMP/"                    # xLights may have the show open: the def goes in the sequence
python scripts/add_face_def.py "$TMP" --images "$F" --name $FACE --models "Matrix - 1L"
LOUDSPANS="156.9-179.6;190.4-212.7"
python scripts/set_faces.py "$SEQ" --face "Matrix - 1L=$FACE:Auto:Lyrics" \
    --face "Nellis Gnome=Nellis Gnome w eye usage:Open:Lyrics:Static" \
    --palette "Nellis Gnome=#C46740,#FFFFFF,#FFFFFF,#FFFFFF,#008080" \
    --face "Bulb Blue=ChromaBulb Face:Auto:Lyrics" \
    --face "Bulb Red=ChromaBulb Face:Auto:Lyrics" --face "Bulb Green=ChromaBulb Face:Auto:Lyrics" \
    --spans "Bulb Red=$LOUDSPANS" --spans "Bulb Green=$LOUDSPANS" \
    --palette "Bulb Red=#FFFFFF,#FFFFFF,#E8007A,#F5D76E" --palette "Bulb Green=#FFFFFF,#FFFFFF,#8AD8BA,#A000E8" \
    --palette "Bulb Blue=#FFFFFF,#FFFFFF,#60B8FF,#FF8AD8"
python - "$SEQ" <<'PY'
import re, sys, xml.etree.ElementTree as ET
p = sys.argv[1]; tree = ET.parse(p); r = tree.getroot(); db = r.find("EffectDB"); n = d = 0
for el in r.find("ElementEffects"):
    if el.get("name") == "Bulb Yellow":                   # one male singer: the female bulb stays dark
        for L in el.findall("EffectLayer"):
            for e in list(L):
                L.remove(e); d += 1
    if el.get("name") in ("Bulb Red", "Bulb Green", "Bulb Blue"):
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
print(f"bulb faces: outline on for {n} effects, {d} removed from Bulb Yellow")
PY
python scripts/embed_faces.py "$SEQ" --face $FACE --layout "$TMP/xlights_rgbeffects.xml" --model "Matrix - 1L"
python scripts/face_backgrounds.py "$SEQ" --bg "Matrix - 1L=#1A0638,#0C0420:#A000E8,#60B8FF"
python scripts/gnome_colors.py "$SEQ" --model "Nellis Gnome" --sing-track Lyrics --sing-gap 2.0 --brims "Hi Brim,Lo Brim" \
    --parts "0-101.4=hat:#3A00C0,Hi Brim:#3A00C0,Lo Brim:#3A00C0,body:#60B8FF,beard:#FFFFFF,feet:#A000E8,nose:#F0A080;101.4-179.3=hat:#E8007A,Hi Brim:#E8007A,Lo Brim:#E8007A,body:#A000E8,beard:#FFFFFF,feet:#F5D76E,nose:#F0A080;179.3-246=hat:#F5D76E,Hi Brim:#F5D76E,Lo Brim:#F5D76E,body:#FF8AD8,beard:#FFFFFF,feet:#8AD8BA,nose:#F0A080"

step "spinners, flakes, ornaments, spiral trees"
python scripts/add_spinners_flakes.py "$SEQ" --chorus "$CH" --seed pictures
python scripts/add_ornaments.py "$SEQ" --chorus "$CH"
python scripts/add_spinner_submodels.py "$SEQ" --chorus "$CH" --seed pictures
python scripts/add_flake_submodels.py "$SEQ" --chorus "$CH" --seed pictures
python scripts/add_nsr_trees.py "$SEQ" --chorus "$CH" --hook pictures --seed pictures --body "#3A00C0,#A000E8,#60B8FF,#8AD8BA" \
    --ornaments "#F5D76E,#FF8AD8,#60B8FF,#E8007A,#8AD8BA,#FFFFFF"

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
python scripts/replace_shaders.py "$SEQ" --rows "AA Mega Super Tree" --story "$STORY" --sections "$SECTIONS" --seed pictures \
    --avoid galaxy,pinwheel,curtain,spirals,spirals_fast,liquid,lines,circles,ripple,snowwash,snowstorm \
    --extra "intro=spirograph,tendril;verse=spirograph,butterfly;pre=tendril,butterfly;chorus=fireworks,butterfly;peak=fireworks;outro=spirograph"
python scripts/copy_rows.py "$SEQ" "AA Mega Super Tree=>AA Mega Tree"
poy_cosmos() {   # 3:21-3:32: slow Black Cherry Cosmos in the song's colours, not the flashing Butterfly (user 2026-12-21)  LeadIn 440 = the bright part of its cycle
    python scripts/add_masked_shader.py "$SEQ" --models "$1" --span 200.92-212.325 --color "$2" --fade 0.6 \
        --shader "$T/Shaders/Black Cherry Cosmos.fs" --settings "$COSMOS"; }
COSMOS="E_SLIDER_SHADERXYZZY_mouseX=0,E_SLIDER_SHADERXYZZY_mouseY=0,E_SLIDER_Shader_Speed=60,E_TEXTCTRL_Shader_LeadIn=440,E_TEXTCTRL_Shader_Offset_X=0,E_TEXTCTRL_Shader_Offset_Y=0,E_TEXTCTRL_Shader_Zoom=0"
ms poy_tree.py "AA Mega Super Tree" 32x75 --overlay
ms poy_tree.py "AA Mega Tree" 28x50 --overlay
poy_cosmos "AA Mega Super Tree" "#A000E8,#FF8AD8,#60B8FF"
poy_cosmos "AA Mega Tree" "#60B8FF,#A000E8,#FF8AD8"

step "scenes on the matrices"
python scripts/fit_video_crop.py "$SEQ" --model "Matrix Garage Left" | tail -n 1
ms poy_garage.py "Matrix Garage Right" 66x44
ms poy_boards.py "Matrix - 2R" 48x32
ms poy_boards.py "Matrix - 1L" 48x32 --overlay
ms poy_boards.py "Window Frame-Upper-1 Matrix" 13x27
ms poy_boards.py "Window Frame-Upper-3 Matrix" 17x27
ms poy_boards.py "Matrix Seeds" 28x41
ms poy_boards.py "Matrix-mini-left,Matrix-mini-right" ""
ms poy_boards.py "Matrix - ColL,Matrix - ColR" "" --layout "$T/xlights_rgbeffects.xml"

step props
ms poy_props.py "Mega Super Star" 30x30
ms poy_props.py "Mega Star" 30x30
ms poy_props.py "Group - Pixel Tree Stars" 10x10
for m in "Lg Star - 01" "Lg Star - 02" "Md Star - 01" "Md Star - 02"; do ms poy_props.py "$m" 10x10; done
ms poy_props.py "Group - Pixie Poles" 6x50
ms poy_props.py "Group - Pixie Spheres" 10x5
ms poy_props.py "Group - Candy Canes" 51x100
ms poy_props.py "Group - Presents" 11x11
ms poy_props.py "Group - PixStakes" 10x10
for m in "Md 360 Mini Tree Coro - 01L" "Md 360 Mini Tree Coro - 02R"; do ms poy_props.py "$m" 10x10; done
for m in "Lg 360 Mini Tree Coro - 01L" "Lg 360 Mini Tree Coro - 02R"; do ms poy_props.py "$m" 10x17; done
python scripts/add_icicle_looks.py "$SEQ" --plan "0-22.8=twinkle;22.8-56.5=drip;56.5-78.8=garlands;78.8-101.4=sparkle;101.4-112.5=chase;112.5-134.4=drip2;134.4-156.9=twinkle;156.9-179.3=comets;179.3-190.4=sparkle;190.4-212=marquee;212-224.51=twinkle;224.51-245.85=fireworks" | tail -n 1

step "house: flat trees, poles, arches, outline, cubes"
python scripts/replace_vu.py "$SEQ" --rows "Group - Flat Trees" "Group - Pixel Tree" "Group - Column Matrices" \
    --style flat stakes columns
python scripts/pair_flat_trees.py "$SEQ"
python scripts/add_pole_flakes.py "$SEQ" --chorus "$CH" --seed pictures
python scripts/add_triple_arches.py "$SEQ" --chorus "$CH"
python scripts/vary_chases.py "$SEQ"
python scripts/add_house_hv.py "$SEQ" --chorus "$CH" --story "$STORY" --seed pictures
python scripts/cube_letters.py "$SEQ" --word SNAP --prefix pictures --spans "0-212" \
    --colours "#F5D76E,#FF8AD8,#60B8FF,#FFFFFF"
python scripts/cube_letters.py "$SEQ" --word 2027 --add --spans "0-0" \
    --times "$(cd $SC && python -c "import poy_common as C; from matrix_scenes import Cues; c = Cues.from_xsq('$SEQ'); print(','.join(f'{t:.3f}' for t in [C.MIDNIGHT] + c.bars_in(C.MIDNIGHT + 0.5, C.END - 1.5)))")" \
    --colours "#F5D76E,#FFFFFF,#FF8AD8,#60B8FF"

# "pictures of YOU <heart>": SNAP gives way on the sung 'you'; a beating heart on the spinners on every sung 'heart' (user 2026-12-21)
python scripts/cube_letters.py "$SEQ" --word "YOU@" --add --edge --hold 1.8 --spans "0-0" \
    --times "27.48;38.60;179.03;194.20;212.05" --colours "#F5D76E,#FF8AD8,#60B8FF,#FFFFFF"
python $SC/poy_canes.py "$SEQ" --layout "$T/xlights_rgbeffects.xml"
SPIN="SS Spinner L,SS Spinner M,SS Spinner R"
python scripts/spinner_masks.py "$SEQ" --layout "$T/xlights_rgbeffects.xml" --moment "63.6-66.05:heart:$SPIN:beat" \
    --moment "120.6-123.05:heart:$SPIN:beat" --moment "165.15-167.6:heart:$SPIN:beat" --moment "198.5-200.95:heart:$SPIN:beat"

step "whole house + moving heads"
python scripts/add_end_fade.py "$SEQ" --secs 1.5
ms poy_props.py "99 Whole House w Matrix (last group)" 1000x400 --overlay
python scripts/mh_pops.py "$SEQ" --pops "101.12:wave:2.5:iceblue,156.90:open:3:white,190.08:scissor:2.5:yellow,216.34/217.37/218.41/219.45/220.50/221.46/222.42/223.47:count:8.1:orange,224.51:search:5:white+iceblue,240.65:peak:4:yellow"
python scripts/blank_repeated_words.py "$SEQ" --model TV-Right
python $SC/poy_tv.py "$SEQ"
python $SC/poy_sketch.py "$SEQ"
python scripts/set_author.py "$SEQ"
python scripts/fit_story_pictures.py "$SEQ" | tail -n 4
python scripts/add_end_fade.py "$SEQ" --secs 1.5 --also "Bulb Red" "Bulb Green" "Bulb Blue" "Nellis Gnome"
step check
python scripts/check_xsq_refs.py "$SEQ"
rm -rf "$TMP"
step done

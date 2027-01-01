#!/usr/bin/env bash
# Aerosmith 'Dream On' (audio-only upload, no music video): ShowFolderAI base build -> ShowFolder3D, the whole chain
# (re-runnable). v4: THE FIVE-PIECE 8-BIT BAND (dream_band.py) IN A
# PSYCHEDELIC DREAM, the drummer on the record's own drum hits (SongWork/Aerosmith-Dream-On/drums.json): both garage doors (dream_garage.py), the boards and
# windows (dream_boards.py), the mega trees (dream_tree.py), prop moves (dream_props.py). Black-outs before the big drops.
# Male lead: the drawn DreamSinger on Matrix - 1L, Nellis Gnome, Bulb Blue; the other bulbs join in the choruses.
set -euo pipefail
cd "$(dirname "$0")/../../.."
export PYTHONPATH=src PYTHONIOENCODING=utf-8
T=E:/2023/ShowFolder3D
NAME="Aerosmith - Dream On (2026)"
SEQ="$T/$NAME.xsq"
AI=F:/ShowFolderAI/Aerosmith-Dream-On.xsq
STORY=F:/ShowFolderAI/Aerosmith-Dream-On.story.json
SECTIONS=F:/ShowFolderAI/Aerosmith-Dream-On.sections.json
SC=scripts/stories/scenes
FACE=DreamSinger
CH=$(cd $SC && python -c "import dream_common as C; print(C.CH)")
STAMP=$(date +%Y%m%d%H%M%S)
TMP=$(mktemp -d)
ms() { f=$1; m=$2; z=$3; shift 3; python scripts/matrix_scenes.py "$SC/$f" "$SEQ" --model "$m" ${z:+--size $z} "$@" --out "$SEQ" | grep -v "^ *stage" | head -n 4; }
step() { echo "== $(date +%T) $*"; }

[ -f "$SEQ" ] && mv "$SEQ" "$SEQ.old$STAMP"
[ -f "$T/Audio/$NAME.mp3" ] && mv "$T/Audio/$NAME.mp3" "$T/Audio/$NAME.mp3.old$STAMP"

step map
python scripts/map_sequence.py "$AI" "$T" --name "$NAME" --map scripts/maps_ai_to_production.json \
    --face-def "ChromaBulb Face" --os-font-text "TV-Right=150" | tail -n 5
python scripts/trim_sequence.py "$SEQ" --end 262          # the last chord is out by 261, the file runs to 265.8
python scripts/copy_rows.py "$SEQ" "Mega Super Star=>Mega Star" "Group - Flat Trees=>Group - Column Matrices" \
    "Group - Flat Trees=>Group - Pixel Tree" "Eaves - Icicles=>Group - Pixie Poles"

step faces
F="$T/Faces/$FACE"
[ -f "$F/${FACE}_AI_EO.png" ] || python scripts/ghibli_face.py "$F" --name $FACE --size 48x32 --look dreamer
cp "$T/xlights_rgbeffects.xml" "$TMP/"                    # xLights may have the show open: the def goes in the sequence
python scripts/add_face_def.py "$TMP" --images "$F" --name $FACE --models "Matrix - 1L"
ALL="Lyrics - Singing Tree Female"                        # cues.json: only the choruses and the title waves
python scripts/set_faces.py "$SEQ" --face "Matrix - 1L=$FACE:Auto:Lyrics" \
    --face "Nellis Gnome=Nellis Gnome w eye usage:Open:Lyrics:Static" \
    --palette "Nellis Gnome=#C46740,#FFFFFF,#FFFFFF,#FFFFFF,#008080" \
    --face "Bulb Blue=ChromaBulb Face:Auto:Lyrics" --face "Bulb Yellow=ChromaBulb Face:Auto:$ALL" \
    --face "Bulb Red=ChromaBulb Face:Auto:$ALL" --face "Bulb Green=ChromaBulb Face:Auto:$ALL" \
    --palette "Bulb Red=#FFFFFF,#FFFFFF,#F235EC,#F5FF66" --palette "Bulb Green=#FFFFFF,#FFFFFF,#88FF4D,#E226FF" \
    --palette "Bulb Blue=#FFFFFF,#FFFFFF,#6A59FF,#38FFEB" --palette "Bulb Yellow=#FFFFFF,#FFFFFF,#F5FF66,#D94800"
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
python scripts/gnome_colors.py "$SEQ" --model "Nellis Gnome" --sing-track Lyrics --sing-gap 2.0 --brims "Hi Brim,Lo Brim" \
    --parts "0-123.8=hat:#E226FF,Hi Brim:#E226FF,Lo Brim:#E226FF,body:#6A59FF,beard:#FFFFFF,feet:#D94800,nose:#F0A080;123.8-181.5=hat:#D94800,Hi Brim:#D94800,Lo Brim:#D94800,body:#F235EC,beard:#FFFFFF,feet:#6A59FF,nose:#F0A080;181.5-262=hat:#F235EC,Hi Brim:#F235EC,Lo Brim:#F235EC,body:#00B4A0,beard:#FFFFFF,feet:#D94800,nose:#F0A080"

step "spinners, flakes, ornaments, spiral trees"
python scripts/add_spinners_flakes.py "$SEQ" --chorus "$CH" --seed dream
python scripts/add_ornaments.py "$SEQ" --chorus "$CH"
python scripts/add_spinner_submodels.py "$SEQ" --chorus "$CH" --seed dream
python scripts/add_flake_submodels.py "$SEQ" --chorus "$CH" --seed dream
python scripts/add_nsr_trees.py "$SEQ" --chorus "$CH" --hook dream --seed dream --body "#6A59FF,#E226FF,#00B4A0,#D94800" \
    --ornaments "#F235EC,#F5FF66,#38FFEB,#88FF4D,#D94800,#6A59FF"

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
python scripts/replace_shaders.py "$SEQ" --rows "AA Mega Super Tree" --story "$STORY" --sections "$SECTIONS" --seed dream \
    --avoid galaxy,pinwheel,curtain,spirals,spirals_fast \
    --extra "verse=liquid,lines;pre=ripple,lines;chorus=circles,ripple;intro=liquid,lines;outro=garlands" --shaders "verse=Wisps"
python scripts/copy_rows.py "$SEQ" "AA Mega Super Tree=>AA Mega Tree"
ms dream_tree.py "AA Mega Super Tree" 32x75 --overlay
ms dream_tree.py "AA Mega Tree" 28x50 --overlay

step "scenes on the matrices"
ms dream_garage.py "Matrix Garage Left" 48x27
ms dream_garage.py "Matrix Garage Right" 66x44
ms dream_boards.py "Matrix - 2R" 48x32
ms dream_boards.py "Matrix - 1L" 48x32 --overlay
ms dream_boards.py "Window Frame-Upper-1 Matrix" 13x27
ms dream_boards.py "Window Frame-Upper-3 Matrix" 17x27
ms dream_boards.py "Matrix Seeds" 28x41
ms dream_boards.py "Matrix-mini-left,Matrix-mini-right" ""
ms dream_boards.py "Matrix - ColL,Matrix - ColR" "" --layout "$T/xlights_rgbeffects.xml"

step props
ms dream_props.py "Mega Super Star" 30x30
ms dream_props.py "Mega Star" 30x30
ms dream_props.py "Group - Pixel Tree Stars" 10x10
for m in "Lg Star - 01" "Lg Star - 02" "Md Star - 01" "Md Star - 02"; do ms dream_props.py "$m" 10x10; done
ms dream_props.py "Group - Pixie Poles" 6x50
ms dream_props.py "Group - Pixie Spheres" 10x5
ms dream_props.py "Group - Candy Canes" 51x100
ms dream_props.py "Group - Presents" 11x11
ms dream_props.py "Group - PixStakes" 10x10
for m in "Md 360 Mini Tree Coro - 01L" "Md 360 Mini Tree Coro - 02R"; do ms dream_props.py "$m" 10x10; done
for m in "Lg 360 Mini Tree Coro - 01L" "Lg 360 Mini Tree Coro - 02R"; do ms dream_props.py "$m" 10x17; done
python scripts/add_icicle_looks.py "$SEQ" --plan "0-37.7=twinkle;37.7-73=drip;73-86.6=garlands;86.6-99.07=twinkle;99.07-117.9=comets;117.9-123.86=drip2;123.86-142.04=fireworks;142.04-163.4=sparkle;163.4-181.52=comets;181.52-193.42=marquee;193.42-205.11=comets;205.11-222.78=drip2;222.78-252.15=fireworks;252.15-262=twinkle" | tail -n 1

step "house: flat trees, poles, arches, outline"
python scripts/replace_vu.py "$SEQ" --rows "Group - Flat Trees" "Group - Pixel Tree" "Group - Column Matrices" \
    --style flat stakes columns
python scripts/pair_flat_trees.py "$SEQ"
python scripts/add_pole_flakes.py "$SEQ" --chorus "$CH" --seed dream
python scripts/add_triple_arches.py "$SEQ" --chorus "$CH"
python scripts/vary_chases.py "$SEQ"
python scripts/add_house_hv.py "$SEQ" --chorus "$CH" --story "$STORY" --seed dream
python scripts/cube_letters.py "$SEQ" --word SING --prefix sing --spans "123.8-136.5;163.4-177;222.8-247" \
    --colours "#F5FF66,#F235EC,#38FFEB,#88FF4D"
python scripts/cube_drums.py "$SEQ" --hits F:/ShowFolderAI/SongWork/Aerosmith-Dream-On/drums.json --span 68.2-86.6 --crash 71.4

step "v3: brighter drops, calmer verses, sign in the blackouts"
python $SC/dream_lift.py "$SEQ"

step "whole house + moving heads"
python scripts/add_end_fade.py "$SEQ" --secs 1.5
ms dream_props.py "99 Whole House w Matrix (last group)" 1000x400 --overlay
python scripts/mh_pops.py "$SEQ" --beat 0.377 --pops "123.86:burst:2,163.40:scissor:2.4:iceblue,205.11:open:2.5:yellow,216.5:peak:5.2:orange+white,222.78:cross:2.5,234.49:trade:2.4:iceblue+yellow,252.15:close:4"
python scripts/blank_repeated_words.py "$SEQ" --model TV-Right
python scripts/set_author.py "$SEQ"
python scripts/fit_story_pictures.py "$SEQ" | tail -n 4
python scripts/add_end_fade.py "$SEQ" --secs 1.5 --also "Bulb Red" "Bulb Green" "Bulb Blue" "Bulb Yellow" "Nellis Gnome"
step "projection preview (wall + lower roof)"
python $SC/projection_models.py sequence "$SEQ" "Projection/For FPP/Aerosmith - Dream On (2026).mp4"
step check
python scripts/check_xsq_refs.py "$SEQ"
rm -rf "$TMP"
step done

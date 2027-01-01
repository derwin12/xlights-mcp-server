#!/usr/bin/env bash
# Alex Warren 'Ordinary' (official video): ShowFolderAI base build -> ShowFolder3D, the whole chain (re-runnable).
# AN ORDINARY DAY TURNS INTO STAINED GLASS: the video on the left garage door, the story on the right (ord_garage.py), the
# boards and windows (ord_boards.py), the mega trees (ord_tree.py), prop moves (ord_props.py).
# The face is on the RIGHT matrix this time, the sculptor on 1L (user 2026-12-23: "change it up some").
# Male solo: the drawn OrdinaryAlex (ghibli_face.py --look warren2red) on Matrix - 2R, Nellis Gnome, Bulb Blue; Red and
# Green join in the choruses; Bulb Yellow (the female voice) stays dark.
set -euo pipefail
cd "$(dirname "$0")/../../.."
export PYTHONPATH=src PYTHONIOENCODING=utf-8
T=E:/2023/ShowFolder3D
NAME="Alex Warren - Ordinary (2026)"
SEQ="$T/$NAME.xsq"
AI=F:/ShowFolderAI/Alex-Warren-Ordinary.xsq
STORY=F:/ShowFolderAI/Alex-Warren-Ordinary.story.json
SECTIONS=F:/ShowFolderAI/Alex-Warren-Ordinary.sections.json
SC=scripts/stories/scenes
FACE=OrdinaryAlex
CH=$(cd $SC && python -c "import ord_common as C; print(C.CH)")
END=$(cd $SC && python -c "import ord_common as C; print(C.END)")
STAMP=$(date +%Y%m%d%H%M%S)
TMP=$(mktemp -d)
ms() { f=$1; m=$2; z=$3; shift 3; python scripts/matrix_scenes.py "$SC/$f" "$SEQ" --model "$m" ${z:+--size $z} "$@" --out "$SEQ" | grep -v "^ *stage" | head -n 4; }
step() { echo "== $(date +%T) $*"; }

# the YouTube file is a fragmented mp4 (xLights showed its first 5 s solid blue): Videos/Alex-Warren-Ordinary.mp4 is the
# same picture data re-wrapped with ffmpeg -c copy -movflags +faststart, never re-encoded
[ -f "$SEQ" ] && mv "$SEQ" "$SEQ.old$STAMP"
[ -f "$T/Audio/$NAME.mp3" ] && mv "$T/Audio/$NAME.mp3" "$T/Audio/$NAME.mp3.old$STAMP"

step map
python scripts/map_sequence.py "$AI" "$T" --name "$NAME" --map scripts/maps_ai_to_production.json \
    --face-def "ChromaBulb Face" --video-nocrop --os-font-text "TV-Right=150" | tail -n 3
python scripts/trim_sequence.py "$SEQ" --end "$END"          # silence from 183.7, the file runs to 187
python scripts/copy_rows.py "$SEQ" "Mega Super Star=>Mega Star" "Group - Flat Trees=>Group - Column Matrices" \
    "Group - Flat Trees=>Group - Pixel Tree" "Eaves - Icicles=>Group - Pixie Poles"

step faces
F="$T/Faces/$FACE"
[ -f "$F/${FACE}_AI_EO.png" ] || python scripts/ghibli_face.py "$F" --name $FACE --size 48x32 --look warren2red
cp "$T/xlights_rgbeffects.xml" "$TMP/"                    # xLights may have the show open: the def goes in the sequence
python scripts/add_face_def.py "$TMP" --images "$F" --name $FACE --models "Matrix - 2R"
python scripts/set_faces.py "$SEQ" --face "Matrix - 2R=$FACE:Auto:Lyrics" \
    --face "Nellis Gnome=Nellis Gnome w eye usage:Open:Lyrics:Static" \
    --palette "Nellis Gnome=#C46740,#FFFFFF,#FFFFFF,#FFFFFF,#008080" \
    --face "Bulb Blue=ChromaBulb Face:Auto:Lyrics" \
    --face "Bulb Red=ChromaBulb Face:Auto:Lyrics" --face "Bulb Green=ChromaBulb Face:Auto:Lyrics" \
    --spans "Bulb Red=$CH" --spans "Bulb Green=$CH" \
    --palette "Bulb Red=#FFFFFF,#FFFFFF,#FF5E6C,#FFB020" --palette "Bulb Green=#FFFFFF,#FFFFFF,#2FB8B0,#FFF0C8" \
    --palette "Bulb Blue=#FFFFFF,#FFFFFF,#7C8CFF,#FFB020"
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
python scripts/embed_faces.py "$SEQ" --face $FACE --layout "$TMP/xlights_rgbeffects.xml" --model "Matrix - 2R"
python scripts/face_backgrounds.py "$SEQ" --bg "Matrix - 2R=#0C2A3C,#2A0E30:#8A6018,#5A62A8"
python scripts/gnome_colors.py "$SEQ" --model "Nellis Gnome" --sing-track Lyrics --sing-gap 2.0 --brims "Hi Brim,Lo Brim" \
    --parts "0-69=hat:#2FB8B0,Hi Brim:#2FB8B0,Lo Brim:#2FB8B0,body:#FFF0C8,beard:#C07840,feet:#8C1C4A,nose:#F0A080;69-145.4=hat:#7C8CFF,Hi Brim:#7C8CFF,Lo Brim:#7C8CFF,body:#FFB020,beard:#C07840,feet:#1F5F8C,nose:#F0A080;145.4-184=hat:#FFB020,Hi Brim:#FFB020,Lo Brim:#FFB020,body:#FF5E6C,beard:#C07840,feet:#8C1C4A,nose:#F0A080"

step "spinners, flakes, ornaments, spiral trees"
python scripts/add_spinners_flakes.py "$SEQ" --chorus "$CH" --seed ordinary
python scripts/add_ornaments.py "$SEQ" --chorus "$CH"
python scripts/add_spinner_submodels.py "$SEQ" --chorus "$CH" --seed ordinary
python scripts/add_flake_submodels.py "$SEQ" --chorus "$CH" --seed ordinary
python scripts/add_nsr_trees.py "$SEQ" --chorus "$CH" --hook ordinary --seed ordinary --body "#2FB8B0,#7C8CFF,#1F5F8C,#FF5E6C" \
    --ornaments "#FFB020,#FF5E6C,#FFF0C8,#7C8CFF,#2FB8B0,#FFB020"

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
python scripts/replace_shaders.py "$SEQ" --rows "AA Mega Super Tree" --story "$STORY" --sections "$SECTIONS" --seed ordinary \
    --avoid galaxy,pinwheel,curtain,spirals,spirals_fast,snowwash,snowstorm,circles,fireworks \
    --extra "intro=spirograph,tendril;verse=tendril,spirograph;pre=butterfly;chorus=butterfly,garlands;peak=butterfly,garlands;outro=spirograph"
python scripts/copy_rows.py "$SEQ" "AA Mega Super Tree=>AA Mega Tree"
ms ord_tree.py "AA Mega Super Tree" 32x75 --overlay
ms ord_tree.py "AA Mega Tree" 28x50 --overlay

step "scenes on the matrices"
python scripts/fit_video_crop.py "$SEQ" --model "Matrix Garage Left" | tail -n 1
ms ord_garage.py "Matrix Garage Right" 66x44
ms ord_boards.py "Matrix - 1L" 48x32
ms ord_boards.py "Matrix - 2R" 48x32 --overlay
ms ord_boards.py "Window Frame-Upper-1 Matrix" 13x27
ms ord_boards.py "Window Frame-Upper-3 Matrix" 17x27
ms ord_boards.py "Matrix Seeds" 28x41
ms ord_boards.py "Matrix-mini-left,Matrix-mini-right" ""
ms ord_boards.py "Matrix - ColL,Matrix - ColR" "" --layout "$T/xlights_rgbeffects.xml"

step props
ms ord_props.py "Mega Super Star" 30x30
ms ord_props.py "Mega Star" 30x30
ms ord_props.py "Group - Pixel Tree Stars" 10x10
for m in "Lg Star - 01" "Lg Star - 02" "Md Star - 01" "Md Star - 02"; do ms ord_props.py "$m" 10x10; done
ms ord_props.py "Group - Pixie Poles" 6x50
for n in 1 2 3 4 5 6; do ms ord_props.py "Pixie Pole $n" 4x25; done      # the intro riff, a pole per note
ms ord_props.py "Group - Pixie Spheres" 10x5
ms ord_props.py "Group - Candy Canes" 51x100
ms ord_props.py "Group - Presents" 11x11
ms ord_props.py "Group - PixStakes" 10x10
for m in "Md 360 Mini Tree Coro - 01L" "Md 360 Mini Tree Coro - 02R"; do ms ord_props.py "$m" 10x10; done
for m in "Lg 360 Mini Tree Coro - 01L" "Lg 360 Mini Tree Coro - 02R"; do ms ord_props.py "$m" 10x17; done
python scripts/add_icicle_looks.py "$SEQ" --plan "0-8=twinkle;8-26.31=drip;26.31-34.88=grow;34.88-52.01=shock;52.01-69.17=curtain;69.17-94.88=fall;94.88-112.04=expand;112.04-129.17=candy;129.17-145.25=comets;145.25-165.6=twinkle;165.6-180.58=curtain;180.58-184=twinkle" \
    --colours "#FF5E6C,#FFB020,#7C8CFF" | tail -n 1

step "house: flat trees, poles, arches, outline, cubes"
python scripts/replace_vu.py "$SEQ" --rows "Group - Flat Trees" "Group - Pixel Tree" "Group - Column Matrices" \
    --style flat stakes columns
python scripts/pair_flat_trees.py "$SEQ"
python scripts/add_pole_flakes.py "$SEQ" --chorus "$CH" --seed ordinary
python scripts/add_triple_arches.py "$SEQ" --chorus "$CH"
python scripts/vary_chases.py "$SEQ"
python scripts/add_house_hv.py "$SEQ" --chorus "$CH" --story "$STORY" --seed ordinary
python scripts/cube_letters.py "$SEQ" --word DUST --prefix dust --spans "$CH" --edge --hold 1.6 \
    --colours "#FFB020,#FFF0C8,#FF5E6C,#7C8CFF"

step "brighter choruses"
python $SC/ord_lift.py "$SEQ"
python $SC/ord_hush.py "$SEQ"                                # no dark orange at 2:30, candles in their own colours

step "whole house + moving heads"
python scripts/add_end_fade.py "$SEQ" --secs 1
ms ord_props.py "99 Whole House w Matrix (last group)" 1000x400 --overlay
python scripts/mh_pops.py "$SEQ" --beat 0.536 --pops "$(cd $SC && python ord_pops.py "$SEQ")"
python scripts/blank_repeated_words.py "$SEQ" --model TV-Right
python scripts/set_author.py "$SEQ"
python scripts/fit_story_pictures.py "$SEQ" | tail -n 4
python scripts/add_end_fade.py "$SEQ" --secs 1 --also "Bulb Red" "Bulb Green" "Bulb Blue" "Nellis Gnome"
step check
python scripts/check_xsq_refs.py "$SEQ"
rm -rf "$TMP"
step done

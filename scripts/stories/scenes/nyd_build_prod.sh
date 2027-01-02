#!/usr/bin/env bash
# U2 'New Year's Day' (2026): ShowFolderAI base build -> ShowFolder3D, the whole chain (re-runnable).
# THE YEARS RUN HOME TO 2027: a year counter from 1983 to 2027, midnight round the world, the first sunrise. The official video is
# on the left garage door, the story on the right (nyd_garage.py), boards and windows nyd_boards.py, mega trees nyd_tree.py, props nyd_props.py.
# Male solo: drawn VioletShades (ghibli_face.py --look violetshades) on Matrix - 1L, Nellis Gnome, Bulb Blue; Red / Green join in the choruses.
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
NAME="U2 - New Years Day (2026)"
SEQ="$T/$NAME.xsq"
A="$AID/U2-New-Years-Day"; W="$WK/U2-New-Years-Day"
STORY="$A.story.json"; SECTIONS="$A.sections.json"
SC=scripts/stories/scenes
FACE=VioletShades
CH=$(cd $SC && python -c "import nyd_common as C; print(C.CH)")
STAMP=$(date +%Y%m%d%H%M%S)
TMP=$(mktemp -d)
ms() { f=$1; m=$2; z=$3; shift 3; python scripts/matrix_scenes.py "$SC/$f" "$SEQ" --model "$m" ${z:+--size $z} "$@" --out "$SEQ" > "$TMP/ms.log" 2>&1 || { cat "$TMP/ms.log"; exit 1; }; grep -v "^ *stage" "$TMP/ms.log" | cut -c1-200 | sed -n 1,4p; }
step() { echo "== $(date +%T) $*"; }

# nyd_build_prod.sh prod = keep the base build, redo the production part only
if [ "${1:-}" != prod ]; then
step base
python $SC/nyd_base.py
rm -f "$A.xsq.bak"
python scripts/song_to_singing_props.py --audio "$A.mp3" --wav16k "$W/song16k.wav" --words "$W/fixed.json" --show "$AID" \
    --out "$A.xsq" --title "New Year's Day" --artist "U2" --cues "$W/cues.json" | tail -n 2
python scripts/enhance_layout.py "$A.xsq" --mp3 "$A.mp3" --artist "U2" --palettes "$STORY" --sections "$SECTIONS" \
    --beats "$W/beats.json" --no-heads --video Videos/U2-New-Years-Day.mp4 --video-model "Matrix 2" | tail -n 5
fi

[ -f "$SEQ" ] && mv "$SEQ" "$SEQ.old$STAMP"
[ -f "$T/Audio/$NAME.mp3" ] && mv "$T/Audio/$NAME.mp3" "$T/Audio/$NAME.mp3.old$STAMP"

step map
python scripts/map_sequence.py "$A.xsq" "$T" --name "$NAME" --map scripts/maps_ai_to_production.json --face-def "ChromaBulb Face" --video-nocrop \
    --os-font-text "TV-Right=150" | tail -n 3
python scripts/trim_sequence.py "$SEQ" --end 252 --fade 1.5 | tail -n 1      # the record has faded out by 252
python scripts/copy_rows.py "$SEQ" "Mega Super Star=>Mega Star" "Group - Flat Trees=>Group - Column Matrices" \
    "Group - Flat Trees=>Group - Pixel Tree" "Eaves - Icicles=>Group - Pixie Poles"

step faces
F="$T/Faces/$FACE"
[ -f "$F/${FACE}_AI_EO.png" ] || python scripts/ghibli_face.py "$F" --name $FACE --size 48x32 --look violetshades
cp "$T/xlights_rgbeffects.xml" "$TMP/"                    # xLights may have the show open: the def goes in the sequence only
python scripts/add_face_def.py "$TMP" --images "$F" --name $FACE --models "Matrix - 1L"
python scripts/set_faces.py "$SEQ" --face "Matrix - 1L=$FACE:Auto:Lyrics" \
    --face "Nellis Gnome=Nellis Gnome w eye usage:Open:Lyrics:Static" --palette "Nellis Gnome=#C46740,#FFFFFF,#FFFFFF,#FFFFFF,#008080" \
    --face "Bulb Blue=ChromaBulb Face:Auto:Lyrics" --face "Bulb Red=ChromaBulb Face:Auto:Lyrics" --face "Bulb Green=ChromaBulb Face:Auto:Lyrics" \
    --spans "Bulb Red=$CH" --spans "Bulb Green=$CH" \
    --palette "Bulb Red=#FFFFFF,#FFFFFF,#E8122C,#FFB81E" --palette "Bulb Green=#FFFFFF,#FFFFFF,#00C8AA,#FFB81E" \
    --palette "Bulb Blue=#FFFFFF,#FFFFFF,#803CEB,#96CDFF"
python - "$SEQ" <<'PY'
import re, sys, xml.etree.ElementTree as ET
p = sys.argv[1]; tree = ET.parse(p); r = tree.getroot(); db = r.find("EffectDB"); n = d = 0
for el in r.find("ElementEffects"):
    if el.get("name") == "Bulb Yellow":                   # one male singer: the female bulb stays dark
        for L in el.findall("EffectLayer"):
            for e in list(L):
                L.remove(e); d += 1
    if el.get("name") in ("Bulb Red", "Bulb Green", "Bulb Blue", "Matrix - 1L"):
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
print(f"faces only while singing: {n} effects, {d} removed from Bulb Yellow")
PY
python scripts/embed_faces.py "$SEQ" --face $FACE --layout "$TMP/xlights_rgbeffects.xml" --model "Matrix - 1L"
python scripts/face_backgrounds.py "$SEQ" --bg "Matrix - 1L=#0A1C60,#0A4A58:#5A38A8,#5A7AA8"
python scripts/gnome_colors.py "$SEQ" --model "Nellis Gnome" --sing-track Lyrics --sing-gap 2.0 --brims "Hi Brim,Lo Brim" \
    --parts "0-95.13=hat:#00C8AA,Hi Brim:#00C8AA,Lo Brim:#00C8AA,body:#803CEB,beard:#FFFFFF,feet:#96CDFF,nose:#F0A080;95.13-152.83=hat:#E8122C,Hi Brim:#E8122C,Lo Brim:#E8122C,body:#FFFFFF,beard:#FFFFFF,feet:#FFB81E,nose:#F0A080;152.83-252=hat:#FFB81E,Hi Brim:#FFB81E,Lo Brim:#FFB81E,body:#803CEB,beard:#FFFFFF,feet:#E8122C,nose:#F0A080"

step "spinners, flakes, ornaments, spiral trees"
python scripts/add_spinners_flakes.py "$SEQ" --chorus "$CH" --seed newyear | tail -n 1
python scripts/add_ornaments.py "$SEQ" --chorus "$CH" | tail -n 1
python scripts/add_spinner_submodels.py "$SEQ" --chorus "$CH" --seed newyear | tail -n 1
python scripts/add_flake_submodels.py "$SEQ" --chorus "$CH" --seed newyear | tail -n 1
python scripts/add_nsr_trees.py "$SEQ" --chorus "$CH" --hook again --seed newyear --body "#00C8AA,#803CEB,#0070A0,#803CEB" \
    --ornaments "#FFB81E,#FFFFFF,#E8122C,#96CDFF,#FF683C,#FFB81E" | tail -n 1

[ -s "$W/drums.json" ] || python scripts/drum_hits.py "$A.mp3" "$W/drums.json" | tail -n 1
[ -s "$W/guitar.json" ] || python $SC/nyd_guitar.py "$A.mp3" "$W/guitar.json"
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
python scripts/replace_shaders.py "$SEQ" --rows "AA Mega Super Tree" --story "$STORY" --sections "$SECTIONS" --seed newyear \
    --avoid tendril,galaxy,pinwheel,curtain,spirals,spirals_fast,snowwash,snowstorm,circles,fireworks,spirograph,ripple \
    --extra "intro=liquid,lines;verse=liquid,lines;chorus=lines;peak=lines;outro=liquid" | tail -n 2
python scripts/copy_rows.py "$SEQ" "AA Mega Super Tree=>AA Mega Tree"
ms nyd_tree.py "AA Mega Super Tree" 32x75 --overlay
ms nyd_tree.py "AA Mega Tree" 28x50 --overlay

step "scenes on the matrices"
ms nyd_garage.py "Matrix Garage Right" 66x44
python scripts/fit_video_crop.py "$SEQ" --model "Matrix Garage Left" | tail -n 1
ms nyd_boards.py "Matrix - 1L" 48x32 --overlay
ms nyd_boards.py "Matrix - 2R" 48x32
ms nyd_boards.py "Window Frame-Upper-1 Matrix" 13x27
ms nyd_boards.py "Window Frame-Upper-3 Matrix" 17x27
ms nyd_boards.py "Matrix Seeds" 28x41
ms nyd_boards.py "Matrix-mini-left,Matrix-mini-right" ""
ms nyd_boards.py "Matrix - ColL,Matrix - ColR" "" --layout "$T/xlights_rgbeffects.xml"

step props
ms nyd_props.py "Mega Super Star" 30x30
ms nyd_props.py "Mega Star" 30x30
ms nyd_props.py "Group - Pixel Tree Stars" 10x10
for m in "Lg Star - 01" "Lg Star - 02" "Md Star - 01" "Md Star - 02"; do ms nyd_props.py "$m" 10x10; done
ms nyd_props.py "Group - Pixie Poles" 6x50
ms nyd_props.py "Group - Pixie Spheres" 10x5
ms nyd_props.py "Group - Candy Canes" 51x100
ms nyd_props.py "Group - Presents" 11x11
ms nyd_props.py "Group - PixStakes" 10x10
for m in "Md 360 Mini Tree Coro - 01L" "Md 360 Mini Tree Coro - 02R"; do ms nyd_props.py "$m" 10x10; done
for m in "Lg 360 Mini Tree Coro - 01L" "Lg 360 Mini Tree Coro - 02R"; do ms nyd_props.py "$m" 10x17; done
python scripts/add_icicle_looks.py "$SEQ" --plan "0-8.64=twinkle;8.64-37.48=drip;37.48-73.49=fall;73.49-95.13=expand;95.13-116.75=curtain;116.75-138.41=shock;138.41-152.83=grow;152.83-156.43=fireworks;156.43-178.05=garlands;178.05-215.92=comets;215.92-244.7=fireworks;244.7-252=sparkle" \
    --colours "#00C8AA,#FFB81E,#803CEB" | tail -n 1

step "house: flat trees, poles, arches, outline, cubes"
python scripts/replace_vu.py "$SEQ" --rows "Group - Flat Trees" "Group - Pixel Tree" "Group - Column Matrices" --style flat stakes columns | tail -n 1
python scripts/pair_flat_trees.py "$SEQ" | tail -n 1
python scripts/add_triple_arches.py "$SEQ" --chorus "$CH" | tail -n 1
for m in "Group - House Outline" "Group - Arches" "Group - Yard Boarders" "Group - Spiral Trees" "Group - Floods" "Group - Flat Trees" \
         "Group - Stars" "Group - Flat Tree Stars" "Wreath-Inner" "Wreath-Outer"; do ms nyd_house.py "$m" 50x10; done
for n in 1 2 3 4 5; do for f in "Sflake 1" "Sflake 2" "Sflake 3" Star; do ms nyd_house.py "Pole $n $f" 10x10; done; done
CUBES=$(cd $SC && python -c "
import sys, nyd_common as C
from pathlib import Path
from matrix_scenes import Cues
c = Cues.from_xsq(Path(sys.argv[1]))
runs = [c.beats_in(C.FLIP - .1, C.P['midnight'][1])] + [c.beats_in(t - .1, min(e, t + 3.6))[::2] for _, _, t, e in C.strikes(c)] + [c.beats_in(C.P['final'][0] - .1, 244.0)[::2]]
print(';'.join(','.join(f'{t:.3f}' for t in r) for r in runs))" "$SEQ")
python scripts/cube_letters.py "$SEQ" --word 2O27 --prefix again --spans "0-1" --times "$CUBES" --edge --hold 0.9 --colours "#FFFFFF,#FFB81E,#00C8AA,#FF683C" | tail -n 1
python $SC/nyd_tv.py "$SEQ"
python $SC/nyd_lift.py "$SEQ"

step "quiet parts: props rest, then join step by step until the first chorus; again after midnight"
FEW="Group - Presents,Group - Triple Arches,SS Spinner *,Ornament *"
MID="$FEW,Group - PixStakes,Spiral X *,ChromaFlake *,Pole *,?? Star - *"
MOST="$MID,!Group - Floods,FlatTree-*,Group - Flat Tree*,Group - Candy Canes,Group - Pixel Tree,Group - Column Matrices,Group - Pixie Spheres,EFlake46,Group - Pixel Tree Stars"
eval "$(cd $SC && python -c "
import nyd_common as C, shlex
kit = 8.64
print('DARK=(' + ' '.join(f'--rest {shlex.quote(f\"0-{min(t, kit)}=\" + \",\".join(\"!\" + p for p in r.split(\",\")))}' for t, r in C.ENTER) + ')')
print('DIMS=(' + ' '.join(f'--rest {shlex.quote(f\"{kit}-{t}={r}\")}' for t, r in C.ENTER if t > kit) + ')')")"
python scripts/rest_props.py "$SEQ" "${DARK[@]}" "${DIMS[@]}" --rest "178.05-215.92=Group - Arches,Group - Spiral Trees,Group - Pixie Poles,Group - PixStakes,?? 360 Mini Tree*" --level 50 --strobes 0
python scripts/rest_props.py "$SEQ" --rest "156.43-167.23=$MOST" --rest "167.23-178.05=$MID" --rest "247.5-252=$FEW,FlatTree-*,Group - Flat Tree*"

step "the opening moves: a wave of light over the yard, then the real drum hits"
python $SC/nyd_drums.py "$SEQ"

step "whole house + moving heads"
python scripts/add_end_fade.py "$SEQ" --smooth --secs 7
ms nyd_props.py "99 Whole House w Matrix (last group)" 1000x400 --overlay
python scripts/mh_pops.py "$SEQ" --beat 0.451 \
    --pops "$(cd $SC && python -c "
import json, sys
b = [t for t, _ in json.load(open(sys.argv[1]))]
print(','.join(f'{min(b, key=lambda x: abs(x - t)):.3f}:{s}' for t, s in ((73.49, 'rise:2.4'), (128.14, 'blast:1.2'), (152.83, 'burst:2.6'), (188.87, 'search:3.4'), (215.92, 'open:2.6'), (230.34, 'scissor:2.6'), (244.70, 'peak:5'))))" "$W/beats.json")" | tail -n 1
python scripts/blank_repeated_words.py "$SEQ" --model TV-Right | tail -n 1
python scripts/set_author.py "$SEQ"
python scripts/fit_story_pictures.py "$SEQ" | tail -n 3
python scripts/add_end_fade.py "$SEQ" --smooth --secs 7 --also "Bulb Red" "Bulb Green" "Bulb Blue" "Nellis Gnome"
step check
python scripts/check_xsq_refs.py "$SEQ"
python scripts/compare_songs.py "$SEQ"
python scripts/find_dark_props.py "$SEQ"
rm -rf "$TMP"
step done

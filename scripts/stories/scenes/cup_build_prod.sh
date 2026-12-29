#!/usr/bin/env bash
# 'Cupid Shuffle' (2026) V2: ShowFolderAI base build (cup_base.sh) -> ShowFolder3D, the whole chain (re-runnable).
# THE WHOLE YARD DOES THE LINE DANCE (cup_dance.py). Music video on the left garage door, the complete story on the right
# (cup_garage.py), boards cup_boards.py, mega trees cup_tree.py, prop moves cup_props.py.
# Male solo: drawn CupidShuffle face (ghibli_face.py --look cupid) on Matrix - 1L, Nellis Gnome, Bulb Blue; the other bulbs join in the
# hooks and refrains.
set -euo pipefail
cd "$(dirname "$0")/../../.."
export PYTHONPATH=src PYTHONIOENCODING=utf-8
T=E:/2023/ShowFolder3D
NAME="Cupid - Cupid Shuffle (2026) V2"
SEQ="$T/$NAME.xsq"
B=F:/ShowFolderAI/Cupid-Cupid-Shuffle-V2
AI=$B.xsq; STORY=$B.story.json; SECTIONS=$B.sections.json
SC=scripts/stories/scenes
FACE=CupidShuffle
CH=$(cd $SC && python -c "import cup_common as C; print(C.CH)")
REFS=$(cd $SC && python -c "import cup_common as C; print(' '.join(map(str, C.REFS)))")
STAMP=$(date +%Y%m%d%H%M%S)
TMP=$(mktemp -d)
ms() { f=$1; m=$2; z=$3; shift 3; python scripts/matrix_scenes.py "$SC/$f" "$SEQ" --model "$m" ${z:+--size $z} "$@" --out "$SEQ" | grep -v "^ *stage" | head -n 4; }
step() { echo "== $(date +%T) $*"; }
calls() { python -c "print(';'.join(f'{float(r) + $1 * .41782:.3f}' for r in '$REFS'.split()))"; }

[ -f "$SEQ" ] && mv "$SEQ" "$SEQ.old$STAMP"
[ -f "$T/Audio/$NAME.mp3" ] && mv "$T/Audio/$NAME.mp3" "$T/Audio/$NAME.mp3.old$STAMP"
# trim_sequence.py cuts from this copy when it exists: a stale one would bring the old audio back
[ -f "$T/Audio/$NAME.untrimmed.mp3" ] && mv "$T/Audio/$NAME.untrimmed.mp3" "$T/Audio/$NAME.untrimmed.mp3.old$STAMP"

step map
python scripts/map_sequence.py "$AI" "$T" --name "$NAME" --map scripts/maps_ai_to_production.json --face-def "ChromaBulb Face" \
    --video-nocrop --os-font-text "TV-Right=150" | tail -n 3
python scripts/trim_sequence.py "$SEQ" --end 225.65 | tail -n 1
python scripts/copy_rows.py "$SEQ" "Mega Super Star=>Mega Star" "Group - Flat Trees=>Group - Column Matrices" \
    "Group - Flat Trees=>Group - Pixel Tree" "Eaves - Icicles=>Group - Pixie Poles"

step faces
F="$T/Faces/$FACE"
[ -f "$F/${FACE}_AI_EO.png" ] || python scripts/ghibli_face.py "$F" --name $FACE --size 48x32 --look cupid
cp "$T/xlights_rgbeffects.xml" "$TMP/"                    # xLights may have the show open: the def goes in the sequence
python scripts/add_face_def.py "$TMP" --images "$F" --name $FACE --models "Matrix - 1L"
python scripts/set_faces.py "$SEQ" --face "Matrix - 1L=$FACE:Auto:Lyrics" \
    --face "Nellis Gnome=Nellis Gnome w eye usage:Open:Lyrics:Static" --palette "Nellis Gnome=#C46740,#FFFFFF,#FFFFFF,#FFFFFF,#008080" \
    --face "Bulb Blue=ChromaBulb Face:Auto:Lyrics" --face "Bulb Red=ChromaBulb Face:Auto:Lyrics" \
    --face "Bulb Green=ChromaBulb Face:Auto:Lyrics" --face "Bulb Yellow=ChromaBulb Face:Auto:Lyrics" \
    --spans "Bulb Red=$CH" --spans "Bulb Green=$CH" --spans "Bulb Yellow=$CH" \
    --palette "Bulb Red=#FFFFFF,#FFFFFF,#EB2C38,#E8AC26" --palette "Bulb Green=#FFFFFF,#FFFFFF,#14BF14,#4164D9" \
    --palette "Bulb Blue=#FFFFFF,#FFFFFF,#4164D9,#DE0096" --palette "Bulb Yellow=#FFFFFF,#FFFFFF,#E8AC26,#8E39BF"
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
python scripts/embed_faces.py "$SEQ" --face $FACE --layout "$TMP/xlights_rgbeffects.xml" --model "Matrix - 1L"
python scripts/face_backgrounds.py "$SEQ" --bg "Matrix - 1L=#101C48,#2C0C40:#7A5A14,#6A2A60"
python scripts/gnome_colors.py "$SEQ" --model "Nellis Gnome" --sing-track Lyrics --sing-gap 2.0 --brims "Hi Brim,Lo Brim" \
    --parts "0-63=hat:#14BF14,Hi Brim:#14BF14,Lo Brim:#14BF14,body:#4164D9,beard:#C07840,feet:#E8AC26,nose:#F0A080;63-116.56=hat:#4164D9,Hi Brim:#4164D9,Lo Brim:#4164D9,body:#EB2C38,beard:#C07840,feet:#E8AC26,nose:#F0A080;116.56-224.6=hat:#8E39BF,Hi Brim:#8E39BF,Lo Brim:#8E39BF,body:#FFFFFF,beard:#C07840,feet:#DE0096,nose:#F0A080"

step "spinners, flakes, ornaments, spiral trees"
python scripts/add_spinners_flakes.py "$SEQ" --chorus "$CH" --seed cupid2 | tail -n 1
python scripts/add_ornaments.py "$SEQ" --chorus "$CH" | tail -n 1
python scripts/add_spinner_submodels.py "$SEQ" --chorus "$CH" --seed cupid2 | tail -n 1
python scripts/add_flake_submodels.py "$SEQ" --chorus "$CH" --seed cupid2 | tail -n 1
python scripts/add_nsr_trees.py "$SEQ" --chorus "$CH" --hook-times "$(echo $REFS | tr ' ' ',')" --seed cupid2 \
    --body "#4164D9,#8E39BF,#E8AC26,#DE0096" --ornaments "#14BF14,#E8AC26,#EB2C38,#4164D9,#DE0096,#FFCDE6" | tail -n 1

step "mega trees: native layers for the verses, then the dancers"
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
python scripts/replace_shaders.py "$SEQ" --rows "AA Mega Super Tree" --story "$STORY" --sections "$SECTIONS" --seed cupid2 \
    --avoid galaxy,pinwheel,curtain,spirals,spirals_fast,snowwash,snowstorm,circles,fireworks,spirograph,tendril,garlands \
    --extra "intro=lines;verse=lines,butterfly;pre=ripple;chorus=lines;peak=lines;outro=ripple" | tail -n 2
python scripts/copy_rows.py "$SEQ" "AA Mega Super Tree=>AA Mega Tree"
ms cup_tree.py "AA Mega Super Tree" 32x75 --overlay
ms cup_tree.py "AA Mega Tree" 28x50 --overlay

step "scenes on the matrices"
python scripts/fit_video_crop.py "$SEQ" --model "Matrix Garage Left" | tail -n 1
ms cup_garage.py "Matrix Garage Right" 66x44
ms cup_boards.py "Matrix - 1L" 48x32 --overlay
ms cup_boards.py "Matrix - 2R" 48x32
ms cup_boards.py "Window Frame-Upper-1 Matrix" 13x27
ms cup_boards.py "Window Frame-Upper-3 Matrix" 17x27
ms cup_boards.py "Matrix Seeds" 28x41
ms cup_boards.py "Matrix-mini-left,Matrix-mini-right" ""
ms cup_boards.py "Matrix - ColL,Matrix - ColR" "" --layout "$T/xlights_rgbeffects.xml"

step props
ms cup_props.py "Mega Super Star" 30x30
ms cup_props.py "Mega Star" 30x30
ms cup_props.py "Group - Pixel Tree Stars" 10x10
for m in "Lg Star - 01" "Lg Star - 02" "Md Star - 01" "Md Star - 02"; do ms cup_props.py "$m" 10x10; done
ms cup_props.py "Group - Pixie Poles" 6x50
ms cup_props.py "Group - Pixie Spheres" 10x5
ms cup_props.py "Group - Candy Canes" 51x100
ms cup_props.py "Group - Presents" 11x11
ms cup_props.py "Group - PixStakes" 10x10
for m in "Md 360 Mini Tree Coro - 01L" "Md 360 Mini Tree Coro - 02R"; do ms cup_props.py "$m" 10x10; done
for m in "Lg 360 Mini Tree Coro - 01L" "Lg 360 Mini Tree Coro - 02R"; do ms cup_props.py "$m" 10x17; done
python scripts/add_icicle_looks.py "$SEQ" --plan "0-16.1=sparkle;16.1-22.98=chase;22.98-36.35=drip2;36.35-63.09=candy;63.09-76.46=comets;76.46-89.83=marquee;89.83-116.56=expand;116.56-129.93=twinkle;129.93-156.68=shock;156.68-183.42=fall;183.42-196.79=garlands;196.79-213.5=fireworks;213.5-224.4=sparkle" \
    --colours "#4164D9,#E8AC26,#DE0096" | tail -n 1

step "house: flat trees, poles, arches, outline, cubes"
python scripts/replace_vu.py "$SEQ" --rows "Group - Flat Trees" "Group - Pixel Tree" "Group - Column Matrices" --style flat stakes columns | tail -n 1
python scripts/pair_flat_trees.py "$SEQ" | tail -n 1
python scripts/add_pole_flakes.py "$SEQ" --chorus "$CH" --seed cupid2 | tail -n 1
python scripts/add_triple_arches.py "$SEQ" --chorus "$CH" | tail -n 1
python scripts/vary_chases.py "$SEQ" | tail -n 1
python scripts/add_house_hv.py "$SEQ" --chorus "$CH" --story "$STORY" --seed cupid2 | tail -n 1
CUBE=(--spans "$CH" --edge --hold 3.0)                       # the call on the cubes: arrows, LEFT, KICK, WALK
python scripts/cube_letters.py "$SEQ" --word "}}}}" --times "$(calls 0)" "${CUBE[@]}" --colours "#14BF14,#E8AC26" | tail -n 1
python scripts/cube_letters.py "$SEQ" --word LEFT --times "$(calls 8)" "${CUBE[@]}" --colours "#4164D9,#FFFFFF" --add --keep | tail -n 1
python scripts/cube_letters.py "$SEQ" --word KICK --times "$(calls 16)" "${CUBE[@]}" --colours "#EB2C38,#FFFFFF" --add --keep | tail -n 1
python scripts/cube_letters.py "$SEQ" --word WALK --times "$(calls 24)" "${CUBE[@]}" --colours "#EB2C38,#FFFFFF" --add --keep | tail -n 1
python $SC/cup_lift.py "$SEQ"

step "the line dance over the whole house + moving heads"
ms cup_dance.py "02 Whole House No Matrix" 1000x400
python scripts/add_end_fade.py "$SEQ" --secs 1.2
python scripts/mh_pops.py "$SEQ" --beat 0.41782 --pops "22.98:open:2.2:white,63.09:wave:3.2:white,66.43:waveL:3.2:white,129.93:trade:2.5:white,156.68:wave:3.2:white,160.03:waveL:3.2:white,196.79:cross:2:white,220.6:fan:3.4:white" | tail -n 1
python scripts/blank_repeated_words.py "$SEQ" --model TV-Right | tail -n 1
python scripts/set_author.py "$SEQ"
python scripts/fit_story_pictures.py "$SEQ" | tail -n 3
python scripts/add_end_fade.py "$SEQ" --secs 1.2 --also "Bulb Red" "Bulb Green" "Bulb Blue" "Bulb Yellow" "Nellis Gnome"
python $SC/cup_order.py "$SEQ"
python $SC/cup_video.py "$SEQ"
step check
python scripts/check_xsq_refs.py "$SEQ"
rm -rf "$TMP"
step done

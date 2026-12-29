#!/usr/bin/env bash
# Daft Punk 'One More Time' (radio edit): ShowFolderAI base build -> ShowFolder3D, the whole chain (re-runnable).
# No video. The skit (omt_garage.py) is on Matrix Garage Right ONLY - Matrix Garage Left stays EMPTY (user
# 2026-12-18): a dancing construction worker who keeps ripping off his hi-vis vest (one more underneath every time,
# gold sequins last). Every other prop its own construction story (omt_*.py); the singing face on Matrix - 1L is an
# original robot (robot_face.py, face VocoBot - user 2026-12-18 replaced the hard-hat worker face; deliberately not
# either Daft Punk helmet); Nellis Gnome sings (male vocal).
# Moves any existing production copy aside first (map_sequence never overwrites).
set -euo pipefail
cd "$(dirname "$0")/../../.."
export PYTHONPATH=src
T=E:/2023/ShowFolder3D
NAME="Daft Punk - One More Time (2026)"
SEQ="$T/$NAME.xsq"
AI=F:/ShowFolderAI/Daft-Punk-One-More-Time.xsq
STORY=F:/ShowFolderAI/Daft-Punk-One-More-Time.story.json
SECTIONS=F:/ShowFolderAI/SongWork/Daft-Punk-One-More-Time/sections.json
SC=scripts/stories/scenes
MS="python scripts/matrix_scenes.py"
CH="31.74-62.97;78.62-96.06;204.1-233.41"      # the full-band vocal hooks (omt_common.HOOKS)
STAMP=$(date +%Y%m%d%H%M%S)
TMP=$(mktemp -d)

[ -f "$SEQ" ] && mv "$SEQ" "$SEQ.old$STAMP"
[ -f "$T/Audio/$NAME.mp3" ] && mv "$T/Audio/$NAME.mp3" "$T/Audio/$NAME.mp3.old$STAMP"

python scripts/map_sequence.py "$AI" "$T" --name "$NAME" --map scripts/maps_ai_to_production.json \
    --face-def "ChromaBulb Face" --os-font-text "TV-Right=150"

# Matrix Garage Left: empty for this song (the base build's Matrix 2 shaders land there)
python - "$SEQ" <<'PY'
import sys, xml.etree.ElementTree as ET
p = sys.argv[1]; tree = ET.parse(p); n = 0
for el in tree.getroot().find("ElementEffects"):
    if el.get("name") == "Matrix Garage Left":
        for L in el.iter("EffectLayer"):
            for e in list(L.findall("Effect")):
                L.remove(e); n += 1
tree.write(p, encoding="UTF-8", xml_declaration=True)
print(f"Matrix Garage Left: {n} effects removed (left empty)")
PY

python scripts/copy_rows.py "$SEQ" "Mega Super Star=>Mega Star" "Group - Flat Trees=>Group - Column Matrices" \
    "Group - Flat Trees=>Group - Pixel Tree" "Eaves - Icicles=>Group - Pixie Poles"

# singing faces: the robot on 1L (+ a dark background), Nellis Gnome, the four bulbs
F="$T/Faces/VocoBot"
if [ ! -f "$F/VocoBot_AI_EO.png" ]; then
  python scripts/robot_face.py "$F" --name VocoBot --size 48x32
fi
cp "$T/xlights_rgbeffects.xml" "$TMP/"      # xLights may have the show open: the face def goes in the sequence
grep -q 'Name="VocoBot"' "$T/xlights_rgbeffects.xml" || \
    python scripts/add_face_def.py "$TMP" --images "$F" --name VocoBot --models "Matrix - 1L"
python scripts/set_faces.py "$SEQ" --face "Matrix - 1L=VocoBot:Auto:Lyrics" \
    --face "Nellis Gnome=Nellis Gnome w eye usage:Open:Lyrics:Static" \
    --palette "Nellis Gnome=#C46740,#FFFFFF,#FFFFFF,#FFFFFF,#008080" \
    --face "Bulb Red=ChromaBulb Face:Auto:Lyrics" --face "Bulb Green=ChromaBulb Face:Auto:Lyrics" \
    --face "Bulb Blue=ChromaBulb Face:Auto:Lyrics" --face "Bulb Yellow=ChromaBulb Face:Auto:Lyrics" \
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
python scripts/embed_faces.py "$SEQ" --face VocoBot --layout "$TMP/xlights_rgbeffects.xml" --model "Matrix - 1L"
python scripts/face_backgrounds.py "$SEQ" --palette "$STORY" --bg "Matrix - 1L"
# Nellis Gnome in work colours: orange hard-hat red hat, hi-vis body, gold in the final
NP="beard:#FFFFFF,feet:#5A3418,nose:#F0A080"
python scripts/gnome_colors.py "$SEQ" --model "Nellis Gnome" --sing-track Lyrics --sing-gap 2.0 \
    --brims "Hi Brim,Lo Brim" \
    --parts "0-96.06=hat:#FF6A00,Hi Brim:#FF6A00,Lo Brim:#FF6A00,body:#CDFF14,$NP;96.06-204.1=hat:#FF6A00,Hi Brim:#FF6A00,Lo Brim:#FF6A00,body:#FF3CA0,$NP;204.1-237=hat:#FF6A00,Hi Brim:#FF6A00,Lo Brim:#FF6A00,body:#FFC83C,$NP"

# spinners, flakes, ornaments, NSR trees
python scripts/add_spinners_flakes.py "$SEQ" --chorus "$CH" --seed omt
python scripts/add_ornaments.py "$SEQ" --chorus "$CH"
python scripts/add_spinner_submodels.py "$SEQ" --chorus "$CH" --seed omt
python scripts/add_flake_submodels.py "$SEQ" --chorus "$CH" --seed omt
python scripts/add_nsr_trees.py "$SEQ" --chorus "$CH" --hook time --seed omt \
    --ornaments "#D8FF20,#FF6A00,#FFFFFF,#FF3CA0,#E0102A,#18B848,#FFC83C"

# storybook scenes: the construction-site tree, the skit on Garage Right only, every prop its own story
$MS $SC/omt_tree.py "$SEQ" --model "AA Mega Super Tree" --size 32x75 --overlay --out "$SEQ"
$MS $SC/omt_tree.py "$SEQ" --model "AA Mega Tree" --size 28x50 --overlay --out "$SEQ"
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
python scripts/replace_shaders.py "$SEQ" --rows "AA Mega Super Tree" --story "$STORY" --sections "$SECTIONS" --seed omt \
    --avoid spirals,spirals_fast,pinwheel \
    --extra "chorus=fireworks,liquid,circles,butterfly;verse=lines,garlands,plasma;pre=butterfly,lines;outro=garlands"
$MS $SC/omt_tree_layers.py "$SEQ" --model "AA Mega Super Tree" --size 32x75 --overlay --out "$SEQ"
$MS $SC/omt_tree_layers.py "$SEQ" --model "AA Mega Tree" --size 28x50 --overlay --out "$SEQ"
$MS $SC/omt_garage.py "$SEQ" --model "Matrix Garage Right" --size 66x44 --out "$SEQ"
$MS $SC/omt_matrices.py "$SEQ" --model "Matrix - 2R" --size 48x32 --out "$SEQ"
$MS $SC/omt_windows.py "$SEQ" --model "Window Frame-Upper-1 Matrix" --size 13x27 --out "$SEQ"
$MS $SC/omt_windows.py "$SEQ" --model "Window Frame-Upper-3 Matrix" --size 17x27 --out "$SEQ"
$MS $SC/omt_windows.py "$SEQ" --model "Matrix Seeds" --size 28x41 --out "$SEQ"
$MS $SC/omt_minis.py "$SEQ" --model "Matrix-mini-left,Matrix-mini-right" --out "$SEQ"
$MS $SC/omt_columns.py "$SEQ" --model "Matrix - ColL,Matrix - ColR" --layout "$T/xlights_rgbeffects.xml" --out "$SEQ"
$MS $SC/omt_icicles.py "$SEQ" --model "Eaves - Icicles" --size 172x16 --overlay --out "$SEQ"

# props (colours from the story.json)
$MS $SC/omt_star.py "$SEQ" --model "Mega Super Star" --size 30x30 --out "$SEQ"
$MS $SC/omt_star.py "$SEQ" --model "Mega Star" --size 30x30 --out "$SEQ"
$MS $SC/omt_poles.py "$SEQ" --model "Group - Pixie Poles" --size 6x50 --out "$SEQ"
$MS $SC/omt_spheres.py "$SEQ" --model "Group - Pixie Spheres" --size 10x5 --out "$SEQ"
$MS $SC/omt_canes.py "$SEQ" --model "Group - Candy Canes" --size 51x100 --out "$SEQ"
$MS $SC/omt_presents.py "$SEQ" --model "Group - Presents" --size 11x11 --out "$SEQ"
$MS $SC/omt_stakes.py "$SEQ" --model "Group - PixStakes" --size 10x10 --out "$SEQ"
$MS $SC/omt_minitrees.py "$SEQ" --model "Md 360 Mini Tree Coro - 01L" --size 10x10 --out "$SEQ"
$MS $SC/omt_minitrees.py "$SEQ" --model "Md 360 Mini Tree Coro - 02R" --size 10x10 --out "$SEQ"
$MS $SC/omt_minitrees.py "$SEQ" --model "Lg 360 Mini Tree Coro - 01L" --size 10x17 --out "$SEQ"
$MS $SC/omt_minitrees.py "$SEQ" --model "Lg 360 Mini Tree Coro - 02R" --size 10x17 --out "$SEQ"

# house: flat trees, poles, arches, outline variety
python scripts/replace_vu.py "$SEQ"
python scripts/pair_flat_trees.py "$SEQ"
python scripts/add_pole_flakes.py "$SEQ" --chorus "$CH" --seed omt
python scripts/add_triple_arches.py "$SEQ" --chorus "$CH"
python scripts/vary_chases.py "$SEQ"
python scripts/add_house_hv.py "$SEQ" --chorus "$CH" --story "$STORY" --seed omt

# T-I-M-E across the four 3D cubes on each hook
python scripts/cube_letters.py "$SEQ" --word TIME --prefix time --spans "$CH"

# a whole-house ring each time a vest lands on the pile (omt_common.landings: the throw plan incl. the flurry and
# the sweater); the
# "(last group)" row only exists once add_end_fade has made it
python scripts/add_end_fade.py "$SEQ"
python scripts/add_house_shockwaves.py "$SEQ" --hits "$(python $SC/omt_common.py "$SEQ" --landings)"

# moving heads: a few white pops - first hook, hook 2, the build, the gold vest, a slow fan at the end
python scripts/mh_pops.py "$SEQ" --pops "31.74:burst:2,78.62:cross:2.5,172.78:rise:2,204.1:burst:2,229.48:fan:4.5"
python scripts/blank_repeated_words.py "$SEQ" --model TV-Right
python scripts/fit_story_pictures.py "$SEQ" --size "Eaves - Icicles=172x16"
python scripts/add_end_fade.py "$SEQ" --also "Bulb Red" "Bulb Green" "Bulb Blue" "Bulb Yellow" "Nellis Gnome"
python scripts/check_xsq_refs.py "$SEQ"
rm -rf "$TMP"

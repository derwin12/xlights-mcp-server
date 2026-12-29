#!/usr/bin/env bash
# Chicken Techno: ShowFolderAI base build -> ShowFolder3D, the whole chain (re-runnable).
# Our own version of a house-show video of this track: no video, every picture drawn (chicken_*.py).
# Moves any existing production copy aside first (map_sequence never overwrites).
set -euo pipefail
cd "$(dirname "$0")/../../.."
export PYTHONPATH=src
T=E:/2023/ShowFolder3D
NAME="Chicken Techno (2026)"
SEQ="$T/$NAME.xsq"
AI=F:/ShowFolderAI/Chicken-Techno.xsq
STORY=F:/ShowFolderAI/Chicken-Techno.story.json
SC=scripts/stories/scenes
MS="python scripts/matrix_scenes.py"
CH="8.84-20.0;22.2-35.9;35.9-46.6;48.94-54.78"      # the four drops (chicken_common.DROPS)
STAMP=$(date +%Y%m%d%H%M%S)

[ -f "$SEQ" ] && mv "$SEQ" "$SEQ.old$STAMP"
[ -f "$T/Audio/$NAME.mp3" ] && mv "$T/Audio/$NAME.mp3" "$T/Audio/$NAME.mp3.old$STAMP"
rm -f "$T/Audio/$NAME.untrimmed.mp3"

python scripts/map_sequence.py "$AI" "$T" --name "$NAME" --map scripts/maps_ai_to_production.json \
    --face-def "ChromaBulb Face" --os-font-text "TV-Right=150"
python scripts/trim_sequence.py "$SEQ" --end 58.8 --fade 0.3 | tail -1     # the track stops dead at 58.8

python scripts/copy_rows.py "$SEQ" "Mega Super Star=>Mega Star" "Group - Flat Trees=>Group - Column Matrices" \
    "Group - Flat Trees=>Group - Pixel Tree" "Eaves - Icicles=>Group - Pixie Poles"

# singing faces: the clucks bounce across the yard (gnomes + bulbs, left to right); bulbs in the intro / groove,
# the gnomes trade them in the breaks, everyone on each drop's first cluck
python scripts/pingpong_faces.py "$SEQ" --faces "Nelly Gnome,Nellis Gnome,Bulb Yellow,Bulb Red,Bulb Green,Bulb Blue" \
    --group "0-6.97=Bulb Yellow,Bulb Red,Bulb Green,Bulb Blue" --group "6.97-8.84=Nelly Gnome,Nellis Gnome" \
    --group "20.0-22.2=Nelly Gnome,Nellis Gnome" --group "46.6-48.94=Nelly Gnome,Nellis Gnome" \
    --together "9.98,22.63,36.77,49.22"
python scripts/set_faces.py "$SEQ" --face "Nelly Gnome=Nelly Gnome:Auto:Pops - Nelly Gnome:Static" --palette "Nelly Gnome=" \
    --face "Nellis Gnome=Nellis Gnome w eye usage:Open:Pops - Nellis Gnome:Static" \
    --palette "Nellis Gnome=#C46740,#FFFFFF,#FFFFFF,#FFFFFF,#008080" \
    --palette "Bulb Red=#FFFFFF,#FFFFFF,#E01830,#FFC020" --palette "Bulb Green=#FFFFFF,#FFFFFF,#20D070,#FFD020" \
    --palette "Bulb Blue=#FFFFFF,#FFFFFF,#20E0FF,#FF20C0" --palette "Bulb Yellow=#FFFFFF,#FFFFFF,#FFD020,#E01830"
python scripts/add_gnome_eyes.py "$SEQ" --model "Nelly Gnome" --state Eyes --track "Pops - Nelly Gnome" --gap 2.0
python scripts/gnome_colors.py "$SEQ" --model "Nelly Gnome" --sing-track "Pops - Nelly Gnome" --sing-gap 2.0 \
    --brims "Hi Brim,Lo Brim" --eyes-state Eyes \
    --parts "0-59=Hat:#E01830,Hi Brim:#E01830,Lo Brim:#E01830,Hair:#FFD020,Bows:#FF20C0,Feet:#FF8000,Nose:#F0A080"
python scripts/gnome_colors.py "$SEQ" --model "Nellis Gnome" --sing-track "Pops - Nellis Gnome" --sing-gap 2.0 \
    --brims "Hi Brim,Lo Brim" \
    --parts "0-59=hat:#20E0FF,Hi Brim:#20E0FF,Lo Brim:#20E0FF,body:#E01830,beard:#FFFFFF,feet:#FF8000,nose:#F0A080"

# spinners, flakes, ornaments, NSR trees (the balls pop on the clucks)
python scripts/add_spinners_flakes.py "$SEQ" --chorus "$CH" --seed chicken
python scripts/add_ornaments.py "$SEQ" --chorus "$CH"
python scripts/add_spinner_submodels.py "$SEQ" --chorus "$CH" --seed chicken
python scripts/add_flake_submodels.py "$SEQ" --chorus "$CH" --seed chicken
python scripts/add_nsr_trees.py "$SEQ" --chorus "$CH" --hook bawk --seed chicken --pops Lyrics \
    --ornaments "#FFD020,#FFFFFF,#E01830,#20C040,#FF20C0,#20E0FF"

# storybook scenes
$MS $SC/chicken_tree.py "$SEQ" --model "AA Mega Super Tree" --size 32x75 --overlay --out "$SEQ"
$MS $SC/chicken_tree.py "$SEQ" --model "AA Mega Tree" --size 28x50 --overlay --out "$SEQ"
$MS $SC/chicken_tree_layers.py "$SEQ" --model "AA Mega Super Tree" --size 32x75 --overlay --out "$SEQ"
$MS $SC/chicken_tree_layers.py "$SEQ" --model "AA Mega Tree" --size 28x50 --overlay --out "$SEQ"
$MS $SC/chicken_garage.py "$SEQ" --model "Matrix Garage Left" --size 48x27 --out "$SEQ"
$MS $SC/chicken_garage.py "$SEQ" --model "Matrix Garage Right" --size 66x44 --out "$SEQ"
$MS $SC/chicken_matrices.py "$SEQ" --model "Matrix - 1L" --size 48x32 --out "$SEQ"
$MS $SC/chicken_matrices.py "$SEQ" --model "Matrix - 2R" --size 48x32 --out "$SEQ"
$MS $SC/chicken_windows.py "$SEQ" --model "Window Frame-Upper-1 Matrix" --size 13x27 --out "$SEQ"
$MS $SC/chicken_windows.py "$SEQ" --model "Window Frame-Upper-3 Matrix" --size 17x27 --out "$SEQ"
$MS $SC/chicken_windows.py "$SEQ" --model "Matrix Seeds" --size 28x41 --out "$SEQ"
$MS $SC/chicken_minis.py "$SEQ" --model "Matrix-mini-left,Matrix-mini-right" --out "$SEQ"
$MS $SC/chicken_columns.py "$SEQ" --model "Matrix - ColL,Matrix - ColR" --layout "$T/xlights_rgbeffects.xml" --out "$SEQ"

# props (colours from the story.json)
$MS $SC/chicken_star.py "$SEQ" --model "Mega Super Star" --size 30x30 --out "$SEQ"
$MS $SC/chicken_star.py "$SEQ" --model "Mega Star" --size 30x30 --out "$SEQ"
$MS $SC/chicken_poles.py "$SEQ" --model "Group - Pixie Poles" --size 6x50 --out "$SEQ"
$MS $SC/chicken_spheres.py "$SEQ" --model "Group - Pixie Spheres" --size 10x5 --out "$SEQ"
for k in 1 2 3 4 5 6; do
  $MS $SC/chicken_sphere_pops.py "$SEQ" --model "Sphere $k" --size 10x5 --overlay --out "$SEQ"
done
$MS $SC/chicken_canes.py "$SEQ" --model "Group - Candy Canes" --size 51x100 --out "$SEQ"
$MS $SC/chicken_presents.py "$SEQ" --model "Group - Presents" --size 11x11 --out "$SEQ"
$MS $SC/chicken_stakes.py "$SEQ" --model "Group - PixStakes" --size 10x10 --out "$SEQ"
$MS $SC/chicken_minitrees.py "$SEQ" --model "Md 360 Mini Tree Coro - 01L" --size 10x10 --out "$SEQ"
$MS $SC/chicken_minitrees.py "$SEQ" --model "Md 360 Mini Tree Coro - 02R" --size 10x10 --out "$SEQ"
$MS $SC/chicken_minitrees.py "$SEQ" --model "Lg 360 Mini Tree Coro - 01L" --size 10x17 --out "$SEQ"
$MS $SC/chicken_minitrees.py "$SEQ" --model "Lg 360 Mini Tree Coro - 02R" --size 10x17 --out "$SEQ"

# house: flat trees, poles, arches, outline variety, the techno drive layer, display-wide rings
python scripts/replace_vu.py "$SEQ"
python scripts/pair_flat_trees.py "$SEQ"
python scripts/add_pole_flakes.py "$SEQ" --chorus "$CH" --seed chicken
python scripts/add_triple_arches.py "$SEQ" --chorus "$CH"
python scripts/vary_chases.py "$SEQ"
python scripts/add_house_hv.py "$SEQ" --chorus "$CH" --story "$STORY" --seed chicken
for m in "Group - House Outline" "Group - Spiral Trees" "Eaves - Icicles" "Group - Arches" "Group - Yard Boarders" \
         "Group - Floods" "AA Mega Super Tree" "AA Mega Tree" "99 Whole House w Matrix (last group)"; do
  $MS $SC/chicken_drive.py "$SEQ" --model "$m" --size 10x10 --overlay --out "$SEQ"
done
$MS $SC/chicken_icicles.py "$SEQ" --model "Eaves - Icicles" --size 172x16 --overlay --out "$SEQ"
$MS $SC/chicken_shockwaves.py "$SEQ" --model "99 Whole House w Matrix (last group)" --size 1000x400 --overlay --out "$SEQ"

python scripts/mh_pops.py "$SEQ" --pops "8.84:burst:2,22.2:cross:2.5,35.9:rise:2,48.94:burst:2,56.5:fan:2"
python scripts/blank_repeated_words.py "$SEQ" --model TV-Right
# the bar grid runs a bar past the song: the prop scripts above leave ~50 effects ending after 58.8 - clip them
python - "$SEQ" <<'PY'
import sys, xml.etree.ElementTree as ET
p = sys.argv[1]; tree = ET.parse(p); end = 58800; cut = drop = 0
for layer in tree.getroot().find("ElementEffects").iter("EffectLayer"):
    for e in list(layer.findall("Effect")):
        if int(e.get("startTime")) >= end - 50:
            layer.remove(e); drop += 1
        elif int(e.get("endTime")) > end:
            e.set("endTime", str(end)); cut += 1
tree.write(p, encoding="UTF-8", xml_declaration=True)
print(f"past the end: {cut} shortened, {drop} removed")
PY
python scripts/fit_story_pictures.py "$SEQ" --size "Eaves - Icicles=172x16"
python scripts/add_end_fade.py "$SEQ" --also "Bulb Red" "Bulb Green" "Bulb Blue" "Bulb Yellow" "Nelly Gnome" "Nellis Gnome"
python scripts/check_xsq_refs.py "$SEQ"

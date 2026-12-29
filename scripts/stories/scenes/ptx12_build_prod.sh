#!/usr/bin/env bash
# Pentatonix 12 Days: ShowFolderAI base build -> ShowFolder3D, the whole chain (re-runnable).
# Moves any existing production copy aside first (map_sequence never overwrites).
set -euo pipefail
cd "$(dirname "$0")/../../.."
export PYTHONPATH=src
T=E:/2023/ShowFolder3D
NAME="Pentatonix - 12 Days Of Christmas (2026)"
SEQ="$T/$NAME.xsq"
AI=F:/ShowFolderAI/Pentatonix-12-Days-Of-Christmas.xsq
W=F:/ShowFolderAI/SongWork/Pentatonix-12-Days-Of-Christmas
SC=scripts/stories/scenes
STAMP=$(date +%Y%m%d%H%M%S)

[ -f "$SEQ" ] && mv "$SEQ" "$SEQ.old$STAMP"
[ -f "$T/Audio/$NAME.mp3" ] && mv "$T/Audio/$NAME.mp3" "$T/Audio/$NAME.mp3.old$STAMP"

python scripts/map_sequence.py "$AI" "$T" --name "$NAME" --map scripts/maps_ai_to_production.json \
    --face-def "ChromaBulb Face" --video-nocrop --os-font-text "TV-Right=150"
rm -f "$T/Videos/Pentatonix-12-Days-Of-Christmas.mp4"          # no music video (user)

# singers: one lyric track each. Scott = Nellis Gnome (user: first male singer on the gnome), Kirstin = Nelly,
# Mitch = Bulb Red, Kevin = Bulb Blue, Matt = Bulb Yellow, all five = Bulb Green
python $SC/ptx12_split_singers.py "$SEQ" --singers $W/singers.json
python scripts/set_faces.py "$SEQ" --track "Bulb Red=Lyrics - Mitch" --track "Bulb Green=Lyrics - All" \
    --track "Bulb Blue=Lyrics - Kevin" --track "Bulb Yellow=Lyrics - Matt" \
    --palette "Bulb Red=#FFFFFF,#FFFFFF,#E01830,#FFC020" --palette "Bulb Green=#FFFFFF,#FFFFFF,#20D070,#E01830" \
    --palette "Bulb Blue=#FFFFFF,#FFFFFF,#E0E0E0,#202020" --palette "Bulb Yellow=#FFFFFF,#FFFFFF,#D8A818,#6A3A18"
python scripts/set_faces.py "$SEQ" --face "Nelly Gnome=Nelly Gnome:Auto:Lyrics - Kirstin:Static" --palette "Nelly Gnome=" \
    --face "Nellis Gnome=Nellis Gnome w eye usage:Open:Lyrics - Scott:Static" \
    --palette "Nellis Gnome=#C46740,#FFFFFF,#FFFFFF,#FFFFFF,#008080"
python scripts/add_gnome_eyes.py "$SEQ" --model "Nelly Gnome" --state Eyes --track "Lyrics - Kirstin" --gap 2.0
python scripts/gnome_colors.py "$SEQ" --model "Nelly Gnome" --sing-track "Lyrics - Kirstin" --sing-gap 2.0 \
    --brims "Hi Brim,Lo Brim" --eyes-state Eyes \
    --parts "0-183=Hat:#E01830,Hi Brim:#E01830,Lo Brim:#E01830,Hair:#FFC860,Bows:#20C060,Feet:#E01830,Nose:#F0A080"
python scripts/gnome_colors.py "$SEQ" --model "Nellis Gnome" --sing-track "Lyrics - Scott" --sing-gap 2.0 \
    --brims "Hi Brim,Lo Brim" \
    --parts "0-183=hat:#00A060,Hi Brim:#00A060,Lo Brim:#00A060,body:#E01830,beard:#FFFFFF,feet:#FFC020,nose:#F0A080"

# trees, gifts, house, pictures
python scripts/copy_rows.py "$SEQ" "AA Mega Super Tree=>AA Mega Tree"
python $SC/ptx12_props.py "$SEQ" | grep -v "^{"
python $SC/ptx12_house.py "$SEQ" | tail -3
python $SC/ptx12_pictures.py "$SEQ"
python $SC/ptx12_shader_swap.py "$SEQ" --sat -30 --val 25     # user: Candywrap too busy -> light Black Cherry Cosmos

# garage matrices: drawn singers (right) and gift pictures (left)
python $SC/ptx12_singers.py "$SEQ" "$T/Videos/Pentatonix-12-Days-Singers.mov" --singers $W/singers.snapped.json --video-offset 5.0
python $SC/ptx12_gifts.py "$SEQ" "$T/Videos/Pentatonix-12-Days-Gifts.mov"
python $SC/ptx12_garage_videos.py "$SEQ"

python scripts/mh_pops.py "$SEQ" --pops "34.84:burst:2,150.57:rise:2.5,165.82:cross:3,173.65:burst:2,176.79:fan:3.5"
python scripts/blank_repeated_words.py "$SEQ" --model TV-Right
python scripts/fit_story_pictures.py "$SEQ"
python scripts/add_end_fade.py "$SEQ" --secs 1.15 --also "Bulb Red" "Bulb Green" "Bulb Blue" "Bulb Yellow" "Nelly Gnome" "Nellis Gnome"
python scripts/check_xsq_refs.py "$SEQ"

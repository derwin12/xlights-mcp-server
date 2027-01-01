#!/usr/bin/env bash
# 'Cupid Shuffle' V2 base build in ShowFolderAI. The October build (Cupid - Cupid Shuffle.*) stays untouched.
# Audio: YouTube's Opus stream (webm as $1) cut 5.008 s in = where song16k.wav / fixed.json start (their clock; the
# October mp3 starts 1.267 s later, so cutting there made every light 1.267 s late). The lead-in is not music: silent.
set -euo pipefail
cd "$(dirname "$0")/../../.."
export PYTHONPATH=src PYTHONIOENCODING=utf-8
A=F:/ShowFolderAI/Cupid-Cupid-Shuffle-V2; W=F:/ShowFolderAI/SongWork/Cupid-Cupid-Shuffle-V2; OLD="F:/ShowFolderAI/SongWork/Cupid - Cupid Shuffle"
[ -f $A.mp3 ] || ffmpeg -v error -ss 5.008 -t 225.9 -i "$1" -af "volume=0:enable='lt(t,1.25)',afade=t=out:st=225.2:d=0.7" -ar 44100 -c:a libmp3lame -b:a 320k -map_metadata -1 $A.mp3
python scripts/stories/scenes/cup_words.py "$OLD/fixed.json" $W
cp "$OLD/song16k.wav" $W/; cp $W/story.json $A.story.json; cp $W/sections.json $A.sections.json
rm -f "$A.xsq.bak"
python scripts/song_to_singing_props.py --audio $A.mp3 --wav16k $W/song16k.wav --words $W/fixed.json --show F:/ShowFolderAI \
    --out $A.xsq --title "Cupid Shuffle" --artist "Cupid" --cues $W/cues.json | tail -2
python scripts/enhance_layout.py $A.xsq --mp3 $A.mp3 --artist "Cupid" --palettes $A.story.json --sections $A.sections.json \
    --beats $W/beats.json --no-heads --video "Videos/Cupid - Cupid Shuffle.mp4" --video-model "Matrix 2" --video-brightness 100 | tail -6

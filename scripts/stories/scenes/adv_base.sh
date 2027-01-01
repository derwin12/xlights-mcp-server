#!/usr/bin/env bash
# 'That Time Of Year' base build in ShowFolderAI (timing carried over from the owner's older sequence of the song)
set -euo pipefail
cd "$(dirname "$0")/../../.."
export PYTHONPATH=src PYTHONIOENCODING=utf-8
A=F:/ShowFolderAI/Olaf-That-Time-Of-Year; W=F:/ShowFolderAI/SongWork/Olaf-That-Time-Of-Year
rm -f "$A.xsq.bak"
python scripts/song_to_singing_props.py --audio $A.mp3 --wav16k $W/song16k.wav --words $W/fixed.json --show F:/ShowFolderAI \
    --out $A.xsq --title "That Time Of Year" --artist "Olaf" --cues $W/cues.json | tail -2
python scripts/enhance_layout.py $A.xsq --mp3 $A.mp3 --artist "Olaf" --palettes $A.story.json --sections $A.sections.json \
    --beats $W/beats.json --no-heads --no-lyrics | tail -6

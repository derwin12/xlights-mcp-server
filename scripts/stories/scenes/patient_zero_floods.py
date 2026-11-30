"""Patient Zero - floods that move with the music (Group - Floods: Flood1-3 + BigBulb 1-5).

    python matrix_scenes.py stories/scenes/patient_zero_floods.py F:/ShowFolderQA/Taylor-Swift-Patient-Zero.xsq \
        --model "Group - Floods" --size 8x1 --out ...

Replaces enhance_layout's one static wash per section (user 2026-11-30: "the floods are always static on").
Verses/bridge breathe (fade up and down every 2 bars) in the verse flood colours; choruses pulse on every beat,
alternating the chorus's two flood colours; a white flash on each 'patient zero'.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from patient_zero_common import WHITE, runs  # noqa: E402

PREFIX = "pz_floods"
VERSE = [(32, 96, 255), (64, 160, 255)]                                    # story.json verse/outro flood
CHORUS = [[(255, 0, 0), (255, 128, 16)], [(0, 128, 32), (0, 192, 48)],    # chorusA, chorusB
          [(255, 0, 0), (255, 255, 255)], [(255, 0, 0), (255, 128, 16)]]   # peak, last chorus


def build(s):
    c = s.cues
    end = c.duration - 0.2
    ch = runs(s)
    marks = [0.5] + [t for a, z in ch for t in (a, z)] + [end]
    for i, (a, b) in enumerate(zip(marks, marks[1:])):
        if b - a < 0.3:
            continue
        if i % 2 == 0:      # breathe: one swell per 2 bars
            bars = [a] + c.bars_in(a + 0.5, b)[1::2] + [b]
            for k, (p, q) in enumerate(zip(bars, bars[1:])):
                if q - p > 0.4:
                    half = (q - p) / 2
                    s.wash(p, q, VERSE[k % 2], fade_in=half * 0.9, fade_out=half * 0.9)
        else:               # pulse on every beat
            cols = CHORUS[(i // 2) % 4]
            beats = c.beats_in(a, b) + [b]
            for k, (p, q) in enumerate(zip(beats, beats[1:])):
                if q - p > 0.1:
                    s.wash(p, q, cols[k % 2], fade_out=(q - p) * 0.7)
    for t in [t for w, t, _ in c.words if w.startswith("patient")]:
        s.wash(t, t + 0.4, WHITE, z=10, fade_out=0.3)

"""I Gotta Feeling (2026) - GOOD / GOOD / NITE across the mega trees on every sung 'good, good night' (user 2026-12-19:
"GOOD GOOD NITE -- perhaps add that across the tree").

    python matrix_scenes.py stories/scenes/igf_tree_good.py SEQ --model "AA Mega Super Tree" --size 32x75 --overlay --out SEQ
    python matrix_scenes.py stories/scenes/igf_tree_good.py SEQ --model "AA Mega Tree" --size 28x50 --overlay --out SEQ

Run after igf_tree.py and igf_tree_layers.py: it clears the tree only while the words are up. One line per word, popping
in as it is sung; narrow letters (15 px a line, a 360 tree shows about half its width) drawn tall, because the
strings are far apart and the pixels on them close together. The lines sit just above the presents, where the cone is wide.
Re-runnable.
"""

import sys
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from igf_common import BEAT, CYAN, GOLD, MAGENTA, NEON, WHITE, nights, times  # noqa: E402

PREFIX = "igf_tree_good"
GLYPHS = {
    "G": ["###", "#..", "#.#", "#.#", "###"],
    "O": ["###", "#.#", "#.#", "#.#", "###"],
    "D": ["##.", "#.#", "#.#", "#.#", "##."],
    "N": ["#..#", "##.#", "#.##", "#..#", "#..#"],
    "I": ["#", "#", "#", "#", "#"],
    "T": ["###", ".#.", ".#.", ".#.", ".#."],
    "E": ["###", "#..", "##.", "#..", "###"],
}


def line(s, word, col, heights):
    """One word; heights = pixels per glyph row (thick top / middle / bottom strokes: the strings are far apart)."""
    rows = [".".join(GLYPHS[ch][y] for ch in word) for y in range(5) for _ in range(heights[y])]
    im = Image.new("RGBA", (len(rows[0]), len(rows)), (0, 0, 0, 0))
    for y, row in enumerate(rows):
        for x, c in enumerate(row):
            if c == "#":
                im.putpixel((x, y), tuple(col) + (255,))
    return s.image(f"{word}_{'%02x%02x%02x' % tuple(col)}", im)


def build(s):
    c = s.cues
    big = s.H >= 70
    cx = s.W / 2 + (1 if big else 0)                # the big tree is seen a little from its right
    heights, gap, foot = ((4, 2, 3, 2, 4), 3, 12) if big else ((3, 1, 2, 1, 3), 2, 8)   # foot: above the presents
    h = sum(heights)
    ys = [s.H - foot - h / 2 - (2 - k) * (h + gap) for k in range(3)]
    goods = times(s, "good")
    windows = []
    for g1, g2 in zip(goods, goods[1:]):
        if g2 - g1 > 0.8:
            continue
        n = next((t for t in nights(s) if 0 < t - g2 < 1), None)
        if n is None:
            continue
        a, b = g1 - 0.1, min(n + 5 * BEAT, c.duration - 0.2)
        s.wash(a, b, (4, 6, 30), z=1, fade_in=0.1, fade_out=0.3)
        beats = [t for t in c.beats_in(n + 0.25, b - 0.2)]
        for k, (word, t) in enumerate((("GOOD", g1), ("GOOD", g2), ("NITE", n))):
            cols = [(GOLD, NEON, WHITE)[k]] + [((CYAN, GOLD, MAGENTA), (GOLD, NEON, WHITE))[j % 2][k]
                                               for j in range(len(beats))]       # trades colours on the beats
            marks = [t] + beats + [b]
            for j, (p, q) in enumerate(zip(marks, marks[1:])):
                key = line(s, word, cols[j], heights)
                if j == 0:
                    s.pic(key, p, p + 0.12, cx, ys[k], scale=(30, 100), z=30 + k)
                    p += 0.12
                s.pic(key, p, q, cx, ys[k], fade_out=0.3 if q == b else 0, z=30 + k)
        for k, col in enumerate((GOLD, MAGENTA, CYAN)):
            s.ring(n + k * 0.2, cx, ys[2], col, r=s.H * 0.6, width=3, dur=0.8, z=10 + k)
        windows.append((a, b))
    s.windows = windows
    print("good good nite:", [f"{a:.2f}-{b:.2f}" for a, b in windows])

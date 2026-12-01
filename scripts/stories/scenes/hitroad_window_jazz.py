"""Hit The Road Jack - right upper window (17x27): the jazz club.

    python matrix_scenes.py stories/scenes/hitroad_window_jazz.py F:/ShowFolderQA/2WEI-Hit-The-Road-Jack.xsq \
        --model "Window Frame-Upper-3 Matrix" --size 17x27 --out ...

Verses: a gold saxophone under a warm spotlight, music notes floating up on the beats. Hook runs: a vinyl record
spinning (the label turns per beat), notes thrown out on each 'hit', a red ring on 'jack'. 'Hit it' (the band kicks
in): a white flash and HIT / IT!, 'Hey!' pops HEY. Variety (user): the instrumental break is a cocktail glass under
the moon, the quiet verse before the ending is a lone microphone in the spotlight. The end: the spotlight fades.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from hitroad_common import CREAM, DEEP, EMBER, GOLD, GREEN, NIGHT, RED, WHITE, art, choruses, times, verses  # noqa: E402
from opalite_alt import carve  # noqa: E402

PREFIX = "hr_window_jazz"
CX = 8


def spotlight(s, a, b, z=2):
    def draw(d, im):
        d.polygon([(7, 0), (9, 0), (16, 26), (0, 26)], fill=(40, 20, 6, 255))
    s.pic(s.drawn("spot17", 17, 27, draw), a, b, CX, 13, fade_in=0.5, fade_out=0.5, z=z)


def notes(s, ts, b, x0=8, y0=10):
    keys = [art(s, "note"), art(s, "note2")]
    for k, t in enumerate(ts):
        if t + 1.6 > b:
            continue
        x = x0 + (-4, 3, -2, 5)[k % 4]
        s.glide(keys[k % 2], [(t, x, y0), (t + 1.6, x + (2 if k % 2 else -2), -4)], z=24)


def build(s):
    c = s.cues
    end = c.duration - 0.2
    ch = choruses(s)
    vs = verses(s)
    s.wash(0, end, NIGHT, z=0, fade_in=2, fade_out=2)
    for k, (a, b) in enumerate(vs):
        if b - a < 0.5:
            continue
        spotlight(s, a, b)
        s.show(art(s, "sax"), a, b, CX, 17, enter="fade", enter_s=0.6, exit="fade", exit_s=0.4,
               hits=c.bars_in(a + 0.6, b - 0.6), amp=1, z=20)
        notes(s, c.beats_in(a + 0.8, b)[::2], b)
    def record(k):
        def draw(d, im):
            d.ellipse([0, 0, 14, 14], fill=(24, 22, 30, 255))
            d.ellipse([2, 2, 12, 12], outline=(60, 55, 72, 255))
            d.ellipse([4, 4, 10, 10], outline=(45, 42, 55, 255))
            d.ellipse([5, 5, 9, 9], fill=(230, 20, 30, 255))
            d.point((7, 7), fill=(0, 0, 0, 255))
            gx, gy = [(7, 1), (12, 3), (13, 7), (12, 11), (7, 13), (2, 11), (1, 7), (2, 3)][k]
            d.point((gx, gy), fill=(220, 220, 235, 255))                  # the shine going round
            d.point(((gx + 7) // 2, (gy + 7) // 2), fill=(140, 140, 160, 255))
        return s.drawn(f"record{k}", 15, 15, draw)
    big = [record(k) for k in range(8)]
    for h in ch:
        a, b = h["a"], h["z"]
        s.flash(big, [a] + c.beats_in(a + 0.2, b), CX, 13, z=20, end=b)
        notes(s, h["hits"], b, y0=8)
        for t in h["jacks"]:
            s.ring(t, CX, 13, RED, r=12, width=1, dur=0.5)
        s.twinkle(a, b, (GOLD, EMBER, GREEN), count=6, z=3)
    # 'hit it' and 'hey'
    for t in times(s, "hit", 74, 80):
        s.wash(t, t + 0.25, WHITE, z=40, fade_out=0.2)
        s.show(s.word("HIT", WHITE, font=6, shade=RED), t, t + 2.4, CX, 5, enter="pop", exit="fade", z=30)
        s.show(s.word("IT!", GOLD, font=6, shade=DEEP), t + 0.3, t + 2.4, CX, 13, enter="pop", exit="fade", z=30)
    for t in times(s, "hey", 80, 87):
        s.ring(t, CX, 13, EMBER, r=14, width=2, dur=0.6)
        s.show(s.word("HEY!", GOLD, font=6, shade=RED), t, t + 2.0, CX, 6, enter="pop", exit="fade", z=30)

    # variety: the instrumental break = a cocktail under the moon; the last quiet verse = the microphone
    wins = [vs[2], vs[3]]
    carve(s, wins)
    a, b = wins[0]
    s.wash(a, b, (10, 4, 20), z=0, fade_in=0.4, fade_out=0.4)
    s.show(art(s, "moon"), a, b, 13, 5, enter="top", exit="fade", z=18)
    s.show(art(s, "glass"), a, b, 7, 19, enter="bottom", exit="fade", hits=c.bars_in(a + 0.5, b - 0.5), amp=1, z=20)
    s.twinkle(a, b, (WHITE, CREAM), count=5, z=3)
    for t in c.bars_in(a + 0.5, b - 1)[::2]:          # bubbles rise in the glass
        s.glide(s.drawn("bub", 1, 1, lambda d, im: d.point((0, 0), fill=(255, 255, 255, 255))),
                [(t, 7, 17), (t + 0.8, 7, 15)], z=22)
    a, b = wins[1]
    spotlight(s, a, b)
    s.show(art(s, "mic"), a, b, CX, 19, enter="fade", z=20)
    s.show(art(s, "rose"), a + 1.0, b, CX + 4, 24, enter="pop", exit="fade", z=21)
    for t in times(s, "back", a, b) + times(s, "more", a, b):
        s.ring(t, CX, 13, EMBER, r=10, width=1, dur=0.5)

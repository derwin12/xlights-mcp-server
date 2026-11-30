"""Patient Zero - right upper window (17x27): a thermometer and a potion bottle on the sill.

    python matrix_scenes.py stories/scenes/patient_zero_window_fever.py F:/ShowFolderQA/Taylor-Swift-Patient-Zero.xsq \
        --model "Window Frame-Upper-3 Matrix" --size 17x27 --out ...

The mercury sits low and blue in the verses and climbs through each chorus, jumping on 'sick'; the potion bubbles on
'toxins'; 'devil' turns the mercury red-hot, 'halo' crowns the thermometer; on 'patient zero' the top bursts. It peaks on
'fever', then cools back to blue with a snowflake.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from patient_zero_common import GOLD, ICE, NIGHT, RED, SNOW, WHITE, art, runs  # noqa: E402

PREFIX = "pz_window_fever"
TX, TOP, BULB_Y = 5, 3, 23        # thermometer x, tube top row, bulb centre row
MAXH = BULB_Y - TOP - 2


def tube_img(s):
    def draw(d, im):
        d.rectangle([0, 0, 4, 20], outline=(200, 220, 255, 255))         # glass tube
        for y in range(3, 20, 3):
            d.point((5, y), fill=(200, 220, 255, 255))                    # scale ticks
        d.ellipse([-1, 18, 5, 24], outline=(200, 220, 255, 255))
    return s.drawn("tube", 7, 25, draw)


def mercury(s, h, hot):
    col = (235, 30, 30, 255) if hot else (60, 140, 255, 255)

    def draw(d, im):
        d.rectangle([1, 0, 2, h - 1], fill=col)
        d.ellipse([0, h - 2, 3, h + 2], fill=col)
    return s.drawn(f"merc_{h}_{'h' if hot else 'c'}", 4, h + 3, draw)


def level(s, t0, t1, h, hot):
    key = mercury(s, h, hot)
    s.pic(key, t0, t1, TX, BULB_Y + 1 - (h + 3) / 2, z=20)


def build(s):
    c = s.cues
    end = c.duration - 0.2
    s.wash(0, end, NIGHT, z=0, fade_in=2, fade_out=2)
    s.snow(0, end, count=2, speed=5, z=2)
    s.show(tube_img(s), 0.5, end, TX, 13, enter="fade", enter_s=1.0, z=22)
    s.show(art(s, "potion"), 1.0, end, 13, 22, enter="bottom", z=20)
    ch = runs(s)

    # mercury: low and cold between choruses; steps up on each bar of a chorus, red once 'sick'/'devil' heat it
    marks = [1.0] + [t for a, z in ch for t in (a, z)] + [end]
    for i, (a, b) in enumerate(zip(marks, marks[1:])):
        if i % 2 == 0:              # verse/bridge: low, cold (the outro's fever burst replaces it for 4 s)
            f = next((t for w, t, _ in c.words if w.startswith("fever") and a < t < b), None)
            for p, q in ([(a, f), (f + 4, b)] if f else [(a, b)]):
                level(s, p, q, 4, False)
            continue
        bars = c.bars_in(a, b)
        steps = [a] + bars + [b]
        hot_from = min([t for w, t, _ in c.words if a <= t <= b and (w.startswith("devil") or w.startswith("sick"))],
                       default=b)
        for k, (p, q) in enumerate(zip(steps, steps[1:])):
            h = min(MAXH, 5 + round((MAXH - 5) * (k + 1) / len(steps)))
            if p < hot_from < q:
                level(s, p, hot_from, h, False)
                level(s, hot_from, q, h, True)
            else:
                level(s, p, q, h, p >= hot_from)
        pz = c.w("patient", b - 6)
        s.ring(pz + 0.4, TX, TOP, RED, r=12, width=2, dur=0.8)
        s.show(art(s, "germ_s"), pz + 0.4, b + 0.8, TX + 6, TOP + 2, enter="pop", exit="fade", z=24)

    for w0, key, x, y in (("halo", "halo_s", TX, 1), ("devil", "trident_s", 13, 6)):
        for t in [t for w, t, _ in c.words if w.startswith(w0)]:
            s.show(art(s, key), t, t + 2.4, x, y, enter="top", exit="fade", z=25)
    for t in [t for w, t, _ in c.words if w.startswith("toxin") or w.startswith("sick")]:
        for i in range(4):
            s.glide(art(s, "bubble"), [(t + i * 0.3, 12 + i % 3, 18), (t + i * 0.3 + 1.6, 11 + (i * 2) % 5, 4)], z=21)

    fever = [t for w, t, _ in c.words if w.startswith("fever")]
    if fever:                       # outro: one last burst of fever, then it cools to snow
        f = fever[0]
        level(s, f, f + 4, MAXH, True)
        s.ring(f, TX, TOP, GOLD, r=14, width=2, dur=1.0)
        s.twinkle(f, f + 4, (RED, GOLD), count=10, z=3)
    s.show(art(s, "flake"), end - 8, end, 12, 8, enter="top", exit="fade", z=24)
    s.twinkle(end - 8, end, (ICE, WHITE), count=6, z=3)

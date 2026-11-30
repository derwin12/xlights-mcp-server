"""Patient Zero - dual story on Matrix-mini-left + Matrix-mini-right (25x24 each, one stage).

    python matrix_scenes.py stories/scenes/patient_zero_minis.py F:/ShowFolderQA/Taylor-Swift-Patient-Zero.xsq \
        --model "Matrix-mini-left,Matrix-mini-right" --out ...

She (red coat, blonde bangs) stands in the left window, he (green coat) in the right; the wall between them is the
gap on the stage. The 'patient zero' germ is passed through the wall - left to right, then back - and in the verses a
heart ping-pongs between them. Trident and halo swap owners every chorus (devil on her, halo on him, then the other
way round). 'bet' flips a card in each window, 'loves' sends hearts across, and on 'someone' she walks through the
wall into his window; they stand together through the instrumental and she walks home before the last chorus.
Everything is drawn pixel art.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from patient_zero_common import ART, GOLD, GREEN, ICE, NIGHT, RED, WHITE, art, runs  # noqa: E402

PREFIX = "pz_minis"
L, R = "Matrix-mini-left", "Matrix-mini-right"
FEET_Y = 14          # character centre row (24 tall windows, characters 18 tall)
DRIVE_FROM = 186.8   # the video's car scene starts here

ART.update({
    "car": """
......SSSSSSSSSS.......
.....SuuHHuSbbuuS......
....SNuuHHuSbbuuNS.....
NNNNNNNNNNNNNNNNNNNNNNS
RNNNNNNNNNNNNNNNNNNNNNY
SSSSSSSSSSSSSSSSSSSSSSS
NNNNNNNNNNNNNNNNNNNNNNN
..NssN..........NssN...
...ss............ss....""",
    "skyline": """
.........n...............
...nn....n.....nnn.......
...nYn..nnn....nYn...n...
n..nnn..nYn..n.nnn..nYn..
nn.nYn..nnn.nnnnYn..nnn.n
nYnnnn.nnYn.nYnnnnn.nYnnn
nnnnYnnnnnnnnnnnYnnnnnnYn
nYnnnnnYnnnnYnnnnnnYnnnnn
nnnnnnnnnnnnnnnnnnnnnnnnn""",
    "streetlamp": """
.YYY.
YWWWY
.YYY.
..S..
..S..
..S..""",
    "dash": """
www""",
    "dot_gold": """
YY
YY""",
    "dot_white": """
WW
WW""",
    "dot_blue": """
uu
uu""",
    "dot_red": """
RR
RR""",
})


def build(s):
    c = s.cues
    end = c.duration - 0.2
    lx, ly = s.center(L)
    rx, ry = s.center(R)
    y = ly - 12 + FEET_Y
    for m in (L, R):
        st = s.on(m)
        st.wash(0, end, NIGHT, z=0, fade_in=2, fade_out=2)
        st.snow(0, end, count=3, speed=6, z=2)

    ch = runs(s)
    some = [t for w, t, _ in c.words if w.startswith("someone") and ch[2][1] < t < ch[3][0]]   # the bridge one
    walk0 = some[0] if some else None                       # she crosses into his window here
    home = ch[3][0] - 6 if walk0 else None                  # and walks home before the last chorus

    girl, boy = art(s, "girl"), art(s, "boy")
    # where she is: home (left) / walking / visiting (right, beside him)
    gx_home, gx_visit = lx - 3, rx - 6
    bx_home, bx_visit = rx + 3, rx + 6
    beats = c.beats
    on_hits = lambda a, b, odd: [t for t in c.beats_in(a, b)][odd::2]  # noqa: E731

    drive0, drive1 = None, None
    if walk0:
        # the music video's night drive (about 3:07-4:09): they get into a car in his window; her window becomes the
        # city streaming past; streetlights sweep across both; the car pulls away before the last chorus
        drive0 = max(walk0 + 8.0, DRIVE_FROM)
        drive1 = ch[3][0] - 3.0
        back = ch[3][0] - 0.3
        s.show(girl, 0.8, walk0, gx_home, y, enter="left", enter_s=1.2, hits=on_hits(ch[0][0], ch[0][1], 0)
               + on_hits(ch[1][0], ch[1][1], 0) + on_hits(ch[2][0], ch[2][1], 0), amp=2, z=20)
        s.glide(girl, [(walk0, gx_home, y), (walk0 + 5.0, gx_visit, y)], z=20)
        s.show(girl, walk0 + 5.0, drive0, gx_visit, y, enter=None, hits=on_hits(walk0 + 5, drive0, 0), amp=1, z=20)
        s.glide(girl, [(drive1 + 1.0, gx_visit, y), (back, gx_home, y)], z=20)          # walks home after the ride
        s.show(girl, back, end, gx_home, y, enter=None, hits=on_hits(ch[3][0], ch[3][1], 0), amp=2,
               exit="left", exit_s=1.2, z=20)
        s.show(boy, 0.8, walk0 + 4.0, bx_home, y, enter="right", enter_s=1.2,
               hits=sum((on_hits(a, b, 1) for a, b in ch[:3]), []), amp=2, z=20)
        s.glide(boy, [(walk0 + 4.0, bx_home, y), (walk0 + 5.0, bx_visit, y)], z=20)
        s.show(boy, walk0 + 5.0, drive0, bx_visit, y, enter=None, hits=on_hits(walk0 + 5, drive0, 1), amp=1, z=20)
        s.show(boy, drive1 + 1.0, end, bx_home, y, enter="fade", hits=on_hits(ch[3][0], ch[3][1], 1), amp=2,
               exit="right", exit_s=1.2, z=20)
        s.on(R).twinkle(walk0 + 5, drive0, (GOLD, WHITE), count=6, z=3)

        car, cy = art(s, "car"), ry + 6
        s.glide(car, [(drive0 - 1.5, rx + 20, cy), (drive0, rx, cy)], z=24)               # pulls up, they get in
        s.show(car, drive0, drive1, rx, cy, enter=None, hits=c.beats_in(drive0, drive1)[::2], amp=1, z=24)
        s.glide(car, [(drive1, rx, cy), (drive1 + 1.0, rx + 22, cy)], z=24)               # and drives off
        dash = art(s, "dash")
        for t in c.beats_in(drive0, drive1 - 0.6):                                        # road markings rush by
            s.glide(dash, [(t, rx + 13, ry + 11), (t + 0.6, rx - 14, ry + 11)], z=22)
        s.show(art(s, "skyline"), drive0, drive1 + 1.0, lx, ly + 7, enter="fade", exit="fade", z=10)
        dot_cols = ("dot_gold", "dot_white", "dot_blue", "dot_gold", "dot_red")
        for k, t in enumerate(c.beats_in(drive0, drive1 - 1.4)):                          # city bokeh streams past
            for j in range(2):
                yy = ly - 9 + ((k * 7 + j * 11) % 12)
                s.on(L).glide(art(s, dot_cols[(k + j) % 5]), [(t + j * 0.3, 27, yy + 12), (t + j * 0.3 + 1.4, -2, yy + 12)], z=12)
        for t in c.bars_in(drive0, drive1 - 1.2)[::2]:                                    # streetlights sweep past
            s.glide(art(s, "streetlamp"), [(t, rx + 14, ly - 4), (t + 1.2, lx - 14, ly - 4)], z=26)
        s.on(R).twinkle(drive0, drive1, (GOLD, WHITE, ICE), count=4, z=3)

    # choruses: devil/halo swap owners each chorus; germ passed through the wall on patient zero
    for k, (a, z) in enumerate(ch):
        her_devil = k % 2 == 0
        for word, key in (("devil", "trident_s"), ("halo", "halo_s")):
            try:
                t = c.w(word, a)
            except KeyError:
                continue
            if t > z:
                continue
            on_her = (word == "devil") == her_devil
            x = gx_home if on_her else bx_home
            s.show(art(s, key), t, t + 2.8, x, ly - 12 + (2 if key == "halo_s" else 3), enter="top", exit="fade", z=24)
        try:
            t = c.w("party", a)
            if t < z:
                for m in (L, R):
                    s.on(m).twinkle(t, t + 2.5, (RED, GOLD, GREEN, WHITE), count=14, z=3)
        except KeyError:
            pass
        pzs = [t for w, t, _ in c.words if w.startswith("patient") and a <= t <= z]
        for i, t in enumerate(pzs):
            left_to_right = (k + i) % 2 == 0
            xa, xb = (gx_home + 6, bx_home - 6) if left_to_right else (bx_home - 6, gx_home + 6)
            s.glide(art(s, "germ_s"), [(t, xa, y - 4), (t + 0.9, (xa + xb) / 2, y - 9), (t + 1.8, xb, y - 4)], z=25)
            s.ring(t + 1.8, xb, y - 4, RED, r=10, width=2, dur=0.6)

    # verses: a heart ping-pongs over the wall, one hop per 2 bars
    marks = [t for a, z in ch for t in (a, z)]
    for a, b in zip(marks[1::2], marks[2::2]):
        if walk0 and a < walk0 < b:
            b = walk0 - 0.5
        bars = c.bars_in(a + 1, b)[::2]
        for i, (p, q) in enumerate(zip(bars, bars[1:])):
            xa, xb = (gx_home + 5, bx_home - 5) if i % 2 == 0 else (bx_home - 5, gx_home + 5)
            s.glide(art(s, "heart_s"), [(p, xa, y - 6), ((p + q) / 2, (xa + xb) / 2, y - 14), (q, xb, y - 6)], z=23)

    for t in [t for w, t, _ in c.words if w.startswith("bet")]:      # a card flips in each window
        for x in (lx + 7, rx - 7):
            s.flash([art(s, "card_back"), art(s, "card")], [t, t + 0.35], x, ly - 6, z=24, end=t + 2.0)
    for i, t in enumerate([t for w, t, _ in c.words if w.startswith("love")]):   # hearts from her to him
        if drive0 and drive0 <= t < drive1:      # in the car: a heart rises out of it
            s.glide(art(s, "heart"), [(t, rx - 2, ry + 2), (t + 2.4, rx + 1, ry - 16)], z=25)
            continue
        s.glide(art(s, "heart"), [(t, gx_home + 4, y - 6), (t + 1.2, (lx + rx) / 2, y - 12),
                                  (t + 2.4, bx_home - 4, y - 6)], z=25)
    fever = [t for w, t, _ in c.words if w.startswith("fever")]
    for t in fever:
        for m in (L, R):
            s.on(m).twinkle(t, t + 3, (RED, GOLD), count=12, z=3)
    # the end: a snowflake drifts from her window to his
    t = end - 10
    s.glide(art(s, "flake"), [(t, lx, ly - 4), (t + 5, (lx + rx) / 2, ly - 7), (t + 9, rx, ly - 4)], z=22)

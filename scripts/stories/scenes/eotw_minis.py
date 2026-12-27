"""The End Of The World - the two mini matrices as one stage (25x24 each): two birds and the heart between them.

    python matrix_scenes.py stories/scenes/eotw_minis.py SEQ --model "Matrix-mini-left,Matrix-mini-right" --out SEQ

One bird on each matrix; their heart floats back and forth over the gap. It cracks on 'love', the blue bird is left
alone when the other flies off, half a heart beats on each side in verse 3, tears fall on 'cry', and the key change is
the happy memory before the last goodbye.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from eotw_common import GOLD, ICE, ROSE, STEEL, T, TEAL, VIOLET, WHITE, beatpulse, fly, heart, img, line, tear, washes  # noqa: E402

PREFIX = "eotw_minis"
ROWS = {0: ["..bbb.....", ".bbwbb....", "obbkbb....", ".bbbbbb...", ".bccbbbb..", ".bcccbbbbb", "..cccbb.bb", "...y.y...."],
        1: ["..bbb.....", ".bbwbb....", "obbkbb..bb", ".bbbbbbbb.", ".bccbbbb..", ".bcccbbb..", "..cccbb...", "...y.y...."],
        2: ["..........", "..bbb.....", ".bbbbb....", "obbbbbb...", ".bcbbbbb..", ".bcccbbbbb", "..cccbb.bb", "...y.y...."]}


def perched(s, who, pose, flip):
    """pose 0 rest, 1 tail up (singing), 2 head down."""
    main, belly = {"blue": ((60, 140, 255), ICE), "pink": ((255, 90, 150), (255, 200, 215))}[who]
    pal = dict(b=main, c=belly, w=WHITE, k=(40, 40, 90), o=GOLD, y=GOLD)

    def f(d, im):
        for y, r in enumerate(ROWS[pose]):
            for x, ch in enumerate(r):
                if ch in pal:
                    d.point((9 - x if flip else x, y), fill=tuple(pal[ch]) + (255,))
    return img(s, f"{who}_{pose}_{int(flip)}", 10, 8, f)


def build(s):
    c = s.cues
    W, H = s.W, s.H
    end = c.duration - 0.2
    (lx, _), (rx, _) = s.center("Matrix-mini-left"), s.center("Matrix-mini-right")
    if lx > rx:
        lx, rx = rx, lx
    washes(s, [(0, (6, 8, 34)), (T["h1"], (34, 10, 44)), (T["v2"], (8, 30, 50)), (T["h2"], (34, 10, 44)),
               (T["wake"], (40, 24, 40)), (T["cant"], (6, 10, 40)), (T["v3"], (34, 6, 26)), (97.2, (14, 22, 50)),
               (T["key"], (64, 30, 50)), (T["h4"], (34, 10, 44)), (T["hush"], (6, 8, 34))], end)
    branch = img(s, "branch", 25, 4, lambda d, im: (line(d, [(0, 2), (24, 1)], (140, 90, 60)), line(d, [(5, 2), (3, 0)], (140, 90, 60)),
                                                    line(d, [(19, 1), (22, 3)], (140, 90, 60)),
                                                    d.point([(3, 0), (22, 3), (12, 2), (8, 1)], fill=(60, 190, 110, 255))))
    for x in (lx, rx):
        s.pic(branch, 0.4, end, x, H - 3, z=10, fade_in=1.0, fade_out=2.0)
    by = H - 9

    def sit(who, x, flip, t0, t1, sing=True, sad=False, fi=0.0, fo=0.0):
        ts = [t0] + (c.beats_in(t0 + 0.3, t1 - 0.4)[::2] if sing and not sad else []) + [t1]
        for k, (a, b) in enumerate(zip(ts, ts[1:])):
            s.pic(perched(s, who, 2 if sad else k % 2, flip), a, b, x, by, z=16, fade_in=fi if k == 0 else 0,
                  fade_out=fo if k == len(ts) - 2 else 0)

    # the birds face each other: blue on the left looking right, pink on the right looking left
    sit("blue", lx - 2, True, 0.6, T["love1"], fi=1.0)
    sit("pink", rx + 2, False, 0.6, T["love1"], fi=1.0)
    hs = heart(s, 1)
    stops = c.bars_in(6.0, T["love1"] - 1.0)
    pts = [(t, (lx if k % 2 == 0 else rx), 6) for k, t in enumerate(stops[::2])]
    if pts:
        for (a, xa, ya), (b, xb, yb) in zip(pts, pts[1:]):
            m = (a + b) / 2
            s.hold(hs, a, m, xa, ya, hits=c.beats_in(a + 0.2, m), amp=2, z=20)
            s.glide(hs, [(m, xa, ya), (b, xb, yb)], z=20)
        s.hold(hs, pts[-1][0], T["love1"], pts[-1][1], 6, hits=c.beats_in(pts[-1][0] + 0.2, T["love1"]), z=20)
    hx = pts[-1][1] if pts else lx
    s.ring(T["love1"], hx, 6, ROSE, r=14, width=2, dur=0.7, z=18)             # it breaks
    for side, dx in (("l", -3), ("r", 3)):
        s.glide(heart(s, 1, side), [(T["love1"], hx + dx * 0.6, 6), (T["love1"] + 0.8, hx + dx * 1.6, 7),
                                    (33.4, hx + dx * 2.4, H + 6)], z=20)
    sit("blue", lx - 2, True, T["love1"], T["v2"], sad=True)
    sit("pink", rx + 2, True, T["love1"], T["v2"], sad=True)                  # she turns away

    sit("blue", lx - 2, True, T["v2"], T["lost"])                              # the birds sing, notes flying up
    sit("pink", rx + 2, True, T["v2"], T["lost"])
    for k, t in enumerate(c.beats_in(T["birds"] - 0.2, 47.5)[::2]):
        n = img(s, f"note{k % 3}", 4, 6, lambda d, im: (line(d, [(3, 0), (3, 4)], (GOLD, TEAL, VIOLET)[k % 3]),
                                                        d.rectangle([1, 4, 3, 5], fill=(GOLD, TEAL, VIOLET)[k % 3] + (255,))))
        x = lx + 4 if k % 2 == 0 else rx - 6
        s.glide(n, [(t, x, by - 5), (t + 1.8, x + (3 if k % 4 < 2 else -3), -4)], z=18)
    fly(s, T["lost"], T["h2z"] - 0.2, (rx + 2, by - 3), (rx + 20, -6), (255, 90, 150), z=20)   # and one leaves
    sit("blue", lx - 2, True, T["lost"], T["wake"], sad=True)
    sit("blue", lx - 2, True, T["wake"], T["cant"])
    sit("blue", lx - 2, True, T["cant"], T["heart"], sad=True)
    for k, t in enumerate(c.bars_in(T["wake"], T["heart"] - 3)):              # leaves fall past the empty branch
        for x0, ph in ((rx - 8 + (k * 7) % 16, 0), (lx + 2 + (k * 5) % 9, 0.9)):
            leaf = img(s, f"leaf{k % 2}", 3, 2, lambda d, im: (line(d, [(0, k % 2), (2, 1 - k % 2)], (255, 150, 40)),
                                                               d.point((1, 0), fill=(255, 90, 40, 255))))
            s.glide(leaf, [(t + ph, x0, -2), (t + ph + 1.1, x0 + 4, 8), (t + ph + 2.2, x0 - 1, H - 5)], z=14)
    for side, x in (("l", lx), ("r", rx)):                                    # half a heart on each side, still beating
        beatpulse(s, heart(s, 1, side), heart(s, 1, side, (255, 190, 210)), T["heart"], T["eyes"], x + (3 if side == "l" else -3), 6)
        for t in c.beats_in(T["heart"], T["eyes"] - 0.8):
            s.ring(t, x + (3 if side == "l" else -3), 6, ROSE, r=9, width=1, dur=0.5, z=12)
    sit("blue", lx - 2, True, T["heart"], T["key"], sad=True)
    for k, t in enumerate(c.beats_in(T["eyes"], T["key"] - 1.0)):
        s.glide(tear(s, k % 3 == 0), [(t, lx - 7 + (k * 9) % 20, -4), (t + 1.0, lx - 7 + (k * 9) % 20, H - 5)], z=15)
        s.glide(tear(s, k % 3 == 1), [(t + 0.3, rx - 9 + (k * 7) % 20, -4), (t + 1.3, rx - 9 + (k * 7) % 20, H - 5)], z=15)

    sit("blue", lx - 2, True, T["key"], T["bye2"])                             # the memory: together again
    fly(s, T["key"], T["key"] + 1.6, (rx + 20, -4), (rx + 2, by - 3), (255, 90, 150), z=20)
    sit("pink", rx + 2, False, T["key"] + 1.6, T["bye2"])
    ks = [T["key"] + 0.6] + c.bars_in(T["key"] + 1.5, 139.2)
    for k, (a, b) in enumerate(zip(ks, ks[1:])):
        xa, xb = (lx, rx) if k % 2 == 0 else (rx, lx)
        s.glide(heart(s, 1), [(a, xa, 6), ((a + b) / 2, (xa + xb) / 2, 3), (b, xb, 6)], z=20)
    s.show(heart(s, 1), ks[-1], T["bye2"], lx if len(ks) % 2 else rx, 6, enter=None, hits=c.beats_in(ks[-1], T["bye2"]), z=20)
    s.twinkle(T["key"], T["h4"], (GOLD, ROSE, WHITE), count=5, z=5)
    s.show(heart(s, 1, "l"), T["bye2"], 150.5, lx, 6, enter="pop", exit="fade", exit_s=1.5, z=20)
    s.show(heart(s, 1, "r"), T["bye2"], 147.4, rx, 6, enter="pop", exit="fade", exit_s=1.5, z=20)
    fly(s, T["bye2"], 147.3, (rx + 2, by - 3), (rx + 22, -6), (255, 90, 150), z=21)
    sit("blue", lx - 2, True, T["bye2"], end, sad=True, fo=2.5)
    feather = img(s, "feather", 5, 3, lambda d, im: (line(d, [(0, 2), (4, 0)], (255, 150, 190)), line(d, [(1, 2), (3, 2)], (255, 90, 150))))
    for t0, x0 in ((T["swell"], rx), (T["outro"], lx + 6)):                    # one pink feather drifts down
        s.glide(feather, [(t0, x0 + 4, -3), (t0 + 2, x0 - 5, 4), (t0 + 4, x0 + 5, 10), (t0 + 6, x0 - 2, H - 6)], z=20)
    s.twinkle(T["hush"], end, (ICE, STEEL), count=3, z=4, fade=2.0)

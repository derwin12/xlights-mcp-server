"""The End Of The World - the mega trees: eight short pictures on the key words, over the trees' own effects.

    python matrix_scenes.py stories/scenes/eotw_tree.py SEQ --model "AA Mega Tree" --size 28x50 --overlay --out SEQ
    python matrix_scenes.py stories/scenes/eotw_tree.py SEQ --model "AAA Mega Super Tree" --size 32x75 --overlay --out SEQ

Pictures stay within the front half of the tree. The 75-row tree uses the second colour set.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from eotw_common import AMBER, GOLD, ICE, ROSE, STEEL, T, TEAL, VIOLET, WHITE, beatpulse, fly, heart, img, star, sun, tear  # noqa: E402

PREFIX = "eotw_tree"
WINS = [(T["sun"] - 0.6, 12.4), (T["sea"] - 0.5, 19.0), (T["birds"] - 0.4, 40.6), (T["stars"] - 0.4, 47.4),
        (T["morning"] - 0.6, 68.2), (T["heart"] - 0.5, 96.8), (T["eyes"] - 0.4, 103.4), (T["bye1"] - 0.5, 117.1),
        (T["bye2"] - 0.5, 148.2)]


def build(s):
    c = s.cues
    W, H = s.W, s.H
    alt = H > 60
    cx = W / 2
    Y = lambda v: v * H / 50                                                  # rows are laid out for the 50-row tree  # noqa: E731
    s.windows = [(round(a * 1000 / 25) * 25, round(b * 1000 / 25) * 25) for a, b in WINS]
    bg = [(60, 24, 30), (4, 30, 70), (10, 50, 90), (8, 6, 44), (70, 30, 40), (50, 4, 24), (10, 20, 60), (30, 10, 50), (30, 10, 50)]
    if alt:
        bg = [(50, 14, 60), (4, 44, 60), (30, 30, 90), (20, 6, 56), (60, 24, 70), (40, 6, 50), (6, 34, 56), (8, 16, 60), (8, 16, 60)]
    for (a, b), col in zip(WINS, bg):
        s.wash(a, b, col, z=0, fade_in=0.4, fade_out=0.4)
    for i in (0, 4):                                                          # sunrise, twice
        a, b = WINS[i]
        w = T["sun"] if i == 0 else T["morning"]
        s.glide(sun(s, 4 if W >= 32 else 3, rays=False), [(a, cx, H + 6), (w, cx, Y(18))], z=20)
        ts = [w] + c.beats_in(w + 0.2, b - 0.4) + [b]
        for k, (p, q) in enumerate(zip(ts, ts[1:])):
            s.pic(sun(s, 4 if W >= 32 else 3, rot=0.39 * (k % 2)), p, q, cx, Y(18), z=20, fade_out=0.35 if k == len(ts) - 2 else 0)
        s.ring(w, cx, Y(18), GOLD, r=H * 0.6, width=3, dur=1.0)
    a, b = WINS[1]                                                           # the tide climbing the tree
    import math
    tide = img(s, "tide", W, 22, lambda d, im: [
        (d.line([(x, 1 + round(1.4 * math.sin(x * 4 * math.pi / W)) + 1), (x, 21)], fill=(16, 100, 190, 255)),
         d.point((x, 1 + round(1.4 * math.sin(x * 4 * math.pi / W)) + 1), fill=WHITE + (255,))) for x in range(W)])
    for k, t in enumerate(c.beats_in(a + 0.1, b - 1.6)[::2]):
        s.glide(tide, [(t, cx, H + 12), (t + 0.9, cx, Y(30) - k * 2), (t + 1.7, cx, H + 12)], z=20 + k)
    a, b = WINS[2]
    for k in range(4):
        t = T["birds"] + k * 0.45
        y = Y(38 - k * 9)
        fly(s, t, min(b, t + 2.0), (-5, y), (W + 5, y - Y(12)), (WHITE, ICE, GOLD, TEAL)[k], z=20)
    a, b = WINS[3]
    for k, t in enumerate(c.beats_in(a + 0.2, b - 0.8) + [t + 0.29 for t in c.beats_in(a + 0.2, b - 1.2)]):
        s.show(star(s, k % 2 == 0, (ICE, GOLD, VIOLET)[k % 3]), t, b, cx - 6 + (k * 5) % 13, Y(5 + (k * 13) % 40),
               enter="pop", exit="fade", z=20)
    a, b = WINS[5]
    beatpulse(s, heart(s, 1, c=VIOLET if alt else ROSE), heart(s, 2 if W >= 32 else 1, c=(255, 150, 190)), a + 0.1, b, cx, Y(20))
    for t in c.beats_in(T["heart"], b - 0.6):
        s.ring(t, cx, Y(20), VIOLET if alt else ROSE, r=H * 0.4, width=2, dur=0.55)
    a, b = WINS[6]
    for k, t in enumerate(c.beats_in(a, b - 0.9)):
        for j in range(3):
            x, d = cx - 6 + (k * 5 + j * 4) % 13, j * 0.19
            s.glide(tear(s, j == 0), [(t + d, x, -4), (t + d + 0.8, x, H + 4)], z=20)
    for i, t in ((7, T["bye1"]), (8, T["bye2"])):                            # GOODBYE down the front, letter by letter
        a, b = WINS[i]
        step = 6 if H < 60 else 9
        y0 = H / 2 - step * 3
        for k, ch in enumerate("GOODBYE"):
            key = s.word(ch, WHITE, font=6 if H >= 60 else 5, shade=(TEAL if alt else ROSE))
            s.show(key, t + k * 0.12, b, cx, y0 + k * step, enter="fade", enter_s=0.2, exit="fade", exit_s=0.5, z=30)
        s.twinkle(a, b, (AMBER, STEEL), count=4, z=5)

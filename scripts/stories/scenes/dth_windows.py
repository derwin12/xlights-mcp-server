"""There I Ruined It 'Deck the Halls (War Pigs)' - the three windows, each its own story.

    python matrix_scenes.py stories/scenes/dth_windows.py SEQ --model "Window Frame-Upper-1 Matrix" --size 13x27 --out SEQ
    python matrix_scenes.py stories/scenes/dth_windows.py SEQ --model "Window Frame-Upper-3 Matrix" --size 17x27 --out SEQ
    python matrix_scenes.py stories/scenes/dth_windows.py SEQ --model "Matrix Seeds" --size 28x41 --out SEQ

  Upper-1  the iron candle: lit on the first riff hit, lightning flashing behind it in the intro and the shout; the
           flame changes colour per part (brass, violet, holly, rust), flares on 'fire', smoke at the end
  Upper-3  the flying-V on its stand, hopping on the beats; notes float out on 'carol' and the fa-la-las; frost
           creeps up the glass in The Christmas Song and Jack Frost's flake lands on 'frost'
  Seeds    the hall's Christmas tree getting decked: every sung word of the stanza hangs another bauble, its lights
           blink on each fa / la, a lightning-bolt star on the shout, chestnuts and the igloo below it at the end
"""
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import dth_common as DC  # noqa: E402
from dth_common import (BRASS, HOLLY, NIGHT, PURPLE, RUST, STEEL, VIOLET, WHITE, WINE, art, lightning_pic, part,  # noqa: E402
                        sky, times)


def model_arg():
    return sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else ""


M = model_arg()
KIND = "candle" if "Upper-1" in M else "guitar" if "Upper-3" in M else "tree"
PREFIX = f"dth_win_{KIND}"


def build(s):
    {"candle": candle, "guitar": guitar, "tree": tree}[KIND](s)


def candle(s):
    c = s.cues
    W, H = s.W, s.H
    X, end = W / 2, c.duration - 0.2
    s.pic(sky(s, "wc", NIGHT, (30, 8, 40)), 0.15, end, X, H / 2, fade_in=0.4, fade_out=0.2, z=1)

    def body(d, im):
        d.rectangle([4, 10, 8, 22], fill=(235, 230, 215, 255))
        d.rectangle([2, 23, 10, 24], fill=(60, 60, 70, 255))
        d.rectangle([5, 25, 7, 26], fill=(60, 60, 70, 255))
    cb = s.drawn("dth_wc_body", W, H, body)
    s.pic(cb, 0.15, end, X, H / 2, fade_in=0.4, fade_out=0.2, z=10)

    def flame(col, k):
        def draw(d, im):
            h = 5 + k
            for y in range(h):
                w = 1 if y < 2 else 2 if y < h - 1 else 1
                cc = WHITE if y >= h - 2 else col
                d.rectangle([3 - w // 2, y, 3 + (w - 1) // 2 + (k % 2 if y > 1 else 0), y], fill=cc + (255,))
        return s.drawn(f"dth_wcf_{col[0]}_{col[1]}_{k}", 7, 8, draw)
    cols = {"intro": DC.YELLOW, "v1": BRASS, "hey": VIOLET, "fala": (120, 230, 90), "xs": DC.FLAME,
            "outro": VIOLET}
    for name, (a, b) in DC.PARTS:
        a = max(a, DC.RIFF[0])
        b = min(b, DC.FINAL)
        t, k = a, 0
        flare = times(s, "fire", a, b) + times(s, "lord", a, b)
        while t < b - 0.05:
            t1 = min(b, t + 0.2)
            big = any(f <= t < f + 1.2 for f in flare)
            s.pic(flame(cols[name], (k % 2) + (3 if big else 0)), t, t1, X, 6.5 - (1.5 if big else 0), z=12)
            t, k = t1, k + 1
    sm = s.drawn("dth_wc_smoke", 1, 1, lambda d, im: d.point((0, 0), fill=(150, 150, 160, 255)))
    for k in range(5):                                    # blown out on the last hit: a wisp of smoke
        t = DC.FINAL + k * 0.05
        s.glide(sm, [(t, X + (k % 2), 8), (t + 0.4, X - 1 + (k % 3), 2)], z=12)
    for j, t in enumerate(DC.RIFF + times(s, "oh", *part("hey")) + times(s, "lord", *part("hey"))
                          + times(s, "yeah", *part("hey"))):
        s.pic(lightning_pic(s, 9, H, 60 + j), t, t + 0.3, X + (3 if j % 2 else -3), H / 2, fade_out=0.12, z=5)
    s.twinkle(*part("xs"), (BRASS, WHITE), count=4, z=3)


def guitar(s):
    c = s.cues
    W, H = s.W, s.H
    X, end = W / 2, c.duration - 0.2
    s.pic(sky(s, "wg", (16, 4, 30), (50, 10, 60)), 0.15, end, X, H / 2, fade_in=0.4, fade_out=0.2, z=1)
    g = art(s, "guitar")
    gw, gh = s.size(g)
    stand = s.drawn("dth_wg_stand", 7, 3, lambda d, im: (d.line([(0, 2), (3, 0), (6, 2)], fill=(90, 90, 100, 255))))
    s.pic(stand, 0.15, end, X, H - 2, fade_in=0.4, fade_out=0.2, z=9)
    s.show(g, 0.15, DC.FINAL, X, H - 3 - gh / 2, enter="fade", exit=None,
           hits=c.beats_in(0.6, DC.HITS[0])[::2] + DC.HITS[::2], amp=1, z=10)
    DC.smash(s, "guitar", DC.FINAL, X, H - 3 - gh / 2, spread=13, dur=end - DC.FINAL)
    DC.sparks(s, DC.FINAL, X, H - 3 - gh / 2, n=8, spread=8, dur=end - DC.FINAL, seed=8)
    nt = art(s, "note")
    for t in times(s, "carol", 0, 99) + times(s, "fa", 0, 99):
        s.glide(nt, [(t, X + 2, H * 0.45), (t + 1.4, X + 5, -4)], z=14)
    a, b = part("xs")
    for k in range(10):                                   # frost creeps up the glass
        p = a + k * (b - a) / 10
        h = round(2 + k * 1.2)
        fr = s.drawn(f"dth_wg_frost{h}", W, h, lambda d, im, h=h: [
            d.point((x, y), fill=(200, 230, 255, 255)) for x in range(W) for y in range(h)
            if random.Random(x * 31 + y * 7).random() < 0.45 - 0.3 * y / max(1, h)])
        s.pic(fr, p, b if k == 9 else a + (k + 1) * (b - a) / 10, X, H - h / 2, fade_out=0.4 if k == 9 else 0, z=8)
    for t in times(s, "frost", a, b):
        s.show(art(s, "flake"), t, t + 2.5, X, H * 0.3, enter="top", exit="fade", z=20)
    for j, t in enumerate(DC.RIFF):
        s.wash(t, t + 0.15, VIOLET, z=3, fade_out=0.1)


def tree(s):
    c = s.cues
    W, H = s.W, s.H
    X, end = W / 2, c.duration - 0.2
    th = round(H * 0.72)
    top = round(H * 0.1)
    base = top + th

    def tree_draw(d, im):
        for y in range(th):
            hw = 1 + y * (W * 0.42) / th
            col = HOLLY if (y // 3) % 2 else DC.DHOLLY
            d.line([(X - hw, top + y), (X + hw, top + y)], fill=col + (255,))
        d.rectangle([X - 2, base, X + 1, base + 3], fill=(90, 50, 20, 255))
    tr = s.drawn(f"dth_ws_tree{W}x{H}", W, H, tree_draw)
    s.pic(sky(s, "ws", (12, 4, 24), (30, 10, 40)), 0.15, end, X, H / 2, fade_in=0.4, fade_out=0.8, z=1)
    s.pic(tr, 0.15, end, X, H / 2, fade_in=1.5, fade_out=0.8, z=5)

    # spots for baubles inside the cone
    rnd = random.Random(12)
    spots = []
    for k in range(40):
        y = top + 4 + rnd.random() * (th - 6)
        hw = (y - top) * (W * 0.42) / th - 1
        spots.append((round(X + rnd.uniform(-hw, hw)), round(y)))
    cols = [DC.RED, BRASS, VIOLET, WHITE, STEEL, RUST]
    a, b = part("v1")
    words = [t for _, t, _ in c.words if a <= t < b]
    bau = {}
    for i, t in enumerate(words):
        col = cols[i % len(cols)]
        key = s.drawn(f"dth_ws_b{col[0]}_{col[1]}", 2, 2, lambda d, im, col=col: d.rectangle([0, 0, 1, 1],
                                                                                          fill=col + (255,)))
        bau[i] = (key, spots[i])
        x, y = spots[i]
        s.pic(key, t, t + 0.15, x, y, scale=(10, 140), z=10)
        s.pic(key, t + 0.15, part("fala")[1], x, y, z=10)
    # the lights blink on each fa / la
    fa, fb = part("fala")
    syl = sorted(times(s, "fa", fa, fb) + times(s, "la", fa, fb))
    for j, t in enumerate(syl):
        nxt = syl[j + 1] if j + 1 < len(syl) else fb
        for i in range(len(bau)):
            if (i + j) % 3 == 0:
                x, y = bau[i][1]
                lit = s.drawn("dth_ws_lit", 2, 2, lambda d, im: d.rectangle([0, 0, 1, 1], fill=(255, 255, 255, 255)))
                s.pic(lit, t, min(nxt, t + 0.3), x, y, z=12)
    # the lightning-bolt star on the shout, kept to the end
    ha, hb = part("hey")
    star = art(s, "bolt")
    sw, sh = s.size(star)
    s.show(star, ha, end, X, top - 1 + sh / 2 - 3, enter="pop", exit="fade", exit_s=0.8, z=14)
    for t in times(s, "oh", ha, hb) + times(s, "lord", ha, hb) + times(s, "yeah", ha, hb):
        s.ring(t, X, top + 2, VIOLET, r=W * 0.8, width=1, dur=0.45, z=15)
    # the Christmas Song: baubles stay, chestnuts on the floor, the igloo, snow
    xa, xb = part("xs")
    for i, (key, (x, y)) in bau.items():
        s.pic(key, fb, end, x, y, fade_out=0.8, z=10)
    nut = art(s, "chestnut")
    for k, t in enumerate(times(s, "chestnut", xa, xb) + times(s, "roast", xa, xb)):
        x = 5 + k * 7
        s.show(nut, t, xb, x, H - 3, enter="bottom", exit="fade", hits=c.beats_in(t + 0.5, xb - 0.5)[::2], z=16)
    for t in times(s, "eskimo", xa, xb):
        ig = art(s, "igloo")
        iw, ih = s.size(ig)
        s.show(ig, t, end, W - iw / 2 - 1, H - ih / 2, enter="right", exit="fade", z=17)
    s.snow(times(s, "frost", xa, xb)[0] if times(s, "frost", xa, xb) else xa, end, count=5, speed=8, z=18)

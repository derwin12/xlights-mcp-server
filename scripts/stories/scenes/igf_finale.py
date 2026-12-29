"""I Gotta Feeling (2026) - the big finish on the mega trees and the minis (user 2026-12-20: the Christmas tree at the
end "more spectacular ... bigger and wider", and the balloons ran "far too long to end the song" on the minis).

    python matrix_scenes.py stories/scenes/igf_finale.py SEQ --model "AA Mega Super Tree" --size 32x75 --overlay --out SEQ
    python matrix_scenes.py stories/scenes/igf_finale.py SEQ --model "AA Mega Tree" --size 28x50 --overlay --out SEQ
    python matrix_scenes.py stories/scenes/igf_finale.py SEQ --model "Matrix-mini-left,Matrix-mini-right" --overlay --out SEQ
    python matrix_scenes.py stories/scenes/igf_finale.py SEQ --model "Mega Super Star" --size 30x30 --overlay --out SEQ   (+ "Mega Star")
    python fit_story_pictures.py SEQ --models "AA Mega Super Tree" "AA Mega Tree" "Matrix-mini-left" "Matrix-mini-right"

Run after igf_tree*.py and igf_minis.py; it only clears its own time at the end. Re-runnable.
Trees  the WHOLE cone is the Christmas tree (all strings, top to bottom, wraps seamlessly): it grows a tier every two
       beats from 226.1, lights up on the last 'night' (234.62), garlands chase and baubles change on the beats; gold on 'woo'
Minis  218.0 the balloons let go; 219.9 party poppers fire confetti; 227.4 a snowman is built in each window, a piece
       per bar; from the last 'night' both dance under party lights with the snow falling
"""

import math
import random
import sys
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from igf_common import BEAT, CYAN, GOLD, GREEN, HOOKS, MAGENTA, NEON, RED, WHITE, nights  # noqa: E402
from igf_minis import balloon  # noqa: E402

PREFIX = "igf_finale"
T_TREE, T_GO, T_POP, T_SNOW = 226.1, 218.0, 219.9, 227.4
WOO = 239.8
ORANGE, SNOW, SHADE, ARM = (255, 120, 0), (235, 242, 255), (150, 180, 235), (190, 110, 40)


POS = {}


def full(s, name, im):
    """s.image crops to the drawn part; remember where its centre was so it lands where it was drawn."""
    x0, y0, x1, y1 = im.getbbox() or (0, 0, im.width, im.height)
    key = s.image(name, im)
    POS[key] = ((x0 + x1 - im.width) / 2, (y0 + y1 - im.height) / 2) if s.size(key) != im.size else (0, 0)
    return key


def c4(c, k=1.0):
    return tuple(min(255, int(v * k)) for v in c[:3]) + (255,)


# ------------------------------------------------------------------------------------------------ the mega trees
TIERS = 7


def tree(s, name, shown, lit, phase, gold, swap):
    """The whole-cone tree: `shown` tiers from the bottom; lit = lights on; phase moves the garland lights."""
    W, H = s.W, s.H
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    px = im.load()
    top = 5 if H >= 70 else 4                      # the gold crown under the star
    th = (H - top) / TIERS
    tip = max(2, round(th * 0.3))                  # how far the bough points hang down
    for y in range(H):
        for x in range(W):
            point = tip * (1 - abs((x % 4) - 1.5) / 1.5)       # 4-string scallops: 32 and 28 both wrap
            v = (y - top + tip - point) / th
            k = math.floor(v)
            if v < 0 or (TIERS - 1 - min(k, TIERS - 1)) >= shown:
                continue
            f = v - k if k < TIERS else 1.0
            g = (0.28 + 0.72 * f) * (1.0 if lit else 0.6)      # each tier: deep shade -> bright tips
            px[x, y] = (int(20 * g), int(200 * g), int(50 * g), 255)
    bottom = H - shown * th
    cols = (GOLD, WHITE, GOLD, (255, 150, 0)) if gold else ((RED, GOLD, CYAN, MAGENTA), (WHITE, RED, GOLD, NEON))[swap]
    d = -1 if swap else 1
    # garlands: draped swags, on every other tier (more looks like a net); baubles on all of them
    bh, span = (4 if H >= 70 else 3), (8 if W % 8 == 0 else 7)
    d = -1 if swap else 1
    for k in range(TIERS):
        y0 = top + k * th + th * 0.12
        if y0 < bottom - 1:
            continue
        sh = (k % 4 // 2 if k % 2 == 0 else (k + 1) % 4 // 2) * (span // 2)
        for x in range(W if k % 2 == 0 else 0):
            u = ((x + sh) % span + 0.5) / span
            y = round(y0 + th * 0.38 * 4 * u * (1 - u))
            on = (d * x + phase) % 4 == 0
            rope = (RED if swap else GOLD) if lit else (110, 80, 20)
            for yy in ((y, y + 1) if H >= 70 else (y,)):
                if 0 <= yy < H:
                    px[x, yy] = c4(WHITE if lit and on else rope, 1 if lit or not on else 1.6)
        for j in range(W // span):
            x0 = j * span - sh + span // 2 - 1
            yb = round(y0 + th * 0.38) + 2
            col = cols[(j + k + phase // 2) % 4]
            for yy in range(bh):
                for xx in range(2):
                    if yb + yy < H:
                        px[(x0 + xx) % W, yb + yy] = c4(col, 1 if lit else 0.45)
            if lit:
                px[x0 % W, yb] = c4(WHITE)
    if shown >= TIERS:
        for y in range(top):
            for x in range(W):
                px[x, y] = c4(GOLD if (x + phase) % 4 else WHITE, 1 if lit else 0.35)
    return full(s, name, im)


def build_tree(s):
    c = s.cues
    end = c.duration - 0.2
    W, H = s.W, s.H
    cx = W / 2
    swap = int(H < 70)
    lit = nights(s, *HOOKS[-1])[-1]
    s.wash(T_TREE, end, (4, 6, 30), z=0, fade_in=0.2)
    s.twinkle(T_TREE, lit, (WHITE, (255, 230, 160)), count=12, steps=24, z=1)
    s.snow(T_TREE, lit, count=8 if not swap else 6, speed=10, z=2)
    # growing: a tier every two beats
    grow = c.beats_in(T_TREE + 0.2, lit)[::2][:TIERS]
    for k, (p, q) in enumerate(zip(grow, grow[1:] + [lit])):
        half = [p] + c.beats_in(p + 0.1, q - 0.1) + [q]
        for j, (u, v) in enumerate(zip(half, half[1:])):
            key = tree(s, f"grow{W}_{k + 1}_{j}", k + 1, False, k * 2 + j, False, swap)
            s.pic(key, u, v, cx + POS[key][0], H / 2 + POS[key][1], z=10)
        y = H - (k + 1) * H / TIERS
        s.ring(p, cx, max(2, y), (GOLD, RED, NEON)[k % 3], r=H * 0.22, width=2, dur=0.5, z=20)
    # the switch-on
    s.wash(lit, lit + 0.2, WHITE, z=40, fade_out=0.15)
    for k, col in enumerate((GOLD, WHITE, RED, NEON)):
        s.ring(lit + 0.1 + k * 0.2, cx, 3, col, r=H * 1.1, width=4, dur=1.0, z=30)
    beats = [lit] + c.beats_in(lit + 0.1, end - 0.1) + [end]
    n = 0
    for p, q in zip(beats, beats[1:]):
        m = (p + q) / 2
        for u, v in ((p, m), (m, q)):              # lights step twice a beat
            gold = u >= WOO - 0.05
            s.pic(tree(s, f"lit{W}_{int(gold)}_{n % 8}", TIERS, True, n % 8, gold, swap), u, v, cx, H / 2, z=10)
            n += 1
    s.twinkle(lit, end, (WHITE, GOLD), count=14, steps=10, z=12)
    for k, t in enumerate(c.bars_in(lit + 1.5, end - 0.8)):          # a wave of light down the tree on every bar
        s.ring(t, cx, 3, (GOLD, WHITE, RED)[k % 3], r=H * 1.1, width=3, dur=1.0, z=30)
    for k, col in enumerate((GOLD, WHITE, GOLD)):  # 'woo hoo'
        s.ring(WOO + k * 0.25, cx, H / 2, col, r=H * 0.7, width=3, dur=0.8, z=31)
    s.windows = [(T_TREE, c.duration)]


# ------------------------------------------------------------------------------------------------ the minis
MW, MH = 25, 24
CONF = (RED, GOLD, NEON, CYAN, MAGENTA, WHITE)


def popper(s, side, recoil):
    """A striped party popper in the window's outer bottom corner, mouth up and inward."""
    im = Image.new("RGBA", (MW, MH), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    o = 1 if recoil else 0
    body, stripe = ((RED, GOLD), (MAGENTA, CYAN))[side]
    d.polygon([(0, 23), (4 - o, 13 + o), (10 - o, 19 + o)], fill=c4(body))
    d.line([(2, 19), (5, 21)], fill=c4(stripe))
    d.line([(3 - o, 16 + o), (8 - o, 20 + o)], fill=c4(stripe))
    d.line([(4 - o, 13 + o), (10 - o, 19 + o)], fill=c4(WHITE))
    if side:
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
    return full(s, f"popper{side}{o}", im)


def confetti(s, side, shot, age, big):
    """Confetti `age` seconds after a shot: thrown up and in, then drifting down."""
    r = random.Random(shot * 31 + side * 7)
    im = Image.new("RGBA", (MW, MH), (0, 0, 0, 0))
    px = im.load()
    for i in range(60 if big else 40):
        vx, vy = r.uniform(-8, 46), r.uniform(8, 60)
        drag = (1 - math.exp(-2.6 * age)) / 2.6
        x = 8 + vx * drag
        y = 15 - vy * drag + 5 * age * age
        x, y = round(x), round(y)
        col = CONF[(i + shot) % 6]
        for dx, dy in ((0, 0), ((1, 0), (0, 1))[(i + int(age * 10)) % 2]):     # flutters
            if 0 <= x + dx < MW and 0 <= y + dy < MH:
                px[x + dx, y + dy] = c4(col)
    if side:
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
    return full(s, f"conf{side}_{shot}_{round(age * 1000)}", im)


def snowman(s, side, parts, drop=0, pose=0, bulbs=-1):
    """parts 1 base, 2 body, 3 head, 4 hat + scarf + arms; drop = how far above its place the newest part is."""
    im = Image.new("RGBA", (MW, MH), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    hop = 1 if pose in (1, 3) else 0
    lean = {0: 0, 1: 1, 2: 0, 3: -1}[pose]
    hatc, scarf = ((RED, GREEN), (MAGENTA, CYAN))[side]

    def off(n):
        return -drop if n == parts else 0
    for n, (x0, y0, x1, y1) in enumerate(((6, 15, 18, 25), (7, 10, 17, 18)), 1):
        if parts >= n:
            o = off(n) - (hop if n > 1 else 0)
            dx = lean if n > 1 else 0
            d.ellipse([x0 + dx, y0 + o, x1 + dx, y1 + o], fill=c4(SHADE))
            d.ellipse([x0 + 1 + dx, y0 + o, x1 + dx - 1, y1 - 1 + o], fill=c4(SNOW))
    if parts >= 4:
        o = off(4) - hop
        for y in (14, 17):
            d.point((12 + lean, y + o), fill=c4(hatc))
        up = pose % 2 == 0
        for sgn, hi in ((-1, up), (1, not up)):     # arms: one up, one out, swapping on the beats
            x = 12 + lean + sgn * 5
            d.line([(x, 13 + o), (x + sgn * 4, (8 if hi else 15) + o)], fill=c4(ARM))
            if pose >= 0 and bulbs >= 0:            # a glow in each mitten
                d.rectangle([x + sgn * 4 - 1, (7 if hi else 15) + o, x + sgn * 4, (8 if hi else 16) + o],
                            fill=c4(scarf))
    if parts >= 3:
        o = off(3) - hop
        x = 12 + 2 * lean
        d.ellipse([x - 5, 3 + o, x + 5, 11 + o], fill=c4(SNOW))
        for ex in (-2, 2):
            d.line([(x + ex, 5 + o), (x + ex, 6 + o)], fill=c4((20, 60, 255)))
        d.line([(x, 7 + o), (x + (2 if side == 0 else -2), 7 + o)], fill=c4(ORANGE))
        d.line([(x - 1, 9 + o), (x + 1, 9 + o)], fill=c4(RED))
        for ex in (-2, 2):
            d.point((x + ex, 8 + o), fill=c4(RED))
    if parts >= 4:
        o = off(4) - hop
        x = 12 + 2 * lean
        d.line([(x - 4, 11 + o), (x + 4, 11 + o)], fill=c4(scarf))
        d.line([(x + 3, 12 + o), (x + 3, 13 + o)], fill=c4(scarf))
        if side == 0:                               # party hat / bobble hat
            d.polygon([(x - 3, 3 + o), (x + 3, 3 + o), (x, o)], fill=c4(hatc))
            d.line([(x - 3, 3 + o), (x + 3, 3 + o)], fill=c4(GOLD))
        else:
            d.rectangle([x - 4, 2 + o, x + 4, 3 + o], fill=c4(hatc))
            d.rectangle([x - 3, 1 + o, x + 3, 1 + o], fill=c4(CYAN))
            d.point((x, o), fill=c4(WHITE))
    if bulbs >= 0:                                  # party lights down both sides of the window
        for i, y in enumerate(range(1, MH, 4)):
            for x, k in ((0, 0), (MW - 2, 2)):
                d.rectangle([x, y, x + 1, y + 1], fill=c4(CONF[(i + k + bulbs) % 5]))
    return full(s, f"snowman{side}_{parts}_{drop}_{pose}_{bulbs}", im)


def build_minis(s):
    c = s.cues
    end = c.duration - 0.2
    last = nights(s, *HOOKS[-1])[-1]
    sts = [s.on("Matrix-mini-left"), s.on("Matrix-mini-right")]
    ctr = [s.center("Matrix-mini-left"), s.center("Matrix-mini-right")]
    bunch = [(-6, -4, 10), (-2, -7, 13), (2, -5, 11), (6, -3, 9), (0, -1, 7)]
    shots = c.beats_in(T_POP - 0.05, T_SNOW - 0.4)[::2]
    big = min(shots, key=lambda t: abs(t - nights(s, *HOOKS[-1])[-2]))
    for side, (st, (x0, y0)) in enumerate(zip(sts, ctr)):
        def put(key, a, b, z=20, **kw):
            s.pic(key, a, b, x0 + POS[key][0], y0 + POS[key][1], z=z, **kw)
        st.windows = [(T_GO, c.duration)]
        # the balloons let go
        st.wash(T_GO, T_SNOW, (20, 6, 44), z=0)
        st.twinkle(T_POP, T_SNOW, ((GOLD, MAGENTA), (CYAN, GOLD))[side], count=5, steps=20, z=1)
        for i, (dx, dy, ln) in enumerate(bunch):
            key = balloon(s, (GOLD, WHITE, RED, GREEN, MAGENTA)[(i + side) % 5], ln)
            y = y0 + 15 - s.size(key)[1] / 2 + dy
            t = T_GO + i * 0.12
            if i:
                s.pic(key, T_GO, t, x0 + dx, y, z=20 + i)
            s.pic(key, t, T_POP, x0 + dx, y, to=(x0 + dx + i - 2, y - 34), z=20 + i)
        # party poppers: the windows take turns, both together on the 'night'
        mine = [(n, t) for n, t in enumerate(shots) if n % 2 == side or t == big]
        marks = [T_POP] + [t for _, t in mine]
        for a, b in zip(marks, marks[1:] + [T_SNOW]):
            fired = a if a in [t for _, t in mine] else None
            if b - a < 0.05:
                continue
            if fired:
                put(popper(s, side, 1), a, a + 0.15, z=24)
                put(popper(s, side, 0), a + 0.15, b, z=24)
            else:
                put(popper(s, side, 0), a, b, z=24)
        for k, (n, t) in enumerate(mine):
            stop = min(T_SNOW, mine[k + 1][1] if k + 1 < len(mine) else T_SNOW, t + 2.0)
            u = t
            while u < stop - 0.03:
                v = min(u + 0.1, stop)
                put(confetti(s, side, n, round(u - t + 0.05, 3), t == big), u, v, z=22)
                u = v
            st.ring(t, (MW - 5) if side else 5, 16, (GOLD, WHITE)[n % 2], r=9, width=2, dur=0.35, z=26)
        # the snowmen: a piece per bar
        st.wash(T_SNOW, end, (4, 12, 48), z=0)
        st.snow(T_SNOW, end, count=6, speed=8, z=1)
        bars = c.bars_in(T_SNOW - 0.1, last - 0.5)[:4]
        for k, (p, q) in enumerate(zip(bars, bars[1:] + [last])):
            u = p
            for dr in (16, 9, 3):
                put(snowman(s, side, k + 1, drop=dr), u, u + 0.075)
                u += 0.075
            put(snowman(s, side, k + 1), u, q)
        # they dance
        st.wash(last, last + 0.2, WHITE, z=40, fade_out=0.15)
        beats = [last] + c.beats_in(last + 0.1, end - 0.1) + [end]
        for k, (u, v) in enumerate(zip(beats, beats[1:])):
            put(snowman(s, side, 4, pose=(k + 2 * side) % 4, bulbs=k % 5), u, v)
        for k, t in enumerate([last + 0.1] + c.bars_in(last + 1, end - 0.6) + [WOO]):
            st.ring(t, MW / 2, MH / 2, (GOLD, RED, CYAN, MAGENTA)[(k + side) % 4], r=20, width=2, dur=0.6, z=10)


def build_star(s):
    """The tree toppers: solid gold from the switch-on, sparkling, a white burst per bar and on 'woo hoo'."""
    c = s.cues
    end = c.duration - 0.2
    lit = nights(s, *HOOKS[-1])[-1]
    s.wash(lit, lit + 0.3, WHITE, z=40, fade_out=0.2)
    s.wash(lit, c.duration, GOLD, z=0)
    s.twinkle(lit, end, (WHITE, (255, 150, 0)), count=12, steps=10, z=5)
    for t in c.bars_in(lit + 1.5, end - 0.8) + [WOO, WOO + 0.3]:
        s.ring(t, s.W / 2, s.H / 2, WHITE, r=s.W * 0.7, width=4, dur=0.6, z=20)
    s.windows = [(lit, c.duration)]


def build(s):
    (build_minis if hasattr(s, "places") else build_star if s.W == s.H else build_tree)(s)

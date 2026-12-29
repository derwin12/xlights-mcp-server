"""Shared parts, colours and drawn pixel art for Gummibar 'Ring The Bells' (YouTube qCRWmMSyaWk, an animated
Christmas card, 183 s; the music fades out by 165 - the audio is cut at 166 before the end card).
Video on Matrix Garage Left; every other matrix carries its own story.

User 2026-12-16: "a colorful sequence". The video: a starry night with string lights, then a candy village in the
snow - gingerbread men, candy canes, lollipops, gumdrops, presents, a rainbow light-up dance floor, a candy-cane
tunnel, a Christmas tree, a giant gold bell with a red bow, fireworks. Our look: candy rainbow (gummy green, candy
pink, cyan, purple, lemon, orange) with Christmas red / white. All objects and gingerbread men - no likeness of the
video's mascot (the sequence is shared).

  intro  0-7.6       string lights on a starry night
  v1     7.6-30.8    the jump-along verse ('jump' ... 'ring those bells')
  ch1    30.8-47.2   'hey hey hey' -> the title hook, 'ding ding ding'
  v2     47.2-76.9   reach / stretch / 'touch the star' / 'twinkle' / shake / stomp / dance / 'one two three'
  pre1   76.9-90.4   the jump run into the hook
  ch2    90.4-103.3
  br     103.3-128.9 slide down the snowy hill / 'whee' / snowflakes / left-left-left right-right-right / clap /
                     touch your toes / wiggle your nose
  pre2   128.9-136.9 call and response ('can you jump' / 'ring' / 'reach')
  ch3    136.9-157.3 the last hook, 'merry' at 153.4
  outro  157.3-166   the music rings out
Hook words (from the "Lyrics" track): 'ring', 'bells', 'ding', 'hey', 'jump', 'star', 'slide', 'snowflakes', 'clap'.
"""
import math
import random
import sys
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))

WHITE, GOLD, GOLD_D = (255, 255, 255), (255, 200, 30), (170, 110, 10)
GREEN, PINK, CYAN = (48, 224, 32), (255, 32, 144), (0, 224, 255)
PURPLE, LEMON, ORANGE = (128, 32, 255), (255, 224, 32), (255, 128, 0)
RED, BLUE, ICE = (240, 16, 32), (16, 96, 255), (170, 225, 255)
GINGER, GINGER_D, ICING = (190, 100, 40), (120, 60, 20), (255, 250, 240)
NIGHT, SNOW = (6, 8, 40), (225, 235, 255)
RAINBOW = (RED, ORANGE, LEMON, GREEN, CYAN, BLUE, PURPLE, PINK)

from song_palette import load as _load_palette  # noqa: E402
STORY = "F:/ShowFolderAI/Gummibar-Ring-The-Bells.story.json"
PALETTE = _load_palette(STORY)

PARTS = [("intro", (0.0, 7.6)), ("v1", (7.6, 30.8)), ("ch1", (30.8, 47.2)), ("v2", (47.2, 76.9)),
         ("pre1", (76.9, 90.4)), ("ch2", (90.4, 103.3)), ("br", (103.3, 128.9)), ("pre2", (128.9, 136.9)),
         ("ch3", (136.9, 157.3)), ("outro", (157.3, 166.0))]
KIND = {"intro": "intro", "v1": "verse", "v2": "verse", "pre1": "pre", "pre2": "pre", "br": "bridge",
        "ch1": "chorus", "ch2": "chorus", "ch3": "chorus", "outro": "outro"}
COLS = {"intro": (LEMON, CYAN), "v1": (GREEN, PINK), "ch1": (RED, LEMON), "v2": (CYAN, PURPLE),
        "pre1": (ORANGE, GREEN), "ch2": (PINK, CYAN), "br": (ICE, PURPLE), "pre2": (LEMON, PINK),
        "ch3": (GREEN, RED), "outro": (GOLD, PINK)}
DROPS = [31.13, 90.77, 136.9]                     # the first 'hey' of each hook, the last hook's first 'jump'
BIG_DROPS = DROPS
SPANS = [(30.8, 47.2), (90.4, 103.3), (136.9, 157.3)]                       # the hook runs (--chorus)
MUSIC_END = 165.0


def part(name):
    return dict(PARTS)[name]


def part_of(t):
    for name, (a, b) in PARTS:
        if a <= t < b:
            return name
    return "outro"


def kind_of(t):
    return KIND[part_of(t)]


def times(s, prefix, t0=0.0, t1=1e9):
    return [t for w, t, _ in s.cues.words if w.startswith(prefix) and t0 <= t < t1]


def first(s, prefix, t0=0.0, t1=1e9, default=None):
    tt = times(s, prefix, t0, t1)
    return tt[0] if tt else default


def bars(s, a, b):
    """Downbeats: every 4th beat counted from the nearest hook start before a (or the first one)."""
    beats = s.cues.beats
    anchor = max([d for d in DROPS if d <= a + 0.05] or [DROPS[0]])
    i0 = min(range(len(beats)), key=lambda i: abs(beats[i] - anchor))
    return [t for i, t in enumerate(beats) if (i - i0) % 4 == 0 and a - 0.05 <= t < b]


def beats(s, a, b):
    return s.cues.beats_in(a, b)


def hooks(s, a=0.0, b=1e9):
    """The title-hook hits: every 'ring', 'bells' and 'ding'."""
    return sorted(times(s, "ring", a, b) + times(s, "bells", a, b) + times(s, "ding", a, b))


def mix(c0, c1, k):
    return tuple(round(x + (y - x) * k) for x, y in zip(c0, c1))


def dim(c, k):
    return tuple(round(x * k) for x in c)


def _px(d, x, y, c):
    d.point((x, y), fill=tuple(c) + (255,))


def frames(s, fn, a, b, x, y, step=0.1, z=20, fade_out=0.0):
    t, k = a, 0
    while t < b - 0.02:
        q = min(b, t + step)
        s.pic(fn(k), t, q, x, y, z=z, fade_out=fade_out if q >= b - 0.02 else 0)
        t, k = q, k + 1


# ---------------------------------------------------------------- drawn pictures (PIL, any size)

def bell(s, w, tilt=0, col=GOLD, bow=RED, key="bell"):
    """The giant gold bell from the video: flared gold body, a red bow on top, the clapper swinging out; tilt
    -2..2 rocks it (a ding)."""
    h = round(w * 1.15)
    pad = max(2, w // 5)
    W2 = w + 2 * pad

    def draw(d, im):
        tmp = Image.new("RGBA", (W2, h), (0, 0, 0, 0))
        g = ImageDraw.Draw(tmp)
        cx = (w - 1) / 2
        top = round(h * 0.22)
        lip = round(h * 0.82)
        g.polygon([(cx - w * 0.2, top), (cx + w * 0.2, top), (cx + w * 0.32, lip - 3), (w - 1, lip),
                   (0, lip), (cx - w * 0.32, lip - 3)], fill=col + (255,))
        g.ellipse([cx - w * 0.22, top - w * 0.12, cx + w * 0.22, top + w * 0.14], fill=col + (255,))
        g.line([(0, lip), (w - 1, lip)], fill=GOLD_D + (255,))
        g.line([(cx - w * 0.12, top + 2), (cx - w * 0.22, lip - 4)], fill=(255, 240, 170, 255))   # shine
        r = max(1, w * 0.09)
        g.ellipse([cx - r - tilt, lip - r + 2, cx + r - tilt, lip + r + 2], fill=GOLD_D + (255,))  # clapper
        bw = max(2, w * 0.16)                                    # the bow: two loops + a knot
        g.polygon([(cx, 2), (cx - bw * 2, 0), (cx - bw * 2, bw * 1.6)], fill=bow + (255,))
        g.polygon([(cx, 2), (cx + bw * 2, 0), (cx + bw * 2, bw * 1.6)], fill=bow + (255,))
        g.rectangle([cx - 1, 0, cx + 1, 3], fill=bow + (255,))
        big = Image.new("RGBA", (W2, h), (0, 0, 0, 0))
        big.alpha_composite(tmp.crop((0, 0, w, h)), (pad, 0))
        im.alpha_composite(big.rotate(tilt * 9, resample=Image.NEAREST, center=(pad + cx, 1)))
    return s.drawn(f"g_{key}{w}_{tilt}{col[0]}{bow[1]}", W2, h, draw)


def cane(s, w, h, flip=False, key="cane"):
    """A red / white candy cane, hook at the top."""
    def draw(d, im):
        tmp = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        g = ImageDraw.Draw(tmp)
        t = max(2, w // 3)
        r = (w - 1) / 2
        g.arc([0, 0, w - 1, w - 1], 180, 360, fill=WHITE + (255,), width=t)
        g.rectangle([w - t, r, w - 1, h - 1], fill=WHITE + (255,))
        px = tmp.load()
        for y in range(h):
            for x in range(w):
                if px[x, y][3] and ((x + y) // 2) % 2 == 0:
                    px[x, y] = RED + (255,)
        if flip:
            tmp = tmp.transpose(Image.FLIP_LEFT_RIGHT)
        im.alpha_composite(tmp)
    return s.drawn(f"g_{key}{w}x{h}{int(flip)}", w, h, draw)


def gingerbread(s, h, pose="down", key="gb"):
    """A gingerbread man with white icing trim, three coloured gumdrop buttons and a smile. pose 'down' (arms out),
    'up' (both arms up - a jump), 'left' / 'right' (leaning, one arm up), 'clap' (hands together over the head),
    'toes' (bent over), 'wave'."""
    w = round(h * 0.8)

    def draw(d, im):
        cx = (w - 1) / 2
        hr = h * 0.17
        lean = {"left": -1, "right": 1}.get(pose, 0)
        hy = hr + (h * 0.18 if pose == "toes" else 0)
        hx = cx + lean
        body = GINGER
        # legs
        d.polygon([(cx - w * 0.2, h * 0.6), (cx - 0.5, h * 0.6), (cx - w * 0.12, h - 1), (cx - w * 0.36, h - 1)],
                  fill=body + (255,))
        d.polygon([(cx + 0.5, h * 0.6), (cx + w * 0.2, h * 0.6), (cx + w * 0.36, h - 1), (cx + w * 0.12, h - 1)],
                  fill=body + (255,))
        # body
        d.rounded_rectangle([cx - w * 0.22 + lean, hy + hr * 0.6, cx + w * 0.22 + lean, h * 0.68],
                            radius=max(1, w // 8), fill=body + (255,))
        # arms
        sy = hy + hr * 1.2
        def arm(side, up):
            sx = cx + side * w * 0.18 + lean
            ex = cx + side * (w * 0.46) + lean
            ey = 0 if up else sy + h * 0.12
            if pose == "clap" and up:
                ex, ey = cx + lean + side * 0.5, 0
            if pose == "toes":
                ex, ey = cx + side * w * 0.3, h - 2
            d.line([(sx, sy), (ex, ey)], fill=body + (255,), width=max(2, round(h / 9)))
            _px(d, round(min(w - 1, max(0, ex))), round(max(0, ey)), ICING)
        if pose == "up" or pose == "clap":
            arm(-1, True); arm(1, True)
        elif pose == "left":
            arm(-1, True); arm(1, False)
        elif pose in ("right", "wave"):
            arm(-1, False); arm(1, True)
        else:
            arm(-1, False); arm(1, False)
        # head
        d.ellipse([hx - hr, hy - hr, hx + hr, hy + hr], fill=body + (255,))
        if h >= 14:
            _px(d, round(hx - hr * 0.4), round(hy - hr * 0.2), (30, 15, 5))
            _px(d, round(hx + hr * 0.4), round(hy - hr * 0.2), (30, 15, 5))
            d.arc([hx - hr * 0.5, hy - hr * 0.3, hx + hr * 0.5, hy + hr * 0.6], 20, 160, fill=ICING + (255,))
        # icing + buttons
        for i, c in enumerate((PINK, GREEN, CYAN)):
            by = hy + hr + 2 + i * max(2, h * 0.12)
            if by < h * 0.66:
                _px(d, round(cx + lean), round(by), c)
        if h >= 16:
            d.line([(cx - w * 0.3, h - 3), (cx - w * 0.18, h - 3)], fill=ICING + (255,))
            d.line([(cx + w * 0.18, h - 3), (cx + w * 0.3, h - 3)], fill=ICING + (255,))
    return s.drawn(f"g_{key}{h}{pose}", w, h, draw)


def lollipop(s, dpx, phase=0.0, cols=(PINK, WHITE), key="lol"):
    """A swirl lollipop on a stick; phase turns the swirl."""
    h = dpx + dpx // 2 + 2

    def draw(d, im):
        c = (dpx - 1) / 2
        d.line([(c, dpx - 1), (c, h - 1)], fill=WHITE + (255,))
        d.ellipse([0, 0, dpx - 1, dpx - 1], fill=cols[1] + (255,))
        for i in range(dpx * 6):
            k = i / (dpx * 6)
            a = k * 4 * math.pi + phase * 2 * math.pi
            r = k * c
            _px(d, round(c + r * math.cos(a)), round(c + r * math.sin(a)), cols[0])
            _px(d, round(c + r * math.cos(a + 0.15)), round(c + r * math.sin(a + 0.15)), cols[0])
    return s.drawn(f"g_{key}{dpx}_{round(phase * 12) % 12}{cols[0][0]}{cols[0][2]}", dpx, h, draw)


def gumdrop(s, w, col, key="gd"):
    h = max(3, round(w * 0.8))

    def draw(d, im):
        d.pieslice([0, 0, w - 1, 2 * h - 1], 180, 360, fill=col + (255,))
        d.rectangle([0, h - 2, w - 1, h - 1], fill=col + (255,))
        rnd = random.Random(w)
        for _ in range(max(1, w // 3)):
            _px(d, rnd.randrange(1, max(2, w - 1)), rnd.randrange(1, h), mix(col, WHITE, 0.6))
    return s.drawn(f"g_{key}{w}{col[0]}{col[1]}{col[2]}", w, h, draw)


def present(s, w, h, col, ribbon=LEMON, lid=0.0, key="pr"):
    """A present with a ribbon and bow; lid 0..1 lifts the lid off."""
    def draw(d, im):
        ly0 = round(h * 0.3)
        lift = min(round(lid * h * 0.5), ly0)
        ly = round(h * 0.3)
        d.rectangle([1, ly + 1, w - 2, h - 1], fill=col + (255,))
        d.rectangle([round(w / 2) - 1, ly + 1, round(w / 2), h - 1], fill=ribbon + (255,))
        d.rectangle([0, max(0, ly - 2 - lift), w - 1, ly - lift], fill=mix(col, WHITE, 0.15) + (255,))
        d.rectangle([round(w / 2) - 1, max(0, ly - 2 - lift), round(w / 2), ly - lift], fill=ribbon + (255,))
        by = max(0, ly - 3 - lift)
        d.line([(w / 2 - 3, by - 1), (w / 2 - 1, by + 1)], fill=ribbon + (255,))
        d.line([(w / 2 + 2, by - 1), (w / 2, by + 1)], fill=ribbon + (255,))
        if lid > 0.3:
            for i, c in enumerate((LEMON, WHITE, PINK)):
                _px(d, round(w * (0.3 + 0.2 * i)), max(0, ly - 1), c)
    return s.drawn(f"g_{key}{w}x{h}{col[0]}{col[1]}{ribbon[1]}_{round(lid * 4)}", w, h, draw)


def xtree(s, w, h, lit=1.0, star=True, phase=0, key="xt"):
    """A Christmas tree with rainbow baubles (lit = fraction lit, bottom up) and a gold star on top."""
    def draw(d, im):
        cx = (w - 1) / 2
        top = 3 if star else 0
        d.polygon([(cx, top), (w - 1, h - 3), (0, h - 3)], fill=(20, 150, 50, 255))
        for k in range(1, 4):
            y = top + (h - 3 - top) * k / 4
            hw = (w / 2) * k / 4
            d.line([(cx - hw, y), (cx + hw, y)], fill=(30, 190, 70, 255))
        d.rectangle([cx - 1, h - 3, cx + 1, h - 1], fill=GINGER_D + (255,))
        rnd = random.Random(w * 7 + h)
        n = max(6, w * h // 18)
        spots = []
        for i in range(n):
            y = rnd.uniform(top + 2, h - 4)
            hw = (w / 2) * (y - top) / (h - 3 - top) - 1
            spots.append((cx + rnd.uniform(-hw, hw), y))
        spots.sort(key=lambda p: -p[1])
        for i, (x, y) in enumerate(spots[:round(lit * n)]):
            _px(d, round(x), round(y), RAINBOW[(i + phase) % len(RAINBOW)])
        if star:
            sc = GOLD if lit >= 0.99 else (120, 100, 40)
            d.polygon([(cx, 0), (cx + 1.5, 2), (cx, 4), (cx - 1.5, 2)], fill=sc + (255,))
            d.line([(cx - 2, 2), (cx + 2, 2)], fill=sc + (255,))
    return s.drawn(f"g_{key}{w}x{h}_{round(lit * 10)}{int(star)}{phase % 8}", w, h, draw)


def star5(s, dpx, col=GOLD, key="st"):
    def draw(d, im):
        c = (dpx - 1) / 2
        pts = []
        for k in range(10):
            a = -math.pi / 2 + k * math.pi / 5
            r = c if k % 2 == 0 else c * 0.45
            pts.append((c + r * math.cos(a), c + 0.15 + r * math.sin(a)))
        d.polygon(pts, fill=col + (255,))
    return s.drawn(f"g_{key}{dpx}{col[0]}{col[1]}", dpx, dpx, draw)


def snowflake(s, dpx, col=WHITE, key="sf"):
    def draw(d, im):
        c = (dpx - 1) / 2
        for k in range(6):
            a = k * math.pi / 3
            ex, ey = c + c * math.cos(a), c + c * math.sin(a)
            d.line([(c, c), (ex, ey)], fill=col + (255,))
            if dpx >= 9:
                mx, my = c + c * 0.6 * math.cos(a), c + c * 0.6 * math.sin(a)
                for sg in (-1, 1):
                    b = a + sg * 0.7
                    d.line([(mx, my), (mx + c * 0.3 * math.cos(b), my + c * 0.3 * math.sin(b))], fill=col + (255,))
    return s.drawn(f"g_{key}{dpx}{col[0]}{col[2]}", dpx, dpx, draw)


def sled(s, w, rider=True, key="sled"):
    """A red sled (side view, runners curling up at the front) with a little gingerbread rider."""
    h = max(6, round(w * 0.55))

    def draw(d, im):
        ry = h - 2
        d.line([(0, ry), (w - 3, ry)], fill=GOLD + (255,))
        d.arc([w - 5, ry - 4, w - 1, ry], 270, 90, fill=GOLD + (255,))
        d.rectangle([1, ry - 3, w - 4, ry - 2], fill=RED + (255,))
        for x in (3, w - 6):
            _px(d, x, ry - 1, GOLD)
        if rider:
            g = gingerbread(s, max(6, h - 3), "up")
            gi = s.images[g]
            im.alpha_composite(gi, (max(0, round(w * 0.35 - gi.width / 2)), 0))
    return s.drawn(f"g_{key}{w}{int(rider)}", w, h, draw)


def dance_floor(s, w, h, phase, tile=None, key="df"):
    """The rainbow light-up dance floor from the video: tiles in rainbow colours shifting with phase."""
    tile = tile or max(3, w // 8)

    def draw(d, im):
        for ty in range(0, h, tile):
            for tx in range(0, w, tile):
                i = (tx // tile + ty // tile * 3 + phase) % len(RAINBOW)
                c = RAINBOW[i] if (tx // tile + ty // tile + phase) % 3 else mix(RAINBOW[i], WHITE, 0.5)
                d.rectangle([tx, ty, tx + tile - 2, ty + tile - 2], fill=c + (255,))
    return s.drawn(f"g_{key}{w}x{h}_{tile}_{phase % 24}", w, h, draw)


def string_lights(s, w, phase, sag=3, key="sl"):
    """A string of rainbow bulbs sagging across (the video's opening), every other bulb lit by phase."""
    h = sag + 3

    def draw(d, im):
        n = max(4, w // 4)
        for x in range(w):
            k = x / max(1, w - 1)
            y = sag * 4 * k * (1 - k)
            _px(d, x, round(y), (60, 60, 40))
        for i in range(n):
            k = (i + 0.5) / n
            x = k * (w - 1)
            y = sag * 4 * k * (1 - k) + 1
            c = RAINBOW[i % len(RAINBOW)] if (i + phase) % 2 == 0 else dim(RAINBOW[i % len(RAINBOW)], 0.35)
            d.rectangle([round(x), round(y), round(x), round(y) + 1], fill=c + (255,))
    return s.drawn(f"g_{key}{w}_{sag}_{phase % 2}", w, h, draw)


def ginger_house(s, w, h, roof=PINK, key="gh"):
    """A gingerbread house: brown walls, icing roof edge with gumdrops, a lit window and a candy-cane door frame."""
    def draw(d, im):
        base = round(h * 0.45)
        d.rectangle([1, base, w - 2, h - 1], fill=GINGER + (255,))
        d.polygon([(0, base), (w / 2, 0), (w - 1, base)], fill=roof + (255,))
        d.line([(0, base), (w / 2, 0), (w - 1, base)], fill=ICING + (255,))
        for i, c in enumerate((GREEN, LEMON, CYAN, RED)):
            k = (i + 1) / 5
            _px(d, round(k * (w - 1)), round(base - (1 - abs(2 * k - 1)) * base) + 1, c)
        dw = max(2, w // 4)
        d.rectangle([w / 2 - dw / 2, h - round(h * 0.3), w / 2 + dw / 2, h - 1], fill=(255, 210, 120, 255))
        d.rectangle([3, base + 2, 3 + max(1, w // 6), base + 2 + max(1, h // 6)], fill=(255, 220, 120, 255))
        d.rectangle([w - 4 - max(1, w // 6), base + 2, w - 4, base + 2 + max(1, h // 6)], fill=(255, 220, 120, 255))
    return s.drawn(f"g_{key}{w}x{h}{roof[0]}{roof[2]}", w, h, draw)


def snowman(s, h, key="sm"):
    w = max(5, round(h * 0.6))

    def draw(d, im):
        cx = (w - 1) / 2
        r1, r2 = h * 0.28, h * 0.18
        d.ellipse([cx - r1, h - 2 * r1, cx + r1, h - 1], fill=SNOW + (255,))
        d.ellipse([cx - r2, h - 2 * r1 - 2 * r2 + 1, cx + r2, h - 2 * r1 + 1], fill=SNOW + (255,))
        hy = h - 2 * r1 - r2
        _px(d, round(cx + 1), round(hy), ORANGE)
        d.rectangle([cx - r2, 0, cx + r2, max(1, h - 2 * r1 - 2 * r2)], fill=RED + (255,))
        d.line([(cx - r1, h - 2 * r1 - 1), (cx + r1, h - 2 * r1 - 1)], fill=GREEN + (255,))
    return s.drawn(f"g_{key}{h}", w, h, draw)


def up_arrows(s, w, n, col=CYAN, key="ua"):
    rise = w // 2
    step = rise + 3
    h = rise + 2 + 2 * step

    def draw(d, im):
        for i in range(n):
            y = h - 2 - i * step
            for t in range(2):
                d.line([(0, y - t), ((w - 1) / 2, y - rise - t), (w - 1, y - t)], fill=col + (255,))
    return s.drawn(f"g_{key}{w}_{n}{col[0]}{col[2]}", w, h, draw)


# ---------------------------------------------------------------- moves

def sway(s, key, a, b, x, y, amp=2, every=1, z=20, dy=0, fade_in=0.0, fade_out=0.0, hits=None):
    """A picture swaying side to side between beats (every n-th beat)."""
    bts = hits if hits is not None else s.cues.beats_in(a, b)[::every]
    pts = [a] + [t for t in bts if a + 0.05 < t < b - 0.05] + [b]
    for i, (p, q) in enumerate(zip(pts, pts[1:])):
        xa = x + (amp if i % 2 else -amp)
        xb = x + (-amp if i % 2 else amp)
        if i == 0:
            xa = x
        s.pic(key, p, q, xa, y + dy, to=(xb, y + dy), z=z,
              fade_in=fade_in if i == 0 else 0, fade_out=fade_out if q == b else 0)


def hop(s, key, a, b, x, y, hits, height=4, z=20, fade_out=0.0):
    """A picture hopping up on each hit and landing back by the next one (a jump)."""
    pts = [t for t in hits if a <= t < b - 0.05]
    if not pts or pts[0] > a + 0.05:
        s.pic(key, a, pts[0] if pts else b, x, y, z=z)
    for i, p in enumerate(pts):
        q = pts[i + 1] if i + 1 < len(pts) else b
        m = p + min(0.22, (q - p) / 2)
        s.pic(key, p, m, x, y, to=(x, y - height), z=z)
        n = min(q, m + 0.22)
        s.pic(key, m, n, x, y - height, to=(x, y), z=z)
        if q - n > 0.02:
            s.pic(key, n, q, x, y, z=z, fade_out=fade_out if q >= b - 0.01 else 0)


def jumper(s, h, a, b, x, y, hits, height=4, z=20, flip=False):
    """A gingerbread man jumping: arms up in the air on each hit, arms down when landed."""
    pts = [t for t in hits if a <= t < b - 0.05]
    up, dn = gingerbread(s, h, "up"), gingerbread(s, h, "down")
    if not pts or pts[0] > a + 0.05:
        s.pic(dn, a, pts[0] if pts else b, x, y, z=z)
    for i, p in enumerate(pts):
        q = pts[i + 1] if i + 1 < len(pts) else b
        m = p + min(0.2, (q - p) / 2)
        s.pic(up, p, m, x, y, to=(x, y - height), z=z)
        n = min(q, m + 0.2)
        s.pic(up, m, n, x, y - height, to=(x, y), z=z)
        if q - n > 0.02:
            s.pic(dn, n, q, x, y, z=z)


def dancer(s, h, a, b, x, y, every=1, z=20, flip=False, poses=("left", "right")):
    """A gingerbread man dancing side to side on the beats."""
    bts = [a] + [t for t in s.cues.beats_in(a, b)[::every] if t > a + 0.05] + [b]
    for i, (p, q) in enumerate(zip(bts, bts[1:])):
        pose = poses[(i + int(flip)) % len(poses)]
        s.pic(gingerbread(s, h, pose), p, q, x + (-1 if pose == "left" else 1 if pose == "right" else 0), y, z=z)


def drop_burst(s, t, x, y, cols=(WHITE, GOLD), r=None, z=40):
    r = r or max(s.W, s.H)
    s.wash(t - 0.025, t + 0.15, WHITE, z=z, fade_out=0.1)
    s.ring(t, x, y, cols[0], r=r, width=3, dur=0.6, z=z - 1)
    s.ring(t + 0.15, x, y, cols[1], r=r, width=2, dur=0.7, z=z - 2)


def swing_line(s, a, b, cols, every=1, head=2, duration=92, z=10, hits=None, box=None):
    """A vertical line swinging left -> right on one beat and back on the next (Morph)."""
    x0, y0, x1, y1 = box or (0, 0, s.W - 1, s.H - 1)
    bts = hits if hits is not None else s.cues.beats_in(a, b)[::every]
    pts = [t for t in bts if a - 0.01 <= t < b - 0.1]
    if not pts or pts[0] > a + 0.1:
        pts = [a] + pts
    for i, (p, q) in enumerate(zip(pts, pts[1:] + [b])):
        L, R = ((x0, y0), (x0, y1)), ((x1, y0), (x1, y1))
        src, dst = (L, R) if i % 2 == 0 else (R, L)
        c = cols[i % len(cols)]
        s.morph(p, q, src, dst, [c, c, c], head=head, duration=duration, z=z)


def rainbow_rise(s, a, b, every=1, head=3, z=10, box=None):
    """Rainbow bars climbing the matrix on the beats, each bar the next rainbow colour."""
    x0, y0, x1, y1 = box or (0, 0, s.W - 1, s.H - 1)
    bts = [a] + [t for t in s.cues.beats_in(a, b)[::every] if t > a + 0.05]
    for i, (p, q) in enumerate(zip(bts, bts[1:] + [b])):
        c = RAINBOW[i % len(RAINBOW)]
        s.morph(p, q, ((x0, y1), (x1, y1)), ((x0, y0), (x1, y0)), [c, c, c], head=head, duration=80, z=z)


def choruses(s):
    """The hook runs for the generic prop scripts (minitrees_generic): a, z, the first hook hit and every one."""
    out = []
    for a, z in SPANS:
        z = min(z, s.cues.duration - 1.0)
        hk = hooks(s, a - 0.5, z)
        out.append(dict(a=a, z=z, first=hk[0] if hk else a, hook=hk))
    return out

"""Shared pixel art and timing for Straight No Chaser feat. Kristen Bell 'Text Me Merry Christmas' (2:49).

The video (stop-motion dolls): a long-distance couple text each other on Christmas Eve - she (platinum blonde, red
plaid sweater with a white fur collar) curled in a green armchair by the window and the tree, he (dark hair, black
suit, red tie) on a white sofa under gold records; brass candlesticks on the mantel, a snowy night window, the
fireplace, a phone screen full of chat bubbles; she falls asleep by the fire, the phone lights up at the end.
The song (never quote it): please text me on Christmas - a word or two, a heart, a picture - because a text from
far away is what makes the holiday. Stories: the phone and its bubbles, candles, the window, the fireplace and
stockings, two people on two screens with messages flying between them, the tree lit at the end.

`choruses(s)` = the hook runs (text ... merry christmas), with the Opalite / San Diego key names the copied generic
prop scripts expect.
"""

import json
from pathlib import Path

SPANS: list[tuple[float, float]] = []
_SPANS_FILE = Path(__file__).with_name("textme_spans.json")
if _SPANS_FILE.exists():
    SPANS = [tuple(v) for v in json.loads(_SPANS_FILE.read_text())]

PAL = {"R": (230, 20, 30), "r": (120, 0, 15), "G": (20, 190, 50), "g": (0, 105, 30), "Y": (255, 205, 40),
       "y": (190, 120, 0), "W": (255, 255, 255), "w": (180, 190, 210), "K": (18, 16, 22), "k": (70, 68, 80),
       "B": (32, 176, 255), "b": (10, 80, 170), "D": (25, 60, 200), "d": (12, 30, 110), "E": (250, 205, 180),
       "H": (245, 200, 90), "h": (190, 145, 60), "O": (255, 150, 30), "N": (90, 50, 25), "n": (55, 30, 15),
       "S": (235, 235, 240), "P": (255, 120, 170), "C": (150, 220, 255), "M": (40, 200, 90), "T": (190, 140, 60)}

RED, GREEN, WHITE, GOLD = (230, 0, 24), (0, 176, 48), (255, 255, 255), (255, 192, 32)
BLUE, PHONE, CREAM, DEEP = (32, 176, 255), (32, 176, 255), (255, 232, 192), (130, 0, 16)
ICE, NIGHT, WARM = (190, 225, 255), (6, 6, 22), (255, 150, 40)
ROOM_TOP, ROOM_BOT = (60, 22, 8), (150, 70, 20)          # the candlelit wall
WIN_TOP, WIN_BOT = (8, 14, 60), (40, 70, 150)            # the snowy night window
# names the copied Opalite / San Diego / Happy Boy prop scripts expect
TEAL, LAV, AQUA, PINK, CYAN, PURPLE, ORANGE = BLUE, (180, 160, 255), ICE, (255, 120, 170), ICE, (110, 90, 255), GOLD
SKY, SP_ORANGE, BROWN, SEA, SUN, CORAL = BLUE, WHITE, (140, 85, 40), BLUE, GOLD, RED
OPAL = (BLUE, GOLD, RED, GREEN, WHITE)

from song_palette import load as _load_palette  # noqa: E402
# the song's colour story drives the shared prop scripts (user 2026-12-04: same red/green/gold in every song)
PALETTE = _load_palette("F:/ShowFolderAI/Straight-No-Chaser-Text-Me-Merry-Christmas.story.json")

ART = {
    # the phone, screen dark
    "phone": """
KKKKKKK
KdddddK
KdddddK
KdddddK
KdddddK
KdddddK
KdddddK
KdddddK
KKKkKKK""",
    # the phone with a new message
    "phone_msg": """
KKKKKKK
KdddddK
KBBBBdK
KBBBBdK
KdddddK
KdGGGGK
KdGGGGK
KdddddK
KKKkKKK""",
    # a chat bubble from her (blue, tail left) and from him (green, tail right)
    "bub_l": """
.BBBBBBB.
BBWBWBWBB
.BBBBBBB.
.B.......""",
    "bub_r": """
.MMMMMMM.
MMWMWMWMM
.MMMMMMM.
.......M.""",
    "bub_heart": """
.BBBBBBB.
BBRRBRRBB
BBRRRRRBB
.BBBRBBB.
.B.......""",
    "heart": """
.RR.RR.
RRRRRRR
RRRRRRR
.RRRRR.
..RRR..
...R...""",
    "heart_s": """
R.R
RRR
.R.""",
    "star": """
....Y....
....Y....
...YYY...
YYYYWYYYY
.YYWWWYY.
..YYYYY..
..YY.YY..
.YY...YY.""",
    "candle": """
..Y..
.YOY.
..W..
.WWW.
.WWW.
.WWW.
.WWW.
.WWW.
..T..
.TTT.
TTTTT""",
    "candle2": """
..O..
.YYY.
..W..
.WWW.
.WWW.
.WWW.
.WWW.
.WWW.
..T..
.TTT.
TTTTT""",
    "stocking": """
.SSSS.
.RRRR.
.RWRR.
.RRRR.
.RRWR.
.RRRRRR
.RRRRRR
..RRRR.""",
    "stocking_g": """
.SSSS.
.GGGG.
.GWGG.
.GGGG.
.GGWG.
.GGGGGG
.GGGGGG
..GGGG.""",
    "sock_s": """
SSS.
RRR.
RRR.
RRRR
.RRR""",
    "sock_g": """
SSS.
GGG.
GGG.
GGGG
.GGG""",
    "box": """
..Y.Y..
...Y...
RRRYRRR
RRRYRRR
YYYYYYY
RRRYRRR
RRRYRRR""",
    "box_g": """
..R.R..
...R...
GGGRGGG
GGGRGGG
RRRRRRR
GGGRGGG
GGGRGGG""",
    "xtree": """
...Y...
...G...
..GRG..
..GGG..
.GYGBG.
.GGGGG.
GRGGGYG
GGGBGGG
...N...""",
    "envelope": """
WWWWWWWWW
WRwwwwwRW
WwRwwwRwW
WwwRwRwwW
WwwwRwwwW
WWWWWWWWW""",
    "flake": """
...W...
.W.W.W.
..WWW..
WWWCWWW
..WWW..
.W.W.W.
...W...""",
    "flake_s": """
.W.
WCW
.W.""",
    "mistletoe": """
..R.R..
...R...
.GG.GG.
GGWGWGG
.G.W.G.""",
    "bars": """
......W
....W.W
..W.W.W
W.W.W.W""",
    # her: platinum hair, red plaid sweater with a white fur collar, holding a phone
    "girl": """
..HHHHH..
.HHHHHHH.
.HEEEEEH.
.HEKEKEH.
.HEEEEEH.
.HHEEEHH.
.HSSSSSH.
.RRrRRrR.
E.RRBRR.E
..rRRRr..
..KKKKK..
..KK.KK..
..KK.KK..
.rrr.rrr.""",
    # him: dark slicked hair, black suit, white shirt, red tie
    "guy": """
...nnn...
..nnnnn..
..EEEEE..
..EKEKE..
..EEEEE..
...EEE...
.KKWRWKK.
KKKWRWKKK
E.KKBKK.E
..KKKKK..
..KKKKK..
..KK.KK..
..KK.KK..
.KKK.KKK.""",
    "girl_sleep": """
..HHHHHHHHH....
.HHEEEEHHHHHH..
.HEKKEKKEHHH...
.HEEEEEEEHRRRRR
..HHEEEHHRRRRRR
....SSSSRRRRRRR""",
    "note": """
.YYY
.Y.Y
.Y.Y
YY.Y
YYYY
...Y""",
}


def art(s, name, scale=1, flip=False):
    rows = [r for r in ART[name].strip("\n").splitlines() if r.strip()]
    w, h = max(len(r) for r in rows), len(rows)
    rows = [r.ljust(w, ".") for r in rows]
    if flip:
        rows = [r[::-1] for r in rows]

    def draw(d, im):
        for y, row in enumerate(rows):
            for x, ch in enumerate(row):
                if ch in PAL:
                    d.rectangle([x * scale, y * scale, x * scale + scale - 1, y * scale + scale - 1],
                                fill=PAL[ch] + (255,))
    return s.drawn(f"tm_{name}{scale}{'f' if flip else ''}", w * scale, h * scale, draw)


def sky(s, key, top=ROOM_TOP, bot=ROOM_BOT, w=None, h=None):
    W, H = w or s.W, h or s.H

    def draw(d, im):
        for y in range(H):
            f = y / max(1, H - 1)
            d.line([(0, y), (W - 1, y)], fill=tuple(int(top[i] + (bot[i] - top[i]) * f) for i in range(3)) + (255,))
    return s.drawn(f"{key}{W}x{H}", W, H, draw)


def big_phone(s, w, h, bubbles=0, shift=1.0, typing=None, key="tm_bigphone"):
    """A phone filling w x h (black body, home button) showing a chat that scrolls UP like a real one: `bubbles`
    messages (her blue on the left, his green on the right, each with a darker 'text' line), the newest at the
    bottom. shift 0 = the newest has just popped in at the bottom slot, 1 = it has scrolled up one slot (frames in
    between animate the scroll). typing = 0..2 shows a grey typing bubble in the bottom slot with that dot lit."""
    from PIL import Image, ImageDraw

    def draw(d, im):
        d.rounded_rectangle([0, 0, w - 1, h - 1], radius=max(1, w // 6), fill=(18, 16, 22, 255))
        sx0, sy0, sx1, sy1 = 1, max(2, h // 10), w - 2, h - max(3, h // 8)
        sw, sh = sx1 - sx0 + 1, sy1 - sy0 + 1
        scr = Image.new("RGBA", (sw, sh), (10, 20, 60, 255))
        sd = ImageDraw.Draw(scr)
        d.point((w // 2, h - max(2, h // 16)), fill=(90, 90, 100, 255))
        bh = max(3, sh // 7)
        bw = max(4, sw * 2 // 3)
        slot = bh + 1
        base = sh - 1 - bh - round(shift * slot)          # top row of the newest bubble
        for i in range(bubbles):
            y = base - (bubbles - 1 - i) * slot
            if y + bh < 0:
                continue
            her = i % 2 == 0
            col, ink = ((32, 176, 255, 255), (10, 70, 140, 255)) if her else ((40, 200, 90, 255), (10, 90, 30, 255))
            x0 = 1 if her else sw - 1 - bw
            sd.rectangle([x0, y, x0 + bw - 1, y + bh - 1], fill=col)
            ty = y + bh // 2
            sd.line([(x0 + 1, ty), (x0 + bw - 2 - (i * 3) % max(1, bw // 3), ty)], fill=ink)
        if typing is not None:
            y = sh - 1 - bh
            tw = min(bw, 9)
            sd.rectangle([1, y, tw, y + bh - 1], fill=(80, 80, 95, 255))
            for j in range(3):
                sd.point((2 + j * 3 * tw // 10 + 1, y + bh // 2), fill=(255, 255, 255, 255) if j == typing
                         else (150, 150, 165, 255))
        im.alpha_composite(scr, (sx0, sy0))
    tag = f"b{bubbles}s{round(shift * 100)}" + (f"t{typing}" if typing is not None else "")
    return s.drawn(f"{key}{w}x{h}{tag}", w, h, draw)


def fireplace(s, w, h):
    """Brick fireplace with a dark opening; flames are separate (fire_frames)."""
    def draw(d, im):
        d.rectangle([0, 0, w - 1, h - 1], fill=(150, 50, 30, 255))
        for y in range(1, h, 3):
            for x in range((y // 3 % 2) * 2, w, 4):
                d.point((x, y), fill=(110, 30, 20, 255))
        d.rectangle([0, 0, w - 1, 1], fill=(235, 230, 220, 255))          # mantel
        d.rectangle([w // 5, h // 3, w - 1 - w // 5, h - 1], fill=(15, 8, 5, 255))
    return s.drawn(f"tm_fireplace{w}x{h}", w, h, draw)


def fire(s, w, h, n):
    """Flame frame n (0..2) for a w x h opening."""
    import random
    rnd = random.Random(n * 7 + w)

    def draw(d, im):
        for x in range(w):
            top = int(h * (0.25 + 0.5 * rnd.random()))
            for y in range(top, h):
                f = (y - top) / max(1, h - top)
                col = (255, 240, 120) if f > 0.7 else (255, 170, 30) if f > 0.35 else (230, 50, 10)
                d.point((x, y), fill=col + (255,))
    return s.drawn(f"tm_fire{w}x{h}_{n}", w, h, draw)


def times(s, prefix, t0=0.0, t1=1e9):
    return [t for w, t, _ in s.cues.words if w.lower().strip(",.!?'\"()").startswith(prefix) and t0 <= t < t1]


def _auto_spans(s):
    """Hook runs: each 'merry' marks a hook line; lines < 12 s apart join, starting ~1 bar before."""
    c = s.cues
    runs = []
    for t in sorted(times(s, "merry")):
        if runs and t - runs[-1][1] < 12.0:
            runs[-1][1] = t
        else:
            runs.append([t, t])
    out = []
    for a, b in runs:
        bars = c.bars_in(max(0, a - 5), a)
        out.append((bars[-1] if bars else max(0.4, a - 2), min(c.duration - 1, b + 3.0)))
    return out


def choruses(s):
    c = s.cues
    spans = SPANS or _auto_spans(s)
    out = []
    for a, z in spans:
        z = min(z, c.duration - 1.0)
        words = [t for _, t, _ in c.words if a <= t < z]
        text = times(s, "text", a, z)
        merry = times(s, "merry", a, z)
        bars = c.bars_in(a, z) or [a]
        light = text[0] if text else (words[0] if words else c.beat_after(a + 0.2))
        onyx = merry[0] if merry else bars[min(2, len(bars) - 1)]
        opal1 = bars[len(bars) // 2]
        sky2 = merry[-1] if merry and merry[-1] > opal1 + 0.5 else (words[-1] if words and words[-1] > opal1 + 1
                                                                    else bars[-1])
        out.append(dict(a=a, z=z, words=words, text=text, merry=merry, lightning=light, onyx=onyx,
                        sky1=onyx + 1.0, opal1=opal1, sky2=sky2, opal2=min(sky2 + 1.2, z - 0.3),
                        sunshine=None, sleepless=None, rounds=text, happy=text, boys=merry, snow=text, diego=merry))
    return out


def runs(s):
    return [(h["a"], h["z"]) for h in choruses(s)]


def verses(s):
    end = s.cues.duration - 0.2
    marks = [0.4] + [t for h in choruses(s) for t in (h["a"], h["z"])] + [end]
    return [(a, b) for a, b in zip(marks[::2], marks[1::2])]


def walker(s, keys, t0, t1, p0, p1, z=20, beats=None):
    """Move from p0 to p1 over t0..t1, switching between frames `keys` on every beat."""
    marks = [t0] + [t for t in (beats if beats is not None else s.cues.beats_in(t0 + 0.05, t1 - 0.05))] + [t1]
    span = max(1e-6, t1 - t0)

    def at(t):
        f = (t - t0) / span
        return p0[0] + (p1[0] - p0[0]) * f, p0[1] + (p1[1] - p0[1]) * f
    for i, (a, b) in enumerate(zip(marks, marks[1:])):
        s.pic(keys[i % len(keys)], a, b, *at(a), to=at(b), z=z)


def snowfall(s, t0, t1, x0, x1, *, n=10, scale=1, top=-3, bottom=None, seed=0, z=26):
    """Small flakes drifting down over x0..x1 from t0, staggered, each falling for ~3 s, until t1."""
    import random
    rnd = random.Random(seed)
    bottom = bottom if bottom is not None else s.H + 3
    flake = art(s, "flake_s", scale)
    t = t0
    k = 0
    while t < t1 - 0.5:
        x = rnd.uniform(x0, x1)
        dur = rnd.uniform(2.4, 3.6)
        s.glide(flake, [(t, x, top), (min(t1, t + dur), x + rnd.uniform(-3, 3), bottom)], z=z)
        k += 1
        t += max(0.15, (t1 - t0) / max(1, n * (t1 - t0) / 3.0))
    return k


def flicker(s, keys, t0, t1, x, y, z=20, every=0.25):
    """Alternate frames every `every` s (candle flames, fire)."""
    t, i = t0, 0
    while t < t1 - 0.01:
        s.pic(keys[i % len(keys)], t, min(t1, t + every), x, y, z=z)
        t += every
        i += 1


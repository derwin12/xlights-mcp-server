"""Shared pixel art, colours and timing for Sia 'Round and Round' (2018, 'Everyday Is Christmas'; YouTube
Np0IH49mI54, 149 s). The video is one still - Sia wrapped in red / white / green Christmas paper among presents - so
there is no video on the garage: both doors carry a story.

The look: a Christmas that comes ROUND again - everything turns. Peppermint swirls, a carousel, a Ferris wheel,
spinning tops, a record on the turntable, baubles twirling, ribbon curling round presents, the clock going round,
the earth round the sun. Colours from the wrapping paper: candy red, white, holly green, candy pink (the song's own),
a little mint and gold.
  intro  0-3.5      music box opening
  v1     3.5-35.4   the wheel, the ground, love holds round, heart a song, head spinning, found
  pre1   35.4-51.4  night lights going round, the ball of snow
  ch1    51.4-67.3  find a song / sing it round / ties so strong / the ones you found
  v2     67.3-99.2  the same stanza again
  pre2   99.2-115.6
  ch2    115.6-131.4
  tag    131.4-146.3 find a song x2, the last lines (song trimmed at 146.3, music out ~145.6)
Words from lrclib 1619146 (synced, aligned), the last line on Whisper's times.
"""
import math
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

RED, WHITE, GREEN, PINK = (224, 16, 32), (255, 255, 255), (24, 176, 48), (255, 76, 140)
MINT, GOLD, DRED, DGREEN = (96, 240, 176), (255, 192, 32), (112, 8, 16), (10, 80, 24)
NIGHT = (8, 4, 20)
SKY = (20, 30, 80)
BROWN, DBROWN = (130, 80, 40), (80, 46, 20)
BLUE = (48, 112, 255)        # sprite-only (earth, sky)

from song_palette import load as _load_palette  # noqa: E402
STORY = "F:/ShowFolderAI/Sia-Round-and-Round.story.json"
PALETTE = _load_palette(STORY)

PAL = {"R": RED, "W": WHITE, "G": GREEN, "P": PINK, "M": MINT, "Y": GOLD, "r": DRED, "g": DGREEN, "B": BROWN,
       "b": DBROWN, "K": (60, 60, 70), "k": (24, 24, 30), "S": (255, 214, 180), "C": (150, 220, 255),
       "U": BLUE, "w": (200, 200, 214), "O": (255, 150, 20)}

ART = {
    "present": """
....RR.RR....
...R..R..R...
....RRRRR....
GGGGGGRGGGGGG
GGGGGGRGGGGGG
RRRRRRRRRRRRR
GGGGGGRGGGGGG
GGGGGGRGGGGGG
GGGGGGRGGGGGG
GGGGGGRGGGGGG
GGGGGGRGGGGGG
""",
    "present2": """
....GG.GG....
...G..G..G...
....GGGGG....
WRWRWRGRWRWRW
RWRWRWGWRWRWR
GGGGGGGGGGGGG
WRWRWRGRWRWRW
RWRWRWGWRWRWR
WRWRWRGRWRWRW
RWRWRWGWRWRWR
WRWRWRGRWRWRW
""",
    "horse": """
.......WW......
......WWWW.....
.....WWkWWW....
....WWWWWWW....
...RRWW..WW....
..RRWWW........
..RWWWWWWWWWWW.
...WWWWWWWWWWWW
...WWPPPPPPWWW.
...WWWWWWWWWWW.
...W..W...W..W.
...W..W...W..W.
..WW.WW..WW.WW.
""",
    "top": """
.....Y.....
.....Y.....
...RRRRR...
.RRWWWWWRR.
RRRRRRRRRRR
GGGGGGGGGGG
.WWWWWWWWW.
..RRRRRRR..
....RRR....
.....R.....
""",
    "bow": """
RR.......RR
RRRR...RRRR
RRWRR.RRWRR
RRRRRrRRRRR
RRWRR.RRWRR
RRRR.R.RRRR
RR..R.R..RR
...R...R...
""",
    "bell": """
....YY....
...YYYY...
..YYYYYY..
..YYYYYY..
.YYYYYYYY.
.YYYYYYYY.
YYYYYYYYYY
....rr....
""",
    "star": """
....Y....
....Y....
...YYY...
YYYYYYYYY
.YYYYYYY.
..YYYYY..
..YY.YY..
.Y.....Y.
""",
    "tree": """
....Y....
...GGG...
..GGRGG..
...GGG...
..GGGGG..
.GGYGGPG.
..GGGGG..
.GGGGGGG.
GPGGGGRGG
....B....
...BBB...
""",
    "note": """
..WWWW
..W..W
..W..W
..W..W
WWW.WW
WWW.WW
""",
    "heart": """
.PP.PP.
PPPPPPP
PPPPPPP
.PPPPP.
..PPP..
...P...
""",
    "snowman": """
...kkk...
...kkk...
..kkkkk..
...WWW...
..WkWkW..
..WWOWW..
...WWW...
.RRRRRRR.
..WWWWW..
.WWWkWWW.
WWWWWWWWW
WWWWkWWWW
.WWWWWWW.
""",
    "sleigh": """
R..........
RR.........
RRR......R.
RRRRRRRRRR.
.RRRRRRRRR.
..RRRRRRR..
.Y.......Y.
YYYYYYYYYYY
""",
}

PARTS = [("intro", (0.0, 3.5)), ("v1", (3.5, 35.4)), ("pre1", (35.4, 51.4)), ("ch1", (51.4, 67.3)),
         ("v2", (67.3, 99.2)), ("pre2", (99.2, 115.6)), ("ch2", (115.6, 131.4)), ("tag", (131.4, 146.3))]
COLS = {"intro": (RED, WHITE), "v1": (RED, MINT), "pre1": (PINK, WHITE), "ch1": (RED, GREEN), "v2": (GREEN, PINK),
        "pre2": (PINK, MINT), "ch2": (RED, WHITE), "tag": (PINK, GOLD)}
SPANS = [(51.4, 67.3), (115.6, 131.4), (131.4, 145.0)]
KIND = {"intro": "intro", "v1": "verse", "v2": "verse", "pre1": "pre", "pre2": "pre", "ch1": "chorus",
        "ch2": "chorus", "tag": "tag"}


def triples(s, t0=0.0, t1=1e9):
    """The first word of each sung 'round, round, round' (three 'round's inside 1.5 s)."""
    r = times(s, "round", t0, t1)
    out = []
    for i in range(len(r) - 2):
        if r[i + 2] - r[i] < 1.5 and (not out or r[i] - out[-1] > 2.0):
            out.append(r[i])
    return out


def part(name):
    return dict(PARTS)[name]


def times(s, prefix, t0=0.0, t1=1e9):
    return [t for w, t, _ in s.cues.words if w.lower().strip(",.!?'\"()").startswith(prefix) and t0 <= t < t1]


def first(s, prefix, t0=0.0, t1=1e9, default=None):
    tt = times(s, prefix, t0, t1)
    return tt[0] if tt else default


def rows_of(name):
    rows = [r for r in ART[name].strip("\n").splitlines() if r.strip()]
    w = max(len(r) for r in rows)
    return [r.ljust(w, ".") for r in rows]


def art(s, name, scale=1, flip=False, recolor=None):
    rows = rows_of(name)
    if flip:
        rows = [r[::-1] for r in rows]
    if recolor:
        rows = ["".join(recolor.get(ch, ch) for ch in r) for r in rows]
    w, h = len(rows[0]), len(rows)
    tag = "".join(f"{k}{v}" for k, v in sorted((recolor or {}).items()))

    def draw(d, im):
        for y, row in enumerate(rows):
            for x, ch in enumerate(row):
                if ch in PAL:
                    d.rectangle([x * scale, y * scale, x * scale + scale - 1, y * scale + scale - 1],
                                fill=PAL[ch] + (255,))
    return s.drawn(f"sia_{name}{scale}{'f' if flip else ''}{tag}", w * scale, h * scale, draw)


def art_big(s, name, f=1.5, fy=1.0, flip=False):
    """ART sprite drawn f times larger (fractional), fy times taller again (mega-tree rows sit closer)."""
    rows = rows_of(name)
    if flip:
        rows = [r[::-1] for r in rows]
    w, h = len(rows[0]), len(rows)
    g = f * fy
    W, H = max(1, round(w * f)), max(1, round(h * g))

    def draw(d, im):
        for y, row in enumerate(rows):
            for x, ch in enumerate(row):
                if ch in PAL:
                    x0, y0 = round(x * f), round(y * g)
                    d.rectangle([x0, y0, max(x0, round((x + 1) * f) - 1), max(y0, round((y + 1) * g) - 1)],
                                fill=PAL[ch] + (255,))
    return s.drawn(f"sia_{name}x{round(f * 100)}t{round(fy * 100)}{'f' if flip else ''}", W, H, draw)


def fit(s, name, maxw, fmax=3.0, fy=1.0, flip=False):
    return art_big(s, name, max(1.0, min(fmax, maxw / len(rows_of(name)[0]))), fy, flip)


def sky(s, key, top=NIGHT, bot=(40, 10, 40), w=None, h=None):
    W, H = w or s.W, h or s.H

    def draw(d, im):
        for y in range(H):
            f = y / max(1, H - 1)
            d.line([(0, y), (W - 1, y)], fill=tuple(int(top[i] + (bot[i] - top[i]) * f) for i in range(3)) + (255,))
    return s.drawn(f"sia_{key}{W}x{H}", W, H, draw)


def wrapping(s, w, h, cols=(RED, WHITE), stripe=3, key="wrap", shift=0):
    """Wrapping paper: diagonal candy stripes (shift moves them along, for a scrolling paper)."""
    def draw(d, im):
        for y in range(h):
            for x in range(w):
                k = ((x + y + shift) // stripe) % len(cols)
                d.point((x, y), fill=cols[k] + (255,))
    tag = "".join(f"{c[0]:02x}{c[1]:02x}" for c in cols)
    return s.drawn(f"sia_{key}{w}x{h}_{stripe}_{tag}_{shift % (stripe * len(cols))}", w, h, draw)


def peppermint(s, d, ang, cols=(RED, WHITE), arms=6, fy=1.0):
    """A peppermint swirl, d LEDs across, turned ang degrees (curved arms)."""
    H = max(1, round(d * fy))
    n = len(cols)

    def draw(dr, im):
        c = (d - 1) / 2
        for y in range(H):
            for x in range(d):
                dx, dy = x - c, (y / fy) - c if fy != 1 else y - c
                r = math.hypot(dx, dy)
                if r > d / 2:
                    continue
                if r > d / 2 - 0.9:
                    dr.point((x, y), fill=cols[0] + (255,))
                    continue
                a = math.degrees(math.atan2(dy, dx)) - ang + r * 18
                k = int((a % 360) / (360 / (arms * n))) % n
                dr.point((x, y), fill=cols[k] + (255,))
    tag = "".join(f"{c[0]:02x}{c[1]:02x}" for c in cols)
    return s.drawn(f"sia_mint{d}_{round(ang) % 360}_{arms}_{tag}_{round(fy * 100)}", d, H, draw)


def spinner(s, keys_fn, t0, t1, x, y, step=0.1, z=20, fade_out=0.0, steps=8):
    """Something turning: keys_fn(k) gives the picture at turn step k (of `steps`), swapped every `step` s."""
    t = t0
    k = 0
    while t < t1 - 0.02:
        q = min(t1, t + step)
        last = q >= t1 - 0.02
        s.pic(keys_fn(k % steps), t, q, x, y, fade_out=fade_out if last else 0, z=z)
        t = q
        k += 1


def wheel(s, d, ang, cols=(WHITE, RED, GREEN, PINK, GOLD), fy=1.0):
    """A Ferris wheel: rim, spokes, a gondola per spoke hanging straight down; a stand under it."""
    H = round((d + d * 0.35) * fy)

    def draw(dr, im):
        cx, cy = (d - 1) / 2, (d - 1) / 2 * fy
        r = d / 2 - 2
        dr.ellipse([cx - r, cy - r * fy, cx + r, cy + r * fy], outline=cols[0] + (255,))
        dr.line([(cx, cy), (cx - d * 0.3, H - 1)], fill=(150, 150, 165, 255))
        dr.line([(cx, cy), (cx + d * 0.3, H - 1)], fill=(150, 150, 165, 255))
        n = 8
        for k in range(n):
            a = math.radians(ang + k * 360 / n)
            ex, ey = cx + r * math.cos(a), cy + r * math.sin(a) * fy
            dr.line([(cx, cy), (ex, ey)], fill=(170, 170, 190, 255))
            col = cols[1 + k % (len(cols) - 1)]
            dr.rectangle([round(ex) - 1, round(ey) + 1, round(ex) + 1, round(ey + 2 * fy)], fill=col + (255,))
        dr.point((round(cx), round(cy)), fill=GOLD + (255,))
    return s.drawn(f"sia_wheel{d}_{round(ang) % 360}_{round(fy * 100)}", d, H, draw)


def carousel(s, w, h, phase, cols=(RED, WHITE, GREEN, PINK)):
    """A carousel seen from the front: a striped canopy with a gold top, poles, horses going up and down (phase
    0..1 moves them round)."""
    def draw(dr, im):
        ch = max(4, round(h * 0.25))
        cx = (w - 1) / 2
        dr.polygon([(cx, 0), (w - 1, ch - 1), (0, ch - 1)], fill=RED + (255,))
        for k in range(1, 6, 2):
            dr.polygon([(cx, 0), (w * k / 6, ch - 1), (w * (k + 1) / 6 - 1, ch - 1)], fill=WHITE + (255,))
        dr.point((round(cx), 0), fill=GOLD + (255,))
        for x in range(w):
            if x % 3 == 0:
                dr.point((x, ch), fill=GOLD + (255,))
        base = h - 2
        dr.rectangle([0, base, w - 1, h - 1], fill=(150, 20, 40, 255))
        for x in range(0, w, 2):
            dr.point((x, base), fill=GOLD + (255,))
        n = 4
        for k in range(n):
            u = (k / n + phase) % 1.0
            x = round(cx + (w / 2 - 3) * math.sin(2 * math.pi * u))
            front = math.cos(2 * math.pi * u) > 0
            dr.line([(x, ch + 1), (x, base - 1)], fill=(200, 170, 60, 255) if front else (110, 90, 30, 255))
            hy = round(ch + 2 + (base - ch - 6) * (0.5 + 0.5 * math.sin(2 * math.pi * (u * 2 + k * 0.25))))
            col = cols[k % len(cols)] if front else tuple(v // 2 for v in cols[k % len(cols)])
            dr.rectangle([x - 2, hy, x + 2, hy + 1], fill=col + (255,))
            dr.point((x + 2, hy - 1), fill=col + (255,))
            dr.point((x - 2, hy + 2), fill=col + (255,))
            dr.point((x + 1, hy + 2), fill=col + (255,))
    return s.drawn(f"sia_car{w}x{h}_{round(phase * 100) % 100}", w, h, draw)


def record(s, d, ang, label=RED):
    """A record turning: black disc, grooves, a label with a white mark so the turn shows."""
    def draw(dr, im):
        c = (d - 1) / 2
        dr.ellipse([0, 0, d - 1, d - 1], fill=(20, 20, 26, 255))
        for r in (d / 2 - 2, d / 2 - 4):
            if r > d / 4:
                dr.ellipse([c - r, c - r, c + r, c + r], outline=(55, 55, 66, 255))
        rl = max(2, d / 5)
        dr.ellipse([c - rl, c - rl, c + rl, c + rl], fill=label + (255,))
        a = math.radians(ang)
        dr.line([(c, c), (c + (d / 2 - 1.5) * math.cos(a), c + (d / 2 - 1.5) * math.sin(a))], fill=(120, 120, 140, 255))
        dr.point((round(c + rl * 0.6 * math.cos(a)), round(c + rl * 0.6 * math.sin(a))), fill=WHITE + (255,))
    return s.drawn(f"sia_rec{d}_{round(ang) % 360}_{label[0]}", d, d, draw)


def clock(s, d, minute, hour, rim=GOLD):
    """A round clock face; hands at minute (0..60) and hour (0..12)."""
    def draw(dr, im):
        c = (d - 1) / 2
        dr.ellipse([0, 0, d - 1, d - 1], fill=(250, 245, 230, 255), outline=rim + (255,))
        for k in range(12):
            a = math.radians(k * 30 - 90)
            dr.point((round(c + (d / 2 - 2) * math.cos(a)), round(c + (d / 2 - 2) * math.sin(a))),
                     fill=(60, 60, 70, 255))
        a = math.radians(minute * 6 - 90)
        dr.line([(c, c), (c + (d / 2 - 2) * math.cos(a), c + (d / 2 - 2) * math.sin(a))], fill=RED + (255,))
        a = math.radians(hour * 30 - 90)
        dr.line([(c, c), (c + (d / 2 - 4) * math.cos(a), c + (d / 2 - 4) * math.sin(a))], fill=(30, 30, 40, 255))
    return s.drawn(f"sia_clock{d}_{round(minute * 10)}_{round(hour * 10)}", d, d, draw)


def xmas_tree(s, w, h):
    """A big Christmas tree (w x h): three green tiers with lighter edges, a gold garland swag on each tier, a brown
    trunk. Returns (key, ornament spots [(x, y)] in the picture, star tip (x, y))."""
    trunk = max(2, round(h * 0.08))
    body = h - trunk
    tiers = 3
    spots = []

    def draw(dr, im):
        cx = (w - 1) / 2
        for k in range(tiers):
            y0 = round(body * k / (tiers + 0.6))
            y1 = round(body * (k + 1.6) / (tiers + 0.6))
            hw0 = w * (0.06 + 0.1 * k)
            hw1 = w * (0.3 + 0.1 * k)
            for y in range(y0, min(body, y1)):
                u = (y - y0) / max(1, y1 - y0)
                hw = hw0 + (hw1 - hw0) * u
                dr.line([(cx - hw, y), (cx + hw, y)], fill=(16, 120, 40, 255))
                dr.point((round(cx - hw), y), fill=(60, 190, 80, 255))
                dr.point((round(cx + hw), y), fill=(60, 190, 80, 255))
            gy = y0 + (y1 - y0) * 0.55                               # garland swag across the tier
            ghw = hw0 + (hw1 - hw0) * 0.55
            for x in range(round(cx - ghw) + 1, round(cx + ghw)):
                yy = round(gy + 1.5 * (1 - ((x - cx) / ghw) ** 2))
                dr.point((x, yy), fill=GOLD + (255,))
            for j in range(4 + k):                                  # ornament spots on the tier
                ux = (j + 0.5) / (4 + k)
                hwm = hw0 + (hw1 - hw0) * 0.85
                spots.append((round(cx - hwm * 0.85 + 2 * hwm * 0.85 * ux), round(y0 + (y1 - y0) * (0.3 + 0.5 * (j % 2)))))
        dr.rectangle([round(cx) - 1, body, round(cx) + 1, h - 1], fill=BROWN + (255,))
    key = s.drawn(f"sia_xtree{w}x{h}", w, h, draw)
    if not spots:                                                   # cached picture: recompute the spots
        s.images.pop(key, None)
        key = s.drawn(f"sia_xtree{w}x{h}", w, h, draw)
    return key, spots, ((w - 1) / 2, 0)


def clock_hand(s, d, pos, n, length, col):
    """One clock hand on a transparent d x d canvas: position pos of n round the dial."""
    def draw(dr, im):
        c = (d - 1) / 2
        a = math.radians(pos * 360 / n - 90)
        dr.line([(c, c), (c + length * math.cos(a), c + length * math.sin(a))], fill=col + (255,))
    return s.drawn(f"sia_hand{d}_{n}_{pos % n}_{round(length)}_{col[0]}", d, d, draw)


def bauble(s, d, ang, col=RED, stripe=WHITE):
    """A bauble twirling on its hook: a band round it moves as it turns (ang 0..360)."""
    def draw(dr, im):
        c = (d - 1) / 2
        dr.rectangle([round(c) - 1, 0, round(c) + 1, 1], fill=GOLD + (255,))
        dr.ellipse([0, 2, d - 1, d + 1], fill=col + (255,))
        off = math.sin(math.radians(ang)) * (d / 2 - 1)
        for y in range(3, d + 1):
            xx = round(c + off * math.sqrt(max(0.0, 1 - ((y - c - 2) / (d / 2)) ** 2)))
            if 0 <= xx < d:
                dr.point((xx, y), fill=stripe + (255,))
        dr.point((round(c - d * 0.22), 4), fill=WHITE + (255,))
    return s.drawn(f"sia_bau{d}_{round(ang) % 360}_{col[0]}{col[1]}_{stripe[0]}", d, d + 2, draw)


def ribbon_curl(s, w, h, phase, col=RED):
    """A ribbon curling down: a sine ribbon whose twist moves with phase (0..1)."""
    def draw(dr, im):
        for y in range(h):
            x = (w - 1) / 2 + (w / 2 - 1) * math.sin(2 * math.pi * (y / 8 + phase))
            wid = abs(math.cos(2 * math.pi * (y / 8 + phase)))
            c = col if wid > 0.3 else tuple(min(255, v + 80) for v in col)
            dr.point((round(x), y), fill=c + (255,))
            if wid > 0.6:
                dr.point((round(x) + 1, y), fill=c + (255,))
    return s.drawn(f"sia_curl{w}x{h}_{round(phase * 100) % 100}_{col[0]}", w, h, draw)


def earth_orbit(s, w, h, u):
    """The earth going round the sun (u 0..1 = one year): sun in the middle, an orbit, the earth on it."""
    def draw(dr, im):
        cx, cy = (w - 1) / 2, (h - 1) / 2
        rx, ry = w / 2 - 3, h / 2 - 3
        for k in range(48):
            a = 2 * math.pi * k / 48
            dr.point((round(cx + rx * math.cos(a)), round(cy + ry * math.sin(a))), fill=(70, 70, 100, 255))
        rs = max(2, min(w, h) / 7)
        dr.ellipse([cx - rs, cy - rs, cx + rs, cy + rs], fill=GOLD + (255,))
        a = 2 * math.pi * u
        ex, ey = cx + rx * math.cos(a), cy + ry * math.sin(a)
        dr.ellipse([ex - 2, ey - 2, ex + 2, ey + 2], fill=BLUE + (255,))
        dr.point((round(ex), round(ey)), fill=GREEN + (255,))
    return s.drawn(f"sia_orbit{w}x{h}_{round(u * 100) % 100}", w, h, draw)


def sparks(s, t, x, y, n=10, spread=12, dur=0.4, seed=1, z=24, cols=(WHITE, PINK, GOLD)):
    """A burst of single-LED sparks flying out from (x, y)."""
    rnd = random.Random(seed)
    for k in range(n):
        col = cols[k % len(cols)]
        key = s.drawn(f"sia_spark_{col[0]}_{col[1]}_{col[2]}", 1, 1,
                      lambda d, im, col=col: d.point((0, 0), fill=col + (255,)))
        a = 2 * math.pi * k / n + rnd.uniform(-0.3, 0.3)
        r = spread * rnd.uniform(0.6, 1.0)
        s.pic(key, t, t + dur * rnd.uniform(0.7, 1.0), x, y, to=(x + r * math.cos(a), y + r * math.sin(a)),
              fade_out=dur * 0.5, z=z)


def choruses(s):
    """The hook parts for the generic prop scripts: a, z and hook times under the key names they use."""
    out = []
    for a, z in SPANS:
        z = min(z, s.cues.duration - 1.0)
        bars = s.cues.bars_in(a, z) or [a]
        hook = times(s, "round", a, z)
        h0 = hook[0] if hook else bars[0]
        h1 = hook[1] if len(hook) > 1 else bars[min(2, len(bars) - 1)]
        out.append(dict(a=a, z=z, kiss=h0, stars=h1, arms=h0, lightning=h0, onyx=h1, opal1=h1, sky2=h1, opal2=h0,
                        sunshine=h0, hook=hook))
    return out

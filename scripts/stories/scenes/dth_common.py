"""Shared pixel art, colours and timing for There I Ruined It 'Deck the Halls ... but it's War Pigs' (2026; YouTube
67Qt_z6SE3Q, the song ends at the flip, 67.75 s).

Deck the Halls (then two lines of The Christmas Song) sung doom-metal style over the War Pigs riff. The video is a
DAW screen, so there is no video on the garage (user 2026-12-12): both doors carry a story. The look is a heavy metal
Christmas - a stone hall getting decked with holly, amp stacks, lightning, a flying-V guitar, an iron candelabra,
then the open fire with chestnuts, Jack Frost, the choir of candles and an igloo.
  intro   0-11.3   the riff: dark stage, amp stacks, lightning on the riff hits
  v1      11.3-32.3  'deck the halls' stanza: holly garlands, candles, the hall gets decked
  hey     32.3-35.2  'oh lord yeah': the whole-house lightning shout
  fala    35.2-43.6  the fa-la-las: letters bouncing on the beats, eq bars
  xs      43.6-64.0  The Christmas Song lines: fire + chestnuts, Jack Frost, the choir, the igloo
  outro   64.0-67.75 'yeah': the guitar, a last lightning strike, out
Colours (all new, >= 40 RGB from every earlier song): Sabbath stage purple, amp violet, holly green, steel, rust,
wine, brass, oxblood, dark holly, white.
"""
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

PURPLE, VIOLET, HOLLY, STEEL = (96, 40, 152), (176, 32, 232), (40, 104, 24), (112, 136, 160)
RUST, WINE, BRASS, WHITE = (160, 64, 0), (136, 8, 48), (176, 136, 32), (255, 255, 255)
OXBLOOD, DHOLLY = (56, 8, 16), (8, 56, 24)
NIGHT = (10, 4, 22)
RED = (230, 20, 40)          # sprite-only (holly berries, flames)
FLAME = (255, 150, 20)       # sprite-only
YELLOW = (255, 220, 60)      # sprite-only (lightning, candle flames)
STONE, STONE_D = (70, 66, 80), (40, 36, 48)

from song_palette import load as _load_palette  # noqa: E402
PALETTE = _load_palette("F:/ShowFolderAI/There-I-Ruined-It-Deck-the-Halls-War-Pigs.story.json")

PAL = {"P": PURPLE, "V": VIOLET, "G": HOLLY, "g": DHOLLY, "S": STEEL, "R": RUST, "W": WHITE, "w": (190, 196, 210),
       "N": WINE, "B": BRASS, "b": (110, 84, 20), "r": RED, "F": FLAME, "Y": YELLOW, "K": (80, 80, 92),
       "k": (36, 36, 44), "D": (120, 70, 30), "d": (70, 40, 16), "C": (150, 220, 255), "c": (60, 120, 200),
       "X": (16, 16, 20), "O": OXBLOOD}

ART = {
    "bolt": """
....YYY
...YYY.
..YYY..
.YYYYYY
....YY.
...YY..
..YY...
.YY....
YY.....
Y......
""",
    "holly": """
.GG...GG.
GGGG.GGGG
.GGGrGGG.
..GrrrG..
.GGGrGGG.
GGGG.GGGG
.GG...GG.
""",
    "amp": """
KKKKKKKKKK
KBBBBBBBBK
KkkkkkkkkK
KkXXkkXXkK
KkXXkkXXkK
KkkkkkkkkK
KkXXkkXXkK
KkXXkkXXkK
KkkkkkkkkK
KKKKKKKKKK
""",
    "guitar": """
....KKKKK....
....KwKwK....
....KwKwK....
....KKKKK....
.....DWD.....
.....DWD.....
.....dWd.....
.....DWD.....
.....DWD.....
.....dWd.....
.....DWD.....
....VVWVV....
...VVVWVVV...
..VVVVWVVVV..
..VVVVBVVVV..
.VVVVVBVVVVV.
.VVVVPWPVVVV.
VVVVP...PVVVV
VVVP.....PVVV
VVP.......PVV
VP.........PV
""",
    "candle": """
..Y..
.YFY.
..F..
.WWW.
.WWW.
.WWW.
.WWW.
.WWW.
BBBBB
""",
    "chestnut": """
..dd..
.dDDd.
dDDDDd
dDDDDd
.dddd.
""",
    "fire1": """
..r.....r..
..rF...rF..
.rFF.r.FFr.
.rFYrFrFYr.
rFYYFYFYYFr
rFYYYYYYYFr
.dDdDdDdDd.
dddddddddd.
""",
    "fire2": """
...r...r...
.r.Fr..Fr..
.rFFr.rFFr.
rFYFrFFYFr.
rFYYFYYYYFr
.FYYYYYYYF.
.dDdDdDdDd.
.dddddddddd
""",
    "flake": """
...C...
.C.C.C.
..CWC..
CCWWWCC
..CWC..
.C.C.C.
...C...
""",
    "igloo": """
.......WWWWWW.......
.....WWwWWWWwWW.....
....WwWWWwWWWWwWW...
...WWWWwWWWWwWWWWW..
..wWWWWWwWWWWwWWWWw.
..WWwWWWWWwWWWWwWWW.
.WWWWWwWWWWWwWWWWWWW
.WwWWWWWwwwwwWwWWWWW
WWWWWWwwWXXWwwWWwWWW
WWwWWWwWXXXXWwWWWWwW
WWWWWwWXXXXXXWwWWWWW
wWWWWWWXXXXXXWWWWwWW
wwwwwwwXXXXXXwwwwwww
""",
    "note": """
..WWWW
..W..W
..W..W
..W..W
WWW.WW
WWW.WW
""",
    "bell": """
....rr....
...rrrr...
....BB....
...BYBB...
..BYBBBB..
..BYBBBB..
..BYBBBBb.
.BYBBBBBb.
BBBBBBBBBb
bbbbbbbbbb
....bb....
""",
    "bell_l": """
.....rr...
....rrrr..
.....BB...
...BYBB...
..BYBBBb..
.BYBBBBb..
.BYBBBBb..
BYBBBBBb..
BBBBBBBBb.
.bbbbbbbbb
.....bb...
""",
    "bell_r": """
...rr.....
..rrrr....
...BB.....
...BYBB...
...BYBBB..
...BYBBBb.
..BYBBBBb.
..BYBBBBBb
.BBBBBBBBB
bbbbbbbbb.
...bb.....
""",
    "hat": """
.....WW
....rr.
...rrr.
..rrrr.
.rrrrrr
WWWWWWW
""",
}

# the song's parts; the generic prop scripts take SPANS as --chorus
PARTS = [("intro", (0.0, 11.3)), ("v1", (11.3, 32.3)), ("hey", (32.3, 35.2)), ("fala", (35.2, 43.6)),
         ("xs", (43.6, 64.0)), ("outro", (64.0, 67.75))]
COLS = {"intro": (PURPLE, STEEL), "v1": (HOLLY, BRASS), "hey": (WHITE, VIOLET), "fala": (WINE, HOLLY),
        "xs": (RUST, BRASS), "outro": (VIOLET, WINE)}
SPANS = [(32.3, 43.6), (43.6, 64.0)]
# the riff hits in the intro (loud onsets before the first sung word)
RIFF = [0.15, 2.11, 4.27, 6.13]
# the drum pick-up hits in the quiet before the first word
FILL = [9.31, 10.31]
# the sleigh bells, heard alone from 6.97 s until the first word (high-band peaks, ~every 0.33 s)
JINGLE = [6.97, 7.27, 7.63, 7.97, 8.29, 8.63, 8.97, 9.3, 9.64, 9.97, 10.3, 10.64, 10.98, 11.33]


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
    return s.drawn(f"dth_{name}{scale}{'f' if flip else ''}{tag}", w * scale, h * scale, draw)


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
    return s.drawn(f"dth_{name}x{round(f * 100)}t{round(fy * 100)}{'f' if flip else ''}", W, H, draw)


def fit(s, name, maxw, fmax=3.0, fy=1.0, flip=False):
    return art_big(s, name, max(1.0, min(fmax, maxw / len(rows_of(name)[0]))), fy, flip)


def sky(s, key, top=NIGHT, bot=(40, 10, 60), w=None, h=None):
    W, H = w or s.W, h or s.H

    def draw(d, im):
        for y in range(H):
            f = y / max(1, H - 1)
            d.line([(0, y), (W - 1, y)], fill=tuple(int(top[i] + (bot[i] - top[i]) * f) for i in range(3)) + (255,))
    return s.drawn(f"dth_{key}{W}x{H}", W, H, draw)


def stone_wall(s, w, h, seed=3):
    """The great hall: dark stone blocks, staggered rows."""
    rnd = random.Random(seed)

    def draw(d, im):
        d.rectangle([0, 0, w - 1, h - 1], fill=STONE_D + (255,))
        bh = 4
        for r, y in enumerate(range(0, h, bh)):
            x = -(r % 2) * 3
            while x < w:
                bw = rnd.randint(5, 8)
                sh = tuple(max(0, min(255, c + rnd.randint(-10, 10))) for c in STONE)
                d.rectangle([x + 1, y + 1, x + bw - 1, y + bh - 1], fill=sh + (255,))
                x += bw
    return s.drawn(f"dth_wall{w}x{h}_{seed}", w, h, draw)


def garland(s, w, sag=3, phase=0):
    """A holly garland swag across w LEDs: green rope sagging in loops, red berries at the low points."""
    h = sag + 3

    def draw(d, im):
        import math
        loops = max(1, round(w / 16))
        for x in range(w):
            y = round(sag * abs(math.sin(math.pi * loops * x / max(1, w - 1))))
            d.rectangle([x, y, x, y + 1], fill=(HOLLY if (x + phase) % 3 else DHOLLY) + (255,))
        for k in range(loops):
            x = round((k + 0.5) * (w - 1) / loops)
            d.rectangle([x - 1, sag + 1, x, sag + 2], fill=RED + (255,))
    return s.drawn(f"dth_garland{w}_{sag}_{phase}", w, h, draw)


def eq_bars(s, w, h, levels, cols=(HOLLY, BRASS, RED), key="eq"):
    """An equalizer: len(levels) bars (0..1), each coloured low -> high."""
    n = len(levels)
    bw = max(1, w // n)

    def draw(d, im):
        for i, lv in enumerate(levels):
            top = h - max(1, round(lv * h))
            for y in range(top, h):
                f = (h - y) / h
                col = cols[0] if f < 0.55 else cols[1] if f < 0.85 else cols[2]
                d.rectangle([i * bw, y, i * bw + bw - 2 if bw > 1 else i * bw, y], fill=col + (255,))
    tag = "".join(str(round(v * 9)) for v in levels)
    return s.drawn(f"dth_{key}{w}x{h}_{tag}", w, h, draw)


def speaker(s, d_px, pump):
    """A round speaker cone; pump 0..1 pushes the centre out (brighter, bigger dust cap)."""
    def draw(d, im):
        d.ellipse([0, 0, d_px - 1, d_px - 1], fill=(30, 30, 36, 255), outline=(110, 110, 124, 255))
        r = (d_px / 2 - 2) * (0.55 + 0.3 * pump)
        c = (d_px - 1) / 2
        d.ellipse([c - r, c - r, c + r, c + r], fill=(60, 56, 70, 255), outline=STEEL + (255,))
        rc = max(1, r * 0.35)
        g = tuple(int(v * (0.6 + 0.4 * pump)) for v in VIOLET)
        d.ellipse([c - rc, c - rc, c + rc, c + rc], fill=g + (255,))
    return s.drawn(f"dth_spk{d_px}_{round(pump * 10)}", d_px, d_px, draw)


def lightning_pic(s, w, h, seed):
    """A jagged lightning fork from the top edge down (w x h), bright core, violet glow."""
    rnd = random.Random(seed)

    def draw(d, im):
        x = w / 2 + rnd.uniform(-w / 6, w / 6)
        pts = [(x, 0)]
        y = 0
        while y < h - 1:
            y = min(h - 1, y + rnd.randint(2, 4))
            x = max(1, min(w - 2, x + rnd.uniform(-3, 3)))
            pts.append((x, y))
        d.line(pts, fill=VIOLET + (255,), width=3)
        d.line(pts, fill=(255, 255, 255, 255), width=1)
        bx, by = pts[len(pts) // 2]
        b2 = [(bx, by)]
        for _ in range(3):
            bx, by = bx + rnd.choice((-2, 2)), by + rnd.randint(2, 3)
            b2.append((max(0, min(w - 1, bx)), min(h - 1, by)))
        d.line(b2, fill=(220, 200, 255, 255), width=1)
    return s.drawn(f"dth_light{w}x{h}_{seed}", w, h, draw)


def choruses(s):
    """The two loud parts (fa-la-las, The Christmas Song lines) for the generic prop scripts: a, z and hook times
    under the key names they use (Opalite / Brightside)."""
    out = []
    for a, z in SPANS:
        z = min(z, s.cues.duration - 1.0)
        bars = s.cues.bars_in(a, z) or [a]
        hook = times(s, "fa", a, z) + times(s, "fire", a, z) + times(s, "frost", a, z) + times(s, "choir", a, z)
        h0 = hook[0] if hook else bars[0]
        h1 = hook[1] if len(hook) > 1 else bars[min(2, len(bars) - 1)]
        out.append(dict(a=a, z=z, kiss=h0, stars=h1, arms=h0, lightning=h0, onyx=h1, opal1=h1, sky2=h1, opal2=h0,
                        sunshine=h0, hook=hook))
    return out


def sleighbells(s, d, ang, fy=1.0, shake=0):
    """Sleigh bells: a hoop of small round jingle bells (gold ball, dark slit, bright glint) on a red leather ring
    with a handle at the bottom. d = hoop width in LEDs, ang = the hoop's turn (degrees, so the bells move round
    as it shakes), fy = drawn taller (mega-tree rows sit closer), shake = which way the bells hang (-1 / 0 / 1)."""
    import math
    W = d + 4
    H = round((d + 6) * fy)

    def draw(dr, im):
        cx, cy = (W - 1) / 2, (d / 2 + 1) * fy
        rx, ry = d / 2 - 1, (d / 2 - 1) * fy
        dr.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], outline=(150, 20, 30, 255), width=max(1, round(fy)))
        hy = cy + ry                                        # the handle under the hoop
        dr.rectangle([cx - 1, hy, cx, min(H - 1, hy + 4 * fy)], fill=(110, 60, 24, 255))
        n = 6
        for k in range(n):
            a = math.radians(ang + k * 360 / n)
            bx = cx + rx * math.cos(a) + shake
            by = cy + ry * math.sin(a)
            r = 1.3
            dr.ellipse([bx - r, by - r * fy, bx + r, by + r * fy], fill=BRASS + (255,))
            dr.point((round(bx), round(by + r * fy * 0.5)), fill=(70, 50, 10, 255))     # the slit
            dr.point((round(bx - 1), round(by - r * fy * 0.5)), fill=(255, 240, 160, 255))  # glint
    return s.drawn(f"dth_sleigh{d}_{round(ang) % 360}_{round(fy * 100)}_{shake}", W, H, draw)


# the ending: the band hammers out hits from the last 'yeah' and stops dead on FINAL (high-band / onset peaks)
HITS = [64.32, 64.48, 64.65, 64.81, 64.97, 65.11, 65.27, 65.44, 65.62, 65.95, 66.13, 66.27, 66.44, 66.6, 66.74,
        66.97]
FINAL = 67.34
# guitar pieces for the smash: (rows, cols) of the "guitar" ART - headstock, neck, left wing, right wing
GUITAR_PIECES = [((0, 4), (0, 13)), ((4, 11), (0, 13)), ((11, 21), (0, 7)), ((11, 21), (7, 13))]


def art_piece(s, name, f, fy, rows, cols):
    """Part of an ART sprite drawn f times larger (fy taller), and where its centre sits relative to the whole
    sprite's centre: (key, dx, dy)."""
    from PIL import Image, ImageDraw
    full = rows_of(name)
    w, h = len(full[0]), len(full)
    W, H = max(1, round(w * f)), max(1, round(h * f * fy))
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    g = f * fy
    for y in range(*rows):
        for x in range(*cols):
            ch = full[y][x]
            if ch in PAL:
                x0, y0 = round(x * f), round(y * g)
                d.rectangle([x0, y0, max(x0, round((x + 1) * f) - 1), max(y0, round((y + 1) * g) - 1)],
                            fill=PAL[ch] + (255,))
    bb = im.getchannel("A").getbbox()
    if not bb:
        return None
    key = s.image(f"dth_{name}_p{rows[0]}{cols[0]}x{round(f * 100)}t{round(fy * 100)}", im)
    return key, (bb[0] + bb[2]) / 2 - W / 2, (bb[1] + bb[3]) / 2 - H / 2


def smash(s, name, t, x, y, f=1.0, fy=1.0, spread=None, dur=0.45, z=22):
    """The sprite breaks into its pieces at t: each flies out from where it sat (and a little down), fading."""
    spread = spread or max(6, 14 * f)
    pieces = GUITAR_PIECES if name == "guitar" else [((0, 99), (0, 99))]
    outs = [(0, -1.0), (0, -0.3), (-1.0, 0.6), (1.0, 0.6)]
    for (rows, cols), (ox, oy) in zip(pieces, outs):
        p = art_piece(s, name, f, fy, rows, cols)
        if not p:
            continue
        key, dx, dy = p
        x0, y0 = x + dx, y + dy
        s.pic(key, t, t + dur, x0, y0, to=(x0 + ox * spread, y0 + oy * spread * fy), fade_out=dur * 0.6, z=z)


def sparks(s, t, x, y, n=10, spread=12, dur=0.4, seed=1, z=24):
    """A burst of single-LED sparks flying out from (x, y)."""
    import math
    rnd = random.Random(seed)
    for k in range(n):
        col = (YELLOW, WHITE, FLAME)[k % 3]
        key = s.drawn(f"dth_spark_{col[0]}_{col[1]}", 1, 1, lambda d, im, col=col: d.point((0, 0), fill=col + (255,)))
        a = 2 * math.pi * k / n + rnd.uniform(-0.3, 0.3)
        r = spread * rnd.uniform(0.6, 1.0)
        s.pic(key, t, t + dur * rnd.uniform(0.7, 1.0), x, y, to=(x + r * math.cos(a), y + r * math.sin(a)),
              fade_out=dur * 0.5, z=z)

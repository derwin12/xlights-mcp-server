"""Shared pixel art and timing for Garth Brooks 'The Thunder Rolls' (the 1991 video, song from 41.2 s of the vault file).

The video: a motel's red / yellow neon VACANCY sign in the rain; a husband in a dark suit at a motel; the wife waits at
home in a lamp-lit living room (green walls, a table lamp, candles in the window); Garth and the band play in a
blue-lit downpour; the husband drives home through the storm - rain on the windshield, wipers, headlights; the house
with the lights burning; the phone; at the end police lights on a wet street. Scenes here echo the storm, the drive,
the waiting house and the neon sign - objects, not people, and nothing from the video's fight.

Song parts (sections.json): verse 16.5-40.5, the short 'thunder rolls' hook 40.5-52.5, verse 52.5-76, chorus 76-112,
verse 112-143, last chorus 143-175, the long storm outro 175-225.6.
`choruses(s)` returns the three hook runs with the key names the copied generic prop scripts expect.
"""

import json
from pathlib import Path

SPANS: list[tuple[float, float]] = []
_SPANS_FILE = Path(__file__).with_name("thunder_spans.json")
if _SPANS_FILE.exists():
    SPANS = [tuple(v) for v in json.loads(_SPANS_FILE.read_text())]

# the song's acts
INTRO = (0.4, 16.5)       # rain and the neon VACANCY sign
DRIVE = (16.5, 40.5)      # 3:30 am, the empty city, rain on the windshield, the storm moving in
ROLL1 = (40.5, 52.5)      # the first 'thunder rolls'
WAIT = (52.5, 76.0)       # every light burning in a house across town, she waits by the window
STORM1 = (76.0, 112.0)    # chorus: thunder rolls, lightning strikes
DOOR = (112.0, 143.0)     # he pulls into the drive, the door, the phone
STORM2 = (143.0, 175.0)   # last chorus, the storm at its worst
AFTER = (175.0, 225.6)    # the long stormy outro, the rain eases, the porch light

PAL = {"W": (255, 255, 255), "w": (190, 205, 230), "K": (10, 10, 18), "k": (55, 58, 72),
       "I": (64, 20, 220), "i": (34, 12, 120), "S": (92, 142, 224), "s": (46, 80, 140),
       "R": (216, 12, 82), "r": (130, 8, 48), "Y": (226, 255, 64), "y": (150, 170, 30),
       "A": (210, 138, 8), "a": (130, 80, 6), "G": (8, 160, 92), "g": (4, 90, 52),
       "V": (148, 112, 228), "v": (90, 64, 150), "M": (150, 150, 165), "m": (90, 92, 105),
       "N": (110, 70, 34), "n": (66, 40, 18), "L": (255, 236, 170), "E": (252, 212, 190),
       "C": (200, 220, 255), "c": (120, 140, 180)}

# this song's own colours (story.json uses the same hexes; >= 40 RGB from every earlier song)
INDIGO, STEEL, NEON, NEONY = (64, 20, 220), (92, 142, 224), (216, 12, 82), (226, 255, 64)
AMBER, PINE, VIOLET, WHITE = (210, 138, 8), (8, 160, 92), (148, 112, 228), (255, 255, 255)
NIGHT, RAIN, BOLT = (6, 6, 24), (150, 180, 235), (235, 235, 255)
STORM_TOP, STORM_BOT = (12, 8, 40), (40, 44, 90)          # storm clouds over the town
ROOM_TOP, ROOM_BOT = (40, 60, 40), (90, 60, 30)           # the lamp-lit green living room
# names the copied prop scripts expect
RED, GREEN, GOLD, BLUE, DEEP, ICE, TEAL, LAV, PINK = NEON, PINE, AMBER, STEEL, INDIGO, RAIN, STEEL, VIOLET, NEON

from song_palette import load as _load_palette  # noqa: E402
PALETTE = _load_palette("F:/ShowFolderAI/Garth-Brooks-The-Thunder-Rolls.story.json")

ART = {
    # a lightning bolt (tall, narrow - reads on the trees)
    "bolt": """
....WW
...WW.
..WW..
.WW...
WWWWW.
...WW.
..WW..
.WW...
WW....
W.....""",
    "bolt_s": """
..W
.W.
WWW
.W.
W..""",
    # a storm cloud
    "cloud": """
....mmm.........
..mmMMMmm..mmm..
.mMMMMMMMmmMMMm.
mMMMMMMMMMMMMMMm
mMMMMMMMMMMMMMMm
.mmmmmmmmmmmmmm.""",
    "raindrop": """
.S.
.S.
SCS
.S.""",
    # the car from the side, headlight on (faces right)
    "car": """
.....ssssss.......
....sccccscccs....
.ssssssssssssssss.
RSSSSSSSSSSSSSSSSL
rsssssssssssssssSY
.sKKKssssssssKKKs.
..KmK........KmK..""",
    # the clock at 3:30 (hour hand between 3 and 4, minute hand straight down)
    "clock": """
...WWWWW...
..W.....W..
.W...W...W.
W....W....W
W....W....W
W....WAA..W
W....W....W
W....W....W
.W...W...W.
..W.....W..
...WWWWW...""",
    # the house across town, every window lit
    "house": """
.......KK.......
......KkkK......
.....KkkkkK.....
....KkkkkkkK....
...KkkkkkkkkK...
..KkkkkkkkkkkK..
.KKKKKKKKKKKKKK.
..kLLkkLLkkLLk..
..kLLkkLLkkLLk..
..kkkkkkkkkkkk..
..kLLkkAAkkLLk..
..kLLkkAAkkLLk..
..kkkkkAAkkkkk..""",
    # the same house with the lights out (the end of the night)
    "house_dark": """
.......KK.......
......KkkK......
.....KkkkkK.....
....KkkkkkkK....
...KkkkkkkkkK...
..KkkkkkkkkkkK..
.KKKKKKKKKKKKKK.
..kssksskssk.k..
..kssksskssk.k..
..kkkkkkkkkkkk..
..kssksAAksskk..
..kssksAAksskk..
..kkkkkAAkkkkk..""",
    # the living-room table lamp
    # the living-room table lamp (user 2026-12-06: "redraw the lamp so it looks more like a lamp"): a tapered lit
    # shade with amber trim and a finial, a silver stem, a rounded ceramic base on a foot
    "lamp": """
....n....
...AAA...
...LLL...
..LLLLL..
..LLLLL..
.LLLLLLL.
AAAAAAAAA
....m....
....m....
...SSS...
..SSSSS..
..SsSSS..
...SSS...
..sssss..""",
    # the rotary phone: handset on top, round dial on the body
    "phone": """
.RRRRRRRRRRRR.
RRrr......rrRR
RR..........RR
...RRRRRRRR...
..RRRWWWWRRR..
.RRRWWrrWWRRR.
.RRRWrRRrWRRR.
.RRRWWrrWWRRR.
RRRRRWWWWRRRRR
RRRRRRRRRRRRRR""",
    # Garth's black hat
    "hat": """
....kkk.kkk....
...kmmmkmmmk...
...kmmmmmmmk...
...kmmmmmmmk...
...KKKKKKKKK...
S.kmmmmmmmmmk.S
SSSSSSSSSSSSSSS
.SSSSSSSSSSSSS.""",
    # an acoustic guitar (upright)
    "guitar": """
..n..
..N..
..N..
..N..
..N..
.AAA.
AAAAA
AAKAA
.AAA.
AAAAA
AAAAA
.AAA.""",
    # a violin (fiddle), upright: scroll, neck, body with f-holes, bridge, tailpiece
    "violin": """
....nn...
...nN....
....nn...
....k....
....k....
....k....
....k....
....k....
..NAkAN..
.NAAkAAN.
.NAAkAAN.
..NAkAN..
...AkA...
..NAkAN..
.NAnkAnN.
NAAAWAAAN
NAAnknAAN
.NAAkAAN.
..NAkAN..
...NNN...""",
    # a wedding ring
    "ring": """
.AAA.
A...A
A...A
.AAA.""",
    "heart": """
.RR.RR.
RRRRRRR
RRRRRRR
.RRRRR.
..RRR..
...R...""",
    "heart_cold": """
.SS.SS.
SCSSSSS
SSSSSSS
.SSSSS.
..SSS..
...S...""",
    "candle_out": """
.m.
.k.
WWW
WWW
WWW
WWW""",
    "candle": """
.Y.
.A.
WWW
WWW
WWW
WWW""",
    # the porch light
    "porch": """
.KKK.
KLLLK
KLLLK
KLLLK
.KKK.
..K..""",
    "moon_hid": """
..ww..
.wwww.
wwwww.
wwww..
.ww...""",
}


def alarm_clock(s, d):
    """The 3:30 alarm clock (user 2026-12-06: "can you come up with a better 3AM clock image"): a cream face with a red
    rim, twin red bells and the hammer on top, little legs, hour ticks, the hour hand between 3 and 4, the minute hand
    straight down, a red centre pin. d = face diameter in pixels (odd)."""
    import math
    d = max(9, d | 1)
    r = d // 2
    bell = max(3, d // 3) | 1
    top = bell // 2 + 2                         # room above the face for the bells
    W, H = d + 2, d + top + 2
    cx, cy = W // 2, top + r

    def draw(dr, im):
        red, dark, cream = (216, 12, 82, 255), (20, 18, 30, 255), (252, 238, 200, 255)
        silver, shade = (200, 205, 220, 255), (120, 124, 140, 255)
        for sx in (-1, 1):                      # the bells: silver domes above the face, tilted out
            bx, by = cx + sx * round(r * 0.78), cy - round(r * 0.78) - 1
            dr.ellipse([bx - bell // 2, by - bell // 2, bx + bell // 2, by + bell // 2], fill=shade)
            dr.ellipse([bx - bell // 2, by - bell // 2, bx + bell // 2 - (sx > 0), by + bell // 2 - 1], fill=silver)
        dr.line([(cx, top - 1), (cx, cy - r)], fill=silver)                       # the hammer
        dr.line([(cx - 1, max(0, top - 2)), (cx + 1, max(0, top - 2))], fill=silver)
        for sx in (-1, 1):                      # the legs
            lx = cx + sx * round(r * 0.62)
            dr.line([(lx, cy + r - 1), (lx + sx, H - 1)], fill=silver, width=1 if d < 17 else 2)
        dr.ellipse([cx - r - 1, cy - r - 1, cx + r + 1, cy + r + 1], fill=red)    # the rim
        if d >= 17:
            dr.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(150, 8, 52, 255))
        ir = r - (1 if d >= 17 else 0)
        dr.ellipse([cx - ir + 1, cy - ir + 1, cx + ir - 1, cy + ir - 1], fill=cream)
        for h in range(12):                     # hour ticks: 12 / 3 / 6 / 9 always, the rest on bigger faces
            if h % 3 and d < 15:
                continue
            a = math.radians(h * 30)
            tr = ir - 2
            dr.point((round(cx + tr * math.sin(a)), round(cy - tr * math.cos(a))), fill=dark)

        def hand(deg, length, width):
            a = math.radians(deg)
            dr.line([(cx, cy), (round(cx + length * math.sin(a)), round(cy - length * math.cos(a)))],
                    fill=dark, width=width)
        hand(180, ir * 0.78, 1)                 # minute hand: :30, straight down
        hand(105, ir * 0.5, 2 if d >= 15 else 1)  # hour hand: half way from 3 to 4
        dr.point((cx, cy), fill=red)
    return s.drawn(f"tr_alarm{d}", W, H, draw)


def art(s, name, scale=1, flip=False):
    if name == "clock":
        return alarm_clock(s, 13 * scale)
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
    return s.drawn(f"tr_{name}{scale}{'f' if flip else ''}", w * scale, h * scale, draw)


def art_big(s, name, f=1.5, flip=False):
    """ART sprite drawn f times larger (fractional scale)."""
    if name == "clock":
        return alarm_clock(s, round(11 * f))
    rows = [r for r in ART[name].strip("\n").splitlines() if r.strip()]
    w, h = max(len(r) for r in rows), len(rows)
    rows = [r.ljust(w, ".") for r in rows]
    if flip:
        rows = [r[::-1] for r in rows]
    W, H = round(w * f), round(h * f)

    def draw(d, im):
        for y, row in enumerate(rows):
            for x, ch in enumerate(row):
                if ch in PAL:
                    d.rectangle([round(x * f), round(y * f), round((x + 1) * f) - 1, round((y + 1) * f) - 1],
                                fill=PAL[ch] + (255,))
    return s.drawn(f"tr_{name}x{round(f * 100)}{'f' if flip else ''}", W, H, draw)


def sky(s, key, top=STORM_TOP, bot=STORM_BOT, w=None, h=None):
    W, H = w or s.W, h or s.H

    def draw(d, im):
        for y in range(H):
            f = y / max(1, H - 1)
            d.line([(0, y), (W - 1, y)], fill=tuple(int(top[i] + (bot[i] - top[i]) * f) for i in range(3)) + (255,))
    return s.drawn(f"{key}{W}x{H}", W, H, draw)


def skyline(s, w=None, h=None, lit=0.0, key="tr_city"):
    """The empty city at night: dark blocks along the bottom, lit windows by `lit` 0..1."""
    import random
    W, H = w or s.W, h or s.H

    def draw(d, im):
        rnd = random.Random(W * 7 + H)
        x = 0
        while x < W:
            bw = rnd.randint(4, 8)
            bh = rnd.randint(H // 4, H // 2)
            d.rectangle([x, H - bh, min(W - 1, x + bw - 1), H - 1], fill=(52, 54, 92, 255))
            d.line([(x, H - bh), (min(W - 1, x + bw - 1), H - bh)], fill=(92, 142, 224, 255))
            for wy in range(H - bh + 2, H - 1, 3):
                for wx in range(x + 1, min(W - 1, x + bw - 1), 2):
                    if rnd.random() < lit:
                        d.point((wx, wy), fill=(255, 220, 120, 255))
            x += bw + rnd.randint(0, 2)
    return s.drawn(f"{key}{W}x{H}l{round(lit * 100)}", W, H, draw)


def bolt_path(s, w, h, seed=0, col=BOLT, key="tr_zap"):
    """A jagged lightning stroke from top to bottom of a w x h box (transparent around it)."""
    import random

    def draw(d, im):
        rnd = random.Random(seed * 131 + w * 7 + h)
        x, y = rnd.randint(w // 3, 2 * w // 3), 0
        while y < h - 1:
            ny = min(h - 1, y + rnd.randint(2, 4))
            nx = max(0, min(w - 1, x + rnd.randint(-3, 3)))
            d.line([(x, y), (nx, ny)], fill=col + (255,), width=2)      # user: "slightly wider"
            d.line([(x + 1, y), (nx + 1, ny)], fill=col + (255,))
            if rnd.random() < 0.25:     # a fork
                fx = max(0, min(w - 1, nx + rnd.choice((-1, 1)) * rnd.randint(2, 4)))
                d.line([(nx, ny), (fx, min(h - 1, ny + 3))], fill=(180, 170, 255, 255), width=2)
            x, y = nx, ny
    return s.drawn(f"{key}{w}x{h}s{seed}", w, h, draw)


def times(s, prefix, t0=0.0, t1=1e9):
    return [t for w, t, _ in s.cues.words if w.lower().strip(",.!?'\"()").startswith(prefix) and t0 <= t < t1]


DEFAULT_SPANS = [(40.5, 52.5), (76.0, 112.0), (143.0, 175.0)]


def choruses(s):
    c = s.cues
    spans = SPANS or DEFAULT_SPANS
    out = []
    for a, z in spans:
        z = min(z, c.duration - 1.0)
        words = [t for _, t, _ in c.words if a <= t < z]
        thunder = times(s, "thunder", a, z)
        strike = times(s, "lightning", a, z) + times(s, "strike", a, z)
        bars = c.bars_in(a, z) or [a]
        light = thunder[0] if thunder else (words[0] if words else c.beat_after(a + 0.2))
        onyx = strike[0] if strike else bars[min(2, len(bars) - 1)]
        opal1 = bars[len(bars) // 2]
        sky2 = thunder[-1] if thunder and thunder[-1] > opal1 + 0.5 else (
            words[-1] if words and words[-1] > opal1 + 1 else bars[-1])
        out.append(dict(a=a, z=z, words=words, text=thunder, merry=thunder, lightning=light, onyx=onyx,
                        sky1=onyx + 1.0, opal1=opal1, sky2=sky2, opal2=min(sky2 + 1.2, z - 0.3),
                        sunshine=None, sleepless=None, rounds=thunder, happy=thunder, boys=strike, snow=strike,
                        diego=thunder, thunder=thunder, strike=strike))
    return out


def runs(s):
    return [(h["a"], h["z"]) for h in choruses(s)]


def verses(s):
    end = s.cues.duration - 0.2
    marks = [0.4] + [t for h in choruses(s) for t in (h["a"], h["z"])] + [end]
    return [(a, b) for a, b in zip(marks[::2], marks[1::2])]


def rainfall(s, t0, t1, x0=None, x1=None, *, n=12, seed=0, z=26, color=None, **_):
    """Snow falling like rain (user 2026-12-06: "add snow falling like rain" - then "the falling rain is way too
    fast"): one native Snowflakes effect, driving, at a moderate speed. n ~ how heavy -> flake count; x0 / x1 are
    ignored (it fills the width). Pictures per drop piled up 70 layers; Meteors at speed 30 was too fast."""
    from matrix_scenes import Fx, palette, snap
    if t1 - t0 < 0.3:
        return 0
    st = {"E_CHOICE_Falling": "Driving", "E_SLIDER_Snowflakes_Count": str(max(4, min(30, n // 2 + 4))),
          "E_SLIDER_Snowflakes_Speed": "10", "E_SLIDER_Snowflakes_Type": "1",
          "T_TEXTCTRL_Fadein": "0.40", "T_TEXTCTRL_Fadeout": "0.40"}
    cols = (color,) if color else ((255, 255, 255), (200, 220, 255))
    s.fx.append(Fx("Snowflakes", snap(t0), snap(t1), st, palette(*cols), z,
                   dict(count=int(st["E_SLIDER_Snowflakes_Count"]), speed=10)))
    return 1


def flicker(s, keys, t0, t1, x, y, z=20, every=0.25):
    t, i = t0, 0
    while t < t1 - 0.01:
        s.pic(keys[i % len(keys)], t, min(t1, t + every), x, y, z=z)
        t += every
        i += 1


def walker(s, keys, t0, t1, p0, p1, z=20, beats=None):
    """Move from p0 to p1 over t0..t1, switching frames `keys` on every beat."""
    marks = [t0] + [t for t in (beats if beats is not None else s.cues.beats_in(t0 + 0.05, t1 - 0.05))] + [t1]
    span = max(1e-6, t1 - t0)

    def at(t):
        f = (t - t0) / span
        return p0[0] + (p1[0] - p0[0]) * f, p0[1] + (p1[1] - p0[1]) * f
    for i, (a, b) in enumerate(zip(marks, marks[1:])):
        s.pic(keys[i % len(keys)], a, b, *at(a), to=at(b), z=z)


def violin_scene(s, a, b, cx, vy=None, f=None):
    """The outro fiddle (user: "at 3:20 are you able to animate a violin playing on the tree?"): the violin stands
    on the tree, the bow saws across the strings each beat (a long stroke out, back on the next beat), white
    sparkles fly off the strings on the bars."""
    f = f or (1.5 if s.H > 60 else 1.0)
    v = art_big(s, "violin", f)
    vw, vh = s.size(v)
    vy = s.H * 0.45 if vy is None else vy                 # user: "needs to be higher on the trees"
    s.show(v, a, b, cx, vy, enter="fade", enter_s=0.6, exit="fade", exit_s=0.6, z=12)
    bl = round(15 * f)

    def bow(d, im):
        d.line([(0, 0), (bl - 1, round(3 * f))], fill=(140, 90, 40, 255))           # the stick
        d.line([(0, 1), (bl - 1, round(3 * f) + 1)], fill=(255, 236, 170, 255))     # the hair
    bk = s.drawn(f"tr_bow{bl}", bl, round(3 * f) + 2, bow)
    by = vy + vh * 0.18                                  # across the strings, just above the bridge
    beats = [a + 0.6] + s.cues.beats_in(a + 0.8, b - 0.7) + [b - 0.6]
    for k, (p, q) in enumerate(zip(beats, beats[1:])):
        x0, x1 = (cx - 5 * f, cx + 5 * f) if k % 2 == 0 else (cx + 5 * f, cx - 5 * f)
        s.pic(bk, p, q, x0, by, to=(x1, by), z=14)
    for t in s.cues.bars_in(a + 1, b - 1):
        s.ring(t, cx, by, WHITE, r=7 * f, width=1, dur=0.4, z=13)


GUITAR_ROWS = """
....mnm....
....nnn....
....mnm....
....WWW....
....NwN....
....NwN....
....wWw....
....NwN....
....NwN....
....wWw....
....NwN....
....NwN....
....wWw....
....NwN....
....NwN....
....NwN....
...AAwAA...
..AAAwAAA..
.AAAAwAAAA.
.AAAKKKAAA.
.AAAKKKAAA.
..AAAwAAA..
..AAAwAAA..
.AAAAwAAAA.
AAAAAwAAAAA
AAAAnnnAAAA
AAAAAAAAAAA
.AAAAAAAAA.
..AAAAAAA.."""
GUITAR_COL = {"A": (210, 138, 8), "a": (120, 70, 6), "K": (20, 14, 10), "N": (110, 70, 34), "n": (66, 40, 18),
              "m": (200, 205, 220), "W": (235, 230, 215), "w": (235, 230, 215)}

# an electric guitar (Friends In Low Places' solo, user 2026-12-06: "it is more of an electric guitar solo .. not an
# acoustic guitar"): a cherry-red double-cutaway solid body, white pickguard, three pickups, knobs; same neck
ELECTRIC_ROWS = """
....mnm....
....nnn....
....mnm....
....WWW....
....NwN....
....NwN....
....wWw....
....NwN....
....NwN....
....wWw....
....NwN....
....NwN....
....wWw....
....NwN....
....NwN....
.A..NwN..A.
.AA.NwN.AA.
.AAAPwPAAA.
.AAPPKPPAA.
..APPwPPA..
..APPKPPA..
..AAPwPAA..
.AAAAKAAAA.
AAAAAwAAAAA
AAAAnnnAAmA
AAAAAAAAmAA
.AAAAAAAAA.
..AAAAAAA.."""
ELECTRIC_COL = dict(GUITAR_COL, A=(200, 20, 40), a=(110, 10, 22), P=(240, 240, 240), K=(20, 20, 24))

def _guitar_parts(f, tilt, electric=False):
    """The acoustic guitar as a PIL image (body outlined darker), rotated `tilt` degrees clockwise (neck to the
    upper RIGHT, the way Garth holds it in the video - user 2026-12-06), plus where its sound hole and neck frets
    ended up. The strumming hand comes down across the strings from above (guitar_scene), not from underneath."""
    from PIL import Image
    rows = [r for r in (ELECTRIC_ROWS if electric else GUITAR_ROWS).strip("\n").splitlines()]
    col = ELECTRIC_COL if electric else GUITAR_COL
    w, h = len(rows[0]), len(rows)
    base = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    for y, row in enumerate(rows):
        for x, ch in enumerate(row):
            if ch in col:
                base.putpixel((x, y), col[ch] + (255,))
    for y, row in enumerate(rows):                    # darker rim round the body
        for x, ch in enumerate(row):
            if ch == "A" and any(not (0 <= x + dx < w and 0 <= y + dy < h) or rows[y + dy][x + dx] == "."
                                 for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1))):
                base.putpixel((x, y), col["a"] + (255,))
    big = base.resize((max(1, round(w * f)), max(1, round(h * f))), Image.NEAREST)

    def mark(px, py):                                  # follow one point through the same scale / rotation / crop
        from PIL import ImageDraw
        m = Image.new("L", big.size, 0)
        mx, my = px * f, py * f                        # a 3x3 blob: a single pixel can vanish in a NEAREST rotation
        ImageDraw.Draw(m).rectangle([mx - 1, my - 1, mx + 1, my + 1], fill=255)
        return m.rotate(-tilt, expand=True, resample=Image.NEAREST)
    img = big.rotate(-tilt, expand=True, resample=Image.NEAREST)
    box = img.getbbox()
    img = img.crop(box)

    def where(px, py):
        m = mark(px, py).crop(box)
        b = m.getbbox() or (0, 0, 1, 1)
        return (b[0] + b[2]) / 2, (b[1] + b[3]) / 2
    return img, where(5, 19.5), [where(5, y) for y in (5, 8, 11, 14)]


def guitar_scene(s, a, b, cx, cy, f=1.0, tilt=12, key="tr_gtr", electric=False):
    """The guitar being played (user 2026-12-06: the violin at 3:03 "is not right .. change that to a guitar with
    perhaps a little hand or something to make it seem like it is playing"): a strumming hand over the sound hole -
    down on each beat, back up on the off-beat - and fretting fingers that move to a new chord each bar."""
    img, hole, frets = _guitar_parts(f, tilt, electric)
    k = s.drawn(f"{key}{round(f * 100)}t{tilt}{'e' if electric else ''}", img.width, img.height, lambda d, im: im.paste(img, (0, 0)))
    s.show(k, a, b, cx, cy, enter="fade", enter_s=0.6, exit="fade", exit_s=0.6, z=12)
    ox, oy = cx - img.width / 2, cy - img.height / 2
    hs = max(3, round(3 * f))
    skin = (252, 212, 190, 255)

    def hand(d, im):
        d.rectangle([0, 1, hs - 1, hs - 1], fill=skin)
        d.rectangle([1, 0, hs - 2, 0], fill=skin)
        d.point((hs - 1, hs - 1), fill=(255, 255, 255, 255))           # the pick
    hk = s.drawn(f"tr_hand{hs}", hs, hs, hand)
    fk = s.drawn(f"tr_fing{hs}", max(2, hs - 1), 2, lambda d, im: d.rectangle([0, 0, hs, 1], fill=skin))
    # strum ACROSS the strings, over the body on the bridge side of the sound hole, the hand coming down from above
    ax, ay = frets[0][0] - hole[0], frets[0][1] - hole[1]          # along the neck (towards the headstock)
    n = max(1e-6, (ax * ax + ay * ay) ** 0.5)
    ax, ay = ax / n, ay / n
    px, py = -ay, ax                                                # across the strings
    if py > 0:
        px, py = -px, -py                                           # pointing up
    hx, hy = ox + hole[0] - ax * 2.5 * f, oy + hole[1] - ay * 2.5 * f
    swing = max(2, round(2.5 * f))
    top, bot = (hx + px * swing, hy + py * swing), (hx - px * swing, hy - py * swing)
    marks = [a + 0.4] + s.cues.beats_in(a + 0.5, b - 0.5) + [b - 0.4]
    for i, (p, q) in enumerate(zip(marks, marks[1:])):
        mid = (p + q) / 2
        s.pic(hk, p, mid, *top, to=bot, z=14)                       # down-stroke on the beat
        s.pic(hk, mid, q, *bot, to=top, z=14)                       # up-stroke on the off-beat
    bars = [a + 0.4] + (s.cues.beats_in if electric else s.cues.bars_in)(a + 0.5, b - 0.5) + [b - 0.4]
    for i, (p, q) in enumerate(zip(bars, bars[1:])):     # a solo walks the fretting hand up and down every beat
        fx, fy = frets[(0, 2, 1, 3)[i % 4]]
        s.pic(fk, p, q, ox + fx, oy + fy, z=14)

"""Shared pixel art, colours and timing for KISS 'Rock And Roll All Nite' (YouTube K9paKQ9VdRA, a visualizer, 168 s;
music out ~163.8, sequence trimmed to 164.3). No video on the garage (user): both doors carry a story.

The look (user 2026-12-13: "go with your christmas glam band concept"): an ORIGINAL Christmas glam-rock band - no
band likenesses, no real stage make-up designs. Four members in white face paint with holiday make-up:
  Snow   (singer)  ice-blue snowflake on the cheek, silver suit
  Candy  (guitar)  candy-stripe cheeks, red suit, gold guitar
  Rudy   (bass)    antlers + red nose, green suit, red bass
  Holly  (drums)   holly leaves + a berry by the eye, black, behind a kit with a wreath on the bass drum
Stage black, hot red, silver / ice-blue, stage gold, with Christmas red / green in the hooks; pyro, lightning bolts,
amps, a disco ball, presents.
  intro  0-13.6     guitar riff
  v1     13.6-36.2
  pre1   36.2-46.1
  ch1    46.1-75.6  the title hook x4
  v2     75.6-92.9
  pre2   92.9-108.9
  ch2    108.9-127.5
  ch3    127.5-153.3 the hook to the end
  outro  153.3-163.8 riff out
Words from lrclib 8278488 (synced, aligned, similarity 0.90). Hook words: 'rock' (title), 'party', 'night'.
"""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

RED, WHITE, GREEN, GOLD = (224, 16, 32), (255, 255, 255), (24, 176, 48), (255, 192, 32)
ICE, SILVER, BLUE = (160, 200, 255), (200, 205, 220), (32, 64, 255)
DRED, DGREEN, NIGHT, STAGE = (112, 8, 16), (10, 80, 24), (6, 4, 16), (24, 20, 30)
ORANGE = (255, 110, 10)       # flame cores only
BROWN = (150, 90, 40)

from song_palette import load as _load_palette  # noqa: E402
STORY = "F:/ShowFolderAI/KISS-Rock-And-Roll-All-Nite.story.json"
PALETTE = _load_palette(STORY)

PAL = {"K": (20, 18, 26), "k": (70, 70, 84), "S": SILVER, "W": WHITE, "R": RED, "G": GREEN, "Y": GOLD, "I": ICE,
       "B": BROWN, "N": (255, 40, 40), "g": DGREEN, "y": (180, 120, 10), "r": DRED, "O": ORANGE, "U": BLUE,
       "w": (150, 150, 165)}

ART = {
    # ---- the band (13 wide, 20 tall; Holly is shown behind the kit) ----
    "snow": """
...KKKKKKK...
..KKKKKKKKK..
.KKKWWWWWKKK.
.KKKWKWKWKKK.
.KKIWWWWWKKK.
..KKWWRWWKK..
....WWWWW....
.....SSS.....
.W.SSSSSSS.W.
.S.SSSISSS.S.
..SSSIIISSS..
...SSSISSS...
...SSSSSSS...
....KKKKK....
....KK.KK....
....KK.KK....
....KK.KK....
....KK.KK....
...SSS.SSS...
...SSS.SSS...
""",
    "snow_up": """
.W.........W.
.S.KKKKKKK.S.
.SKKKKKKKKKS.
.SKKWWWWWKKS.
.SKKWKWKWKKS.
..SIWWWWWKS..
..SKWWRWWKS..
...SWWWWWS...
...SSSSSSS...
...SSSISSS...
...SSIIISS...
...SSSISSS...
...SSSSSSS...
....KKKKK....
...KK...KK...
...KK...KK...
..KK.....KK..
..KK.....KK..
.SSS.....SSS.
.SSS.....SSS.
""",
    "candy": """
...KKKKKKK...
..KKKKKKKKK..
.KKKWWWWWKKK.
.KKKWKWKWKKK.
.KKRWWWWWRKK.
.KKKWWRWWKKK.
....WWWWW....
.....RRR.....
...RRRRRRR...
..RRRWRWRRRW.
..W.RRRRRR...
..YYY.RRR.SSS
.YYYYKKKKSSS.
.YYYYKRRS....
..YY.KK.KK...
.....KK.KK...
.....KK.KK...
.....KK.KK...
....RRR.RRR..
....WWW.WWW..
""",
    "deer": """
.B.B.....B.B.
..BB.....BB..
...BKKKKKB...
..KKKKKKKKK..
.KKKWWWWWKKK.
.KKKWKWKWKKK.
.KKKWWNWWKKK.
..KKWWRWWKK..
....WWWWW....
.....GGG.....
...GGGGGGG...
..GGGYGYGGGW.
..W.GGGGGG...
..RRR.GGG.SSS
.RRRRKKKKSSS.
.RRRRKKKS....
..RR.KK.KK...
.....KK.KK...
....GGG.GGG..
....YYY.YYY..
""",
    "holly": """
...KKKKKKK...
..KKKKKKKKK..
.KKGWWWWWKKK.
.KGRWKWKWKKK.
.KKGWWWWWKKK.
..KKWWRWWKK..
....WWWWW....
.....KKK.....
...KKKKKKK...
..KKKGKGKKK..
.W.KKKKKKK.W.
.S.KKKKKKK.S.
""",
    "holly_hit": """
.S.........S.
.W.KKKKKKK.W.
.KKKKKKKKKKK.
.KKGWWWWWKKK.
.KGRWKWKWKKK.
.KKGWWWWWKKK.
..KKWWRWWKK..
....WWWWW....
.....KKK.....
...KKKKKKK...
..KKKGKGKKK..
...KKKKKKK...
""",
    "kit": """
YYYYY.................YYYYY
..Y.....................Y..
..k.....................k..
..k.....................k..
..k.RRRR.........RRRR...k..
..k.RWWR.........RWWR...k..
..k.RRRR.........RRRR...k..
..k......KKKKKKKKK......k..
........KWWWWWWWWWK........
.RRRR..KWWGGGGGGGWWK..RRRR.
RWWWWR.KWGWWWWWWWGWK.RWWWWR
RWWWWR.KWGWWWRWWWGWK.RWWWWR
RRRRRR.KWGWWWWWWWGWK.RRRRRR
.k..k..KWWGGGGGGGWWK..k..k.
.k..k...KWWWWWWWWWK...k..k.
.........KKKKKKKKK.........
""",
    # ---- stage gear ----
    "amp": """
kkkkkkkkk
kSSSSSSSk
kKKKKKKKk
kKkKkKkKk
kKKKKKKKk
kKkKkKkKk
kKKKKKKKk
kkkkkkkkk
""",
    "guitar": """
......SS
.....SS.
....SS..
...SS...
.YYS....
YYYYY...
YYKYY...
.YYY....
""",
    "bolt": """
...YYY
..YYY.
.YYY..
YYYYYY
..YYY.
.YYY..
.YY...
YY....
Y.....
""",
    "pick": """
YYYYY
YYYYY
.YYY.
..Y..
""",
    "note": """
..YYY
..Y.Y
..Y.Y
YYY.Y
YY.YY
""",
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
""",
    "present2": """
....YY.YY....
...Y..Y..Y...
....YYYYY....
RRRRRRYRRRRRR
RRRRRRYRRRRRR
YYYYYYYYYYYYY
RRRRRRYRRRRRR
RRRRRRYRRRRRR
RRRRRRYRRRRRR
""",
    "star": """
.....Y.....
....YYY....
YYYYYYYYYYY
.YYYYYYYYY.
..YYYYYYY..
..YYY.YYY..
.YY.....YY.
""",
    "hat": """
.......WW
.....RR.W
...RRRR..
..RRRRRR.
.RRRRRRR.
WWWWWWWWW
""",
    "lighter": """
.Y.
YOY
.O.
.S.
.S.
.S.
""",
    "heart": """
.RR.RR.
RRRRRRR
RRRRRRR
.RRRRR.
..RRR..
...R...
""",
}


def _pose(base, top, legs):
    """A pose: rows top.. of `base` (or new rows) + new leg rows; every row 13 wide."""
    rows = [r for r in ART[base].strip("\n").splitlines() if r.strip()] if isinstance(top, int) else top
    rows = (rows[:top] if isinstance(top, int) else rows) + legs
    assert all(len(r) == 13 for r in rows), (base, [r for r in rows if len(r) != 13])
    return "\n" + "\n".join(rows) + "\n"


# ---- band poses (user 2026-12-14: rock-show poses - horns, jumps, kicks, stomps, sticks up; our own band only)
ART["snow_horns"] = _pose("snow", [          # rock-horns hand up (viewer's right)
    "..........W.W",
    "..........WWW",
    "...KKKKKKK.S.",
    "..KKKKKKKKKS.",
    ".KKKWWWWWKKS.",
    ".KKKWKWKWKKS.",
    ".KKIWWWWWKS..",
    "..KKWWRWWKS..",
    "....WWWWWS...",
    ".....SSSS....",
    ".W.SSSSSSS...",
    ".S.SSSISSS...",
    "..SSSIIISS...",
    "...SSSISSS...",
    "...SSSSSSS...",
    "....KKKKK....",
    "....KK.KK....",
    "...KK...KK...",
    "..SSS...SSS..",
    "..SSS...SSS.."], [])
ART["candy_kick"] = _pose("candy", 14, [      # high kick, guitar on
    ".....KK..KKK.",
    ".....KK...KKR",
    "....RRR....WW",
    "....WWW......"])
ART["candy_jump"] = _pose("candy", [          # in the air, knees up, guitar neck raised
    "...KKKKKKK..S",
    "..KKKKKKKKKS.",
    ".KKKWWWWWKS..",
    ".KKKWKWKWKS..",
    ".KKRWWWWWSK..",
    ".KKKWWRWWSK..",
    "....WWWWS....",
    ".....RRS.....",
    "..WRRRRSRR...",
    "..RRRWSWRRRW.",
    "...YYSRRRR...",
    "..YYYYYRR....",
    ".YYYYYKKK....",
    "..YYYKKKKK...",
    "...KK...KK...",
    "..KK.....KK..",
    ".RRR.....RRR.",
    ".WWW.....WWW."], [])
ART["deer_stomp"] = _pose("deer", 16, [       # wide stance, left boot up
    "....KK...KK..",
    "..GGG.....KK.",
    "..YYY....GGG.",
    ".........YYY."])
ART["deer_stomp2"] = _pose("deer", 16, [      # wide stance, right boot up
    "...KK...KK...",
    "..KK.....GGG.",
    ".GGG.....YYY.",
    ".YYY........."])
_HOLLY_LEGS = [
    "...KKKKKKK...",
    "....KKKKK....",
    "....KK.KK....",
    "....KK.KK....",
    "....KK.KK....",
    "....KK.KK....",
    "...GGG.GGG...",
    "...YYY.YYY..."]
ART["holly_stand"] = _pose("holly", 12, _HOLLY_LEGS)          # sticks down at his sides
ART["holly_sticks"] = _pose("holly_hit", 12, _HOLLY_LEGS)     # both sticks up over his head
ART["holly_sticks2"] = _pose("holly_hit", [                  # sticks crossed - the twirl
    ".....S.S.....",
    "..W...S...W..",
    "...WKKKKKKW..",
    ".KKGWWWWWKKK.",
    ".KGRWKWKWKKK.",
    ".KKGWWWWWKKK.",
    "..KKWWRWWKK..",
    "....WWWWW....",
    ".....KKK.....",
    "...KKKKKKK...",
    "..KKKGKGKKK..",
    "...KKKKKKK..."], _HOLLY_LEGS)
POSES = {   # each member's base frame and the poses that go with the beat
    "snow": ("snow", ["snow_up", "snow_horns"]),
    "candy": ("candy", ["candy_kick", "candy_jump"]),
    "deer": ("deer", ["deer_stomp", "deer_stomp2"]),
    "holly": ("holly_stand", ["holly_sticks", "holly_sticks2"]),
}


def _xmid(name):
    """The drawn pixels' horizontal centre minus the grid's, in sprite pixels (pictures are cropped to their pixels)."""
    rows = rows_of(name)
    xs = [x for r in rows for x, ch in enumerate(r) if ch in PAL]
    return (min(xs) + max(xs) + 1) / 2 - len(rows[0]) / 2


def perform(s, base, a, b, x, y, events, spr, scale=1.0, *, hits=(), amp=1, enter="bottom", enter_s=0.6,
            exit_s=0.8, z=20):
    """A member on stage a..b: the `base` frame centred at (x, y), hopping on `hits`, switched to a pose for each
    event (t, pose_name, dur, lift) - lift raises it (jumps). Poses keep the feet on the floor and the body centre.
    Events that would overlap the last one are skipped."""
    key = spr(base)
    bh = s.size(key)[1]
    segs, t = [], a + enter_s
    for h, pn, dur, lift in sorted(events):
        if h < t + 0.15 or h + dur > b - 0.3:
            continue
        segs.append((base, t if segs else a, h, 0))
        segs.append((pn, h, h + dur, lift))
        t = h + dur
    segs.append((base, t if segs else a, b, 0))
    for i, (n, p, q, lift) in enumerate(segs):
        if q - p < 0.03:
            continue
        last = i == len(segs) - 1
        k = spr(n)
        if i == 0:
            s.show(k, p, q, x, y, enter=enter, exit="fade" if last else None, enter_s=enter_s, exit_s=exit_s,
                   hits=[h for h in hits if p + enter_s < h < q - 0.3], amp=amp, z=z)
        elif n == base:
            s.hold(k, p, q, x, y, hits=[h for h in hits if p + 0.05 < h < q - 0.3], amp=amp,
                   fade_out=exit_s if last else 0, z=z)
        else:
            ph = s.size(k)[1]
            px = x + (_xmid(n) - _xmid(base)) * scale
            s.pic(k, p, q, px, y + (bh - ph) / 2 - lift, z=z)


def pose_events(s, member, a, b, F=1):
    """(base name, [(t, pose name, dur, lift)]) for a member over a..b: choruses on beats, verses / pre on bars,
    the hook words on top."""
    base, _ = POSES[member]
    kind = KIND.get(next((n for n, (p, q) in PARTS if p <= a < q), "v1"), "verse")
    chorus = kind == "chorus"
    bt = s.cues.beats_in(a + 1, b) if chorus else s.cues.bars_in(a + 1, b)
    ev = []
    if member == "snow":
        ev += [(t, "snow_up", 1.2, 0) for t in hooks(s, a, b)]
        ev += [(t, "snow_horns", 1.0, 0) for t in times(s, "night", a, b)]
        if not chorus:
            ev += [(t, "snow_horns", 0.5, 0) for t in bt[1::2]]
    elif member == "candy":
        ev += [(t, "candy_jump", 0.55, round(3 * F)) for t in times(s, "party", a, b)]
        ev += [(t, "candy_kick", 0.3, 0) for t in bt[1::2]]
    elif member == "deer":
        ev += [(t, ("deer_stomp", "deer_stomp2")[j % 2], 0.25, 0) for j, t in enumerate(bt)]
    elif member == "holly":
        ev += [(t, "holly_sticks", 0.8, 0) for t in hooks(s, a, b)]
        ev += [(t, ("holly_sticks", "holly_sticks2")[j % 2], 0.25, 0) for j, t in enumerate(bt)]
    return base, ev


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
    return s.drawn(f"kiss_{name}{scale}{'f' if flip else ''}{tag}", w * scale, h * scale, draw)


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
    return s.drawn(f"kiss_{name}x{round(f * 100)}t{round(fy * 100)}{'f' if flip else ''}", W, H, draw)


def fit(s, name, maxw, fmax=3.0, fy=1.0, flip=False):
    return art_big(s, name, max(1.0, min(fmax, maxw / len(rows_of(name)[0]))), fy, flip)


def sky(s, key, top=NIGHT, bot=(40, 10, 40), w=None, h=None):
    W, H = w or s.W, h or s.H

    def draw(d, im):
        for y in range(H):
            f = y / max(1, H - 1)
            d.line([(0, y), (W - 1, y)], fill=tuple(int(top[i] + (bot[i] - top[i]) * f) for i in range(3)) + (255,))
    return s.drawn(f"kiss_{key}{W}x{H}", W, H, draw)


def spinner(s, keys_fn, t0, t1, x, y, step=0.1, z=20, fade_out=0.0, steps=8):
    """Something animated: keys_fn(k) gives the picture at step k (of `steps`), swapped every `step` s."""
    t, k = t0, 0
    while t < t1 - 0.02:
        q = min(t1, t + step)
        s.pic(keys_fn(k % steps), t, q, x, y, fade_out=fade_out if q >= t1 - 0.02 else 0, z=z)
        t, k = q, k + 1


def flame(s, w, h, phase, cols=(RED, ORANGE, GOLD)):
    """A pyro flame column w x h, flickering with phase (0..5)."""
    def draw(d, im):
        cx = (w - 1) / 2
        for y in range(h):
            u = y / max(1, h - 1)                       # 0 top .. 1 bottom
            hw = (w / 2) * (0.25 + 0.75 * u) * (0.85 + 0.15 * math.sin(phase * 1.7 + y * 0.9))
            off = math.sin(phase * 2.1 + y * 0.6) * (1 - u) * w * 0.15
            for x in range(w):
                dx = abs(x - cx - off)
                if dx <= hw:
                    k = 0 if dx > hw * 0.6 else (1 if dx > hw * 0.25 or u < 0.4 else 2)
                    d.point((x, y), fill=cols[k] + (255,))
    return s.drawn(f"kiss_flame{w}x{h}_{phase % 6}_{cols[0][0]}{cols[1][1]}", w, h, draw)


def pyro(s, t0, t1, x, base_y, w, h, step=0.08, z=18, cols=(RED, ORANGE, GOLD)):
    """A flame shooting up from base_y (bottom): grows for 0.15 s, flickers, sinks for 0.2 s."""
    t, k = t0, 0
    while t < t1 - 0.02:
        q = min(t1, t + step)
        u = min(1.0, (t - t0) / 0.15, max(0.0, (t1 - t) / 0.2))
        hh = max(2, round(h * u))
        s.pic(flame(s, w, hh, k, cols), t, q, x, base_y - hh / 2, z=z)
        t, k = q, k + 1


def disco(s, d, phase):
    """A disco ball d across: silver tiles, a few lit per phase."""
    def draw(dr, im):
        c = (d - 1) / 2
        for y in range(d):
            for x in range(d):
                if math.hypot(x - c, y - c) > d / 2:
                    continue
                lit = (x * 3 + y * 5 + phase * 7) % 11 == 0
                tile = (x // 2 + y // 2) % 2
                dr.point((x, y), fill=(WHITE if lit else ((170, 175, 190) if tile else (110, 115, 130))) + (255,))
    return s.drawn(f"kiss_disco{d}_{phase % 8}", d, d, draw)


def xmas_tree(s, w, h):
    """A Christmas tree (w x h): green tiers, a gold garland, a brown trunk. Returns (key, ornament spots)."""
    trunk = max(2, round(h * 0.08))
    body = h - trunk
    spots = []

    def draw(dr, im):
        cx = (w - 1) / 2
        for k in range(3):
            y0, y1 = round(body * k / 3.6), round(body * (k + 1.6) / 3.6)
            hw0, hw1 = w * (0.06 + 0.1 * k), w * (0.3 + 0.1 * k)
            for y in range(y0, min(body, y1)):
                u = (y - y0) / max(1, y1 - y0)
                hw = hw0 + (hw1 - hw0) * u
                dr.line([(cx - hw, y), (cx + hw, y)], fill=(16, 120, 40, 255))
            gy, ghw = y0 + (y1 - y0) * 0.55, hw0 + (hw1 - hw0) * 0.55
            for x in range(round(cx - ghw) + 1, round(cx + ghw)):
                dr.point((x, round(gy + 1.5 * (1 - ((x - cx) / ghw) ** 2))), fill=GOLD + (255,))
            for j in range(4 + k):
                ux = (j + 0.5) / (4 + k)
                hwm = (hw0 + (hw1 - hw0) * 0.85) * 0.85
                spots.append((round(cx - hwm + 2 * hwm * ux), round(y0 + (y1 - y0) * (0.3 + 0.5 * (j % 2)))))
        dr.rectangle([round(cx) - 1, body, round(cx) + 1, h - 1], fill=BROWN + (255,))
    key = s.drawn(f"kiss_xtree{w}x{h}", w, h, draw)
    if not spots:
        s.images.pop(key, None)
        key = s.drawn(f"kiss_xtree{w}x{h}", w, h, draw)
    return key, spots


PARTS = [("intro", (0.0, 13.6)), ("v1", (13.6, 36.2)), ("pre1", (36.2, 46.1)), ("ch1", (46.1, 75.6)),
         ("v2", (75.6, 92.9)), ("pre2", (92.9, 108.9)), ("ch2", (108.9, 127.5)), ("ch3", (127.5, 153.3)),
         ("outro", (153.3, 163.8))]
KIND = {"intro": "intro", "v1": "verse", "v2": "verse", "pre1": "pre", "pre2": "pre", "ch1": "chorus",
        "ch2": "chorus", "ch3": "chorus", "outro": "outro"}
COLS = {"intro": (RED, SILVER), "v1": (RED, ICE), "pre1": (GOLD, RED), "ch1": (RED, GREEN), "v2": (ICE, GOLD),
        "pre2": (GOLD, ICE), "ch2": (GREEN, GOLD), "ch3": (RED, WHITE), "outro": (GOLD, RED)}
SPANS = [(46.1, 75.6), (108.9, 127.5), (127.5, 153.3)]
MUSIC_END = 163.8


def part(name):
    return dict(PARTS)[name]


def times(s, prefix, t0=0.0, t1=1e9):
    return [t for w, t, _ in s.cues.words if w.lower().strip(",.!?'\"()").startswith(prefix) and t0 <= t < t1]


def first(s, prefix, t0=0.0, t1=1e9, default=None):
    tt = times(s, prefix, t0, t1)
    return tt[0] if tt else default


def hooks(s, t0=0.0, t1=1e9):
    """The first 'rock' of each sung title hook ('rock' words > 2 s apart)."""
    out = []
    for t in times(s, "rock", t0, t1):
        if not out or t - out[-1] > 2.0:
            out.append(t)
    return out


def choruses(s):
    """The hook parts for the generic prop scripts: a, z and hook times under the key names they use."""
    out = []
    for a, z in SPANS:
        z = min(z, s.cues.duration - 1.0)
        bars = s.cues.bars_in(a, z) or [a]
        hook = times(s, "rock", a, z)
        h0 = hook[0] if hook else bars[0]
        h1 = hook[1] if len(hook) > 1 else bars[min(2, len(bars) - 1)]
        out.append(dict(a=a, z=z, kiss=h0, stars=h1, arms=h0, lightning=h0, onyx=h1, opal1=h1, sky2=h1, opal2=h0,
                        sunshine=h0, hook=hook))
    return out


def car(s, w, fy, phase):
    """An original red hot rod taking a Christmas tree home (tree tied on the roof), facing right, w LEDs wide;
    rows stretched by fy (tree buffers). phase 0..3 turns the wheels."""
    h = max(8, round(w * 0.72 * fy))

    def draw(d, im):
        X = lambda f: round(f * (w - 1))                       # noqa: E731
        Yp = lambda f: round(f * (h - 1))                      # noqa: E731
        RED_, DARK = (230, 20, 20), (120, 0, 10)
        # the tree on the roof
        top, base = Yp(0.02), Yp(0.38)
        for y in range(top, base + 1):
            u = (y - top) / max(1, base - top)
            hw = 0.03 * w + u * 0.2 * w
            for x in range(w):
                if abs(x - 0.43 * (w - 1)) <= hw:
                    d.point((x, y), fill=(0, 150, 30, 255) if (x + y) % 5 else (0, 90, 20, 255))
        for fx, fyy, col in ((0.36, 0.25, (255, 40, 40)), (0.5, 0.31, (255, 200, 40)), (0.44, 0.17, (80, 140, 255))):
            d.point((X(fx), Yp(fyy)), fill=col + (255,))
        d.point((X(0.43), top), fill=(255, 210, 40, 255))
        # cab with two windows
        d.polygon([(X(0.18), Yp(0.6)), (X(0.26), Yp(0.39)), (X(0.62), Yp(0.39)), (X(0.72), Yp(0.6))], fill=RED_ + (255,))
        d.line([(X(0.2), Yp(0.39)), (X(0.66), Yp(0.39))], fill=(150, 75, 20, 255))      # the rope
        wy0, wy1 = Yp(0.43), Yp(0.56)
        d.rectangle([X(0.28), wy0, X(0.43), wy1], fill=(170, 220, 255, 255))
        d.rectangle([X(0.47), wy0, X(0.63), wy1], fill=(170, 220, 255, 255))
        # body
        d.rectangle([X(0.0), Yp(0.6), X(1.0), Yp(0.84)], fill=RED_ + (255,))
        d.line([(X(0.04), Yp(0.71)), (X(0.9), Yp(0.71))], fill=(255, 190, 0, 255))         # gold stripe
        d.rectangle([X(0.94), Yp(0.62), X(1.0), Yp(0.69)], fill=(255, 255, 150, 255))      # headlight
        d.rectangle([X(0.0), Yp(0.62), X(0.03), Yp(0.69)], fill=(255, 80, 0, 255))         # tail light
        d.line([(X(0.0), Yp(0.84)), (X(1.0), Yp(0.84))], fill=DARK + (255,))
        # wheels: black tyres, silver hubs, a white spoke going round
        r = max(2, round(0.11 * w))
        ry = max(2, round(r * fy))
        for cx in (X(0.22), X(0.78)):
            cy = h - 1 - ry
            d.ellipse([cx - r, cy - ry, cx + r, cy + ry], fill=(25, 25, 25, 255))
            d.ellipse([cx - r // 2, cy - ry // 2, cx + r // 2, cy + ry // 2], fill=(170, 170, 185, 255))
            ang = phase * math.pi / 2
            d.point((round(cx + math.cos(ang) * r * 0.75), round(cy + math.sin(ang) * ry * 0.75)), fill=(255, 255, 255, 255))
    return s.drawn(f"kiss_car{w}x{h}_{phase % 4}", w, h, draw)


def rock_outfits(im, i):
    """DancingGirlnBoy.gif frame i (48x48, flat colours) restyled rock and roll (user 2026-12-14): him - a dark
    leather jacket open over a white tee, studded shoulders, red trousers, silver boots; her - a red top with gold
    sequins twinkling frame to frame, a black-and-white checker skirt, gold boots. Faces and hair unchanged."""
    im = im.convert("RGBA").copy()
    px = im.load()
    for y in range(im.height):
        for x in range(im.width):
            r, g, b, a = px[x, y]
            c = (r, g, b)
            new = None
            if c == (0, 127, 0):                                       # his shirt -> jacket + tee + studs
                new = (240, 240, 240) if 35 <= x <= 38 else ((205, 205, 220) if y <= 19 and x % 2 == 0 else (60, 60, 78))
            elif c == (0, 0, 255) and y >= 30:                         # his jeans -> red
                new = (225, 0, 0)
            elif c == (0, 0, 127):
                new = (115, 0, 0)
            elif c == (91, 45, 0) and y >= 40:                         # his shoes -> silver boots
                new = (185, 185, 200)
            elif c == (127, 0, 255):                                   # her top / her shoes
                if y >= 44:
                    new = (255, 190, 0)
                else:
                    new = (255, 205, 30) if (x // 2 + y // 2 + i) % 5 == 0 else (230, 0, 30)
            elif c == (255, 0, 127):                                   # her skirt -> checker
                new = (240, 240, 240) if (x // 3 + y // 3) % 2 == 0 else (45, 45, 55)
            if new:
                px[x, y] = new + (a,)
    return im

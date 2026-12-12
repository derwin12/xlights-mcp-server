"""Shared pixel art, colours and timing for 'This Is Halloween' (The Nightmare Before Christmas film clip, 2026-12-09;
DisneyMusicVEVO, 193.4 s, music ends 188.8 s). The first HALLOWEEN song through youtube-to-sequence (user: pure
Halloween colours, no Christmas red / green / gold; the Christmas props are recoloured, not left dark; spooky stories).

The clip: Halloween Town at night - ghosts swirling round the gate, the hanging tree, the witches, the Mayor's car, the
toxic-green fountain, Oogie Boogie's silhouette in the yellow moon, the scarecrow Pumpkin King bursting into flame, Jack
rising out of the fountain, the whole town singing round him.
Colours: pumpkin orange, witch purple, toxic-fountain green, the moon's yellow, ghost blue-white (+ blood red for
the flame finale). Faces: HalloweenSkull (Jack-like skeleton, 1L) and HalloweenPumpkin (2R), drawn with
scripts/halloween_face.py; both gnomes sing.

`choruses(s)` returns the hook runs with the key names the copied generic prop scripts expect: 'santa' = the 'this'
of each title line, 'town' = its 'halloween'.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from hlw_art import ART  # noqa: E402,F401

# song parts (phrases of fixed.json; sections.json gives the same parts to enhance_layout):
#   intro 0-14 (ghosts round the gate) / verse 1 14-32.3 / scream 1 32.3-43 / verse 2 43-62 (under the bed, stairs) /
#   town 62-81.1 / pre 81.1-90.4 / scream 2 90.4-95.5 / verse 3 95.5-121.4 (the clown, the shadow; a hook 112.8) /
#   big chorus 121.4-150 / PUMPKIN KING 150-156 (the scarecrow bursts into flame) / last hooks 156-170.1 /
#   la-la outro 170.1-188.8, silence to 193.4
SPANS: list[tuple[float, float]] = [(32.3, 43.0), (62.0, 81.1), (90.4, 95.5), (121.4, 150.0), (150.0, 170.1)]
DEFAULT_SPANS = SPANS

INTRO = (0.0, 14.0)
VERSE1 = (14.0, 32.3)
CHORUS1 = (32.3, 43.0)
VERSE2 = (43.0, 62.0)
CHORUS2 = (62.0, 81.1)
PRE1 = (81.1, 90.4)
CHORUS3 = (90.4, 95.5)
VERSE3 = (95.5, 121.4)
CHORUS4 = (121.4, 150.0)
KING = (150.0, 156.0)
FINAL = (156.0, 170.1)
OUTRO = (170.1, 188.8)
END = 193.4
BRIDGE = KING               # names the copied scripts import
PRE2 = PRE1
BREAK = (81.1, 83.2)
PARTS = [("intro", INTRO), ("verse1", VERSE1), ("chorus1", CHORUS1), ("verse2", VERSE2), ("chorus2", CHORUS2),
         ("pre1", PRE1), ("chorus3", CHORUS3), ("verse3", VERSE3), ("chorus4", CHORUS4), ("king", KING),
         ("final", FINAL), ("outro", OUTRO)]

ORANGE, PURPLE, TOXIC, MOONY, GHOST = (255, 106, 0), (138, 43, 226), (124, 255, 32), (240, 208, 64), (208, 232, 255)
BLOOD, VIOLET, TEAL = (208, 8, 24), (75, 0, 144), (32, 192, 160)
WHITE, SNOW, ICEC = (255, 255, 255), GHOST, (200, 230, 255)
# names the copied scripts expect, mapped onto the Halloween palette
SCARLET, AMBER, XGREEN, LIME = ORANGE, MOONY, TOXIC, TOXIC
NIGHT, ROYAL, WINTER, ICEP = VIOLET, PURPLE, PURPLE, MOONY
VIOL, SANTA, MAGEN = PURPLE, ORANGE, PURPLE
RED, GREEN, GOLD, BLUE, DEEP, ICE, PINK, LAV = ORANGE, TOXIC, MOONY, PURPLE, VIOLET, GHOST, PURPLE, PURPLE

from song_palette import load as _load_palette  # noqa: E402
PALETTE = _load_palette("F:/ShowFolderAI/Citizens-Of-Halloween-This-Is-Halloween.story.json")

# sprite letters; K / k = dark violet-grey (never black: unlit LED)
PAL = {"O": ORANGE, "o": (190, 64, 0), "P": PURPLE, "p": (60, 10, 100), "G": TOXIC, "g": (40, 130, 20),
       "Y": MOONY, "y": (200, 160, 30), "W": GHOST, "w": (150, 170, 210), "K": (84, 70, 110), "k": (50, 40, 70),
       "R": BLOOD, "r": (120, 0, 10), "T": (150, 90, 50), "t": (95, 55, 30), "M": (170, 170, 190),
       "C": (255, 240, 204), "S": (120, 200, 120), "B": (60, 90, 200), "N": (20, 20, 70)}
def art(s, name, scale=1, flip=False, recolor=None):
    """An ART sprite; recolor = {"R": "G", ...} swaps palette letters (same shape in another colour)."""
    rows = [r for r in ART[name].strip("\n").splitlines() if r.strip()]
    w, h = max(len(r) for r in rows), len(rows)
    rows = [r.ljust(w, ".") for r in rows]
    if flip:
        rows = [r[::-1] for r in rows]
    if recolor:
        rows = ["".join(recolor.get(ch, ch) for ch in r) for r in rows]
    tag = "".join(f"{k}{v}" for k, v in sorted((recolor or {}).items()))

    def draw(d, im):
        for y, row in enumerate(rows):
            for x, ch in enumerate(row):
                if ch in PAL:
                    d.rectangle([x * scale, y * scale, x * scale + scale - 1, y * scale + scale - 1],
                                fill=PAL[ch] + (255,))
    return s.drawn(f"hlw_{name}{scale}{'f' if flip else ''}{tag}", w * scale, h * scale, draw)


def art_big(s, name, f=1.5, fy=1.0, flip=False, recolor=None):
    """ART sprite drawn f times larger (fractional), fy times taller again (mega-tree pixels sit closer vertically)."""
    rows = [r for r in ART[name].strip(chr(10)).splitlines() if r.strip()]
    w, h = max(len(r) for r in rows), len(rows)
    rows = [r.ljust(w, ".") for r in rows]
    if flip:
        rows = [r[::-1] for r in rows]
    if recolor:
        rows = ["".join(recolor.get(ch, ch) for ch in r) for r in rows]
    g = f * fy
    W, H = round(w * f), round(h * g)

    def draw(d, im):
        for y, row in enumerate(rows):
            for x, ch in enumerate(row):
                if ch in PAL:
                    x0, y0 = round(x * f), round(y * g)
                    d.rectangle([x0, y0, max(x0, round((x + 1) * f) - 1), max(y0, round((y + 1) * g) - 1)],
                                fill=PAL[ch] + (255,))
    tag = "".join(f"{k}{v}" for k, v in sorted((recolor or {}).items()))
    return s.drawn(f"hlw_{name}x{round(f * 100)}t{round(fy * 100)}{'f' if flip else ''}{tag}", W, H, draw)


def fit(s, name, maxw, fmax=2.5, fy=1.0, flip=False, recolor=None):
    """The sprite as big as fits `maxw` LEDs wide (at most fmax times)."""
    rows = [r for r in ART[name].strip(chr(10)).splitlines() if r.strip()]
    w = max(len(r) for r in rows)
    return art_big(s, name, min(fmax, maxw / w), fy, flip, recolor)


def sky(s, key, top=(0, 0, 40), bot=(10, 20, 90), w=None, h=None):
    """A vertical gradient backdrop (default: the video's New York night)."""
    W, H = w or s.W, h or s.H

    def draw(d, im):
        for y in range(H):
            f = y / max(1, H - 1)
            d.line([(0, y), (W - 1, y)], fill=tuple(int(top[i] + (bot[i] - top[i]) * f) for i in range(3)) + (255,))
    return s.drawn(f"{key}{W}x{H}", W, H, draw)


def snowfield(s, key, rows=5, w=None):
    W = w or s.W

    def draw(d, im):
        import math
        for x in range(W):
            top = round(1 + math.sin(x / 4.0) * 1.0)
            d.line([(x, top), (x, rows - 1)], fill=SNOW + (255,))
            d.point((x, min(rows - 1, top + 2)), fill=(200, 215, 240, 255))
    return s.drawn(f"{key}{W}x{rows}", W, rows, draw)


def skyline(s, key, h=12, w=None, seed=3):
    """New York blocks with lit windows (the video's opening shot), dark navy with gold windows."""
    import random
    W = w or s.W
    rnd = random.Random(seed)

    def draw(d, im):
        x = 0
        while x < W:
            bw, bh = rnd.randint(4, 8), rnd.randint(h // 2, h)
            d.rectangle([x, h - bh, x + bw - 1, h - 1], fill=(20, 24, 70, 255))
            for yy in range(h - bh + 1, h - 1, 2):
                for xx in range(x + 1, x + bw - 1, 2):
                    if rnd.random() < 0.45:
                        d.point((xx, yy), fill=(255, 210, 120, 255))
            x += bw + rnd.randint(0, 1)
    return s.drawn(f"{key}{W}x{h}", W, h, draw)


def bulbs(s, key, w=None, colors=(SANTA, WINTER, ICEP, VIOL, MAGEN)):
    """A string of coloured bulbs on a sagging wire (the gingerbread stage's lights)."""
    import math
    W = w or s.W

    def draw(d, im):
        for x in range(W):
            y = round(1 + 2 * math.sin(math.pi * (x % 16) / 16))
            d.point((x, y), fill=(40, 70, 40, 255))
            if x % 4 == 2:
                d.rectangle([x, y + 1, x, y + 2], fill=colors[(x // 4) % len(colors)] + (255,))
    return s.drawn(f"{key}{W}", W, 5, draw)


def snowfall(s, a, b, n=10, z=40, every=0.7, color=SNOW):
    """Falling dots (here: drifting ash / leaves)."""
    W, H = s.W, s.H
    dot = s.drawn(f"hlw_dot{color[0]}", 1, 1, lambda d, im: d.point((0, 0), fill=color + (255,)))
    t, k = a, 0
    while t < b - 1.0:
        x = (k * 7 + 3) % max(1, W)
        dur = min(b - t, 2.5 + (k % 3) * 0.8)
        s.glide(dot, [(t, x, -1), (t + dur, x + (1 if k % 2 else -1), H + 1)], z=z)
        t += every / max(1, n / 10)
        k += 1


def tw(s, text, face, shade, font=6, scale=1):
    """Two-tone emphasis word (user 2026-12-08: '2 color text' on the lyrics to stress): BRIGHT shade."""
    return s.word(text, face, scale=scale, font=font, shade=shade)


def times(s, prefix, t0=0.0, t1=1e9):
    return [t for w, t, _ in s.cues.words if w.lower().strip(",.!?'\"()").startswith(prefix) and t0 <= t < t1]


def first(s, prefix, t0, t1, default):
    tt = times(s, prefix, t0, t1)
    return tt[0] if tt else default


def choruses(s):
    """Hook runs; 'this' of each title line -> santa, 'halloween' -> town, 'scream' -> thunder/strike."""
    c = s.cues
    out = []
    for a, z in SPANS:
        z = min(z, c.duration - 1.0)
        words = [t for _, t, _ in c.words if a <= t < z]
        town = times(s, "halloween", a, z)
        scream = times(s, "scream", a, z)
        santa = [x for x in times(s, "this", a - 0.3, z) if any(0 < h - x < 2.0 for h in town)]
        bars = c.bars_in(a, z) or [a]
        light = santa[0] if santa else (words[0] if words else c.beat_after(a + 0.2))
        onyx = town[0] if town else bars[min(2, len(bars) - 1)]
        opal1 = bars[len(bars) // 2]
        sky2 = town[-1] if town and town[-1] > opal1 + 0.5 else (
            words[-1] if words and words[-1] > opal1 + 1 else bars[-1])
        out.append(dict(a=a, z=z, words=words, text=town, merry=santa, lightning=light, onyx=onyx,
                        sky1=onyx + 1.0, opal1=opal1, sky2=sky2, opal2=min(sky2 + 1.2, z - 0.3),
                        sunshine=None, sleepless=None, rounds=santa, happy=santa, boys=town, snow=town,
                        diego=town, thunder=scream or town, strike=scream or town, low=town, drink=town,
                        frosty=santa, thump=scream or town, santa=santa, town=town, scream=scream,
                        kiss=light, stars=sky2, arms=None))
    return out


def lines(s):
    """Every title line: (a, b, t) from its 'this' to its 'halloween' (+1.2 s hold)."""
    out = []
    for t in times(s, "halloween"):
        ss = [x for x in times(s, "this") if t - 2.5 < x < t]
        if ss and (not out or ss[-1] - 0.1 > out[-1][1]):
            out.append((ss[-1] - 0.1, min(t + 1.2, s.cues.duration - 0.3), t))
    return out


def runs(s):
    return [(h["a"], h["z"]) for h in choruses(s)]


def verses(s):
    end = s.cues.duration - 0.2
    marks = [0.4] + [t for h in choruses(s) for t in (h["a"], h["z"])] + [end]
    return [(a, b) for a, b in zip(marks[::2], marks[1::2]) if b - a > 1.0]

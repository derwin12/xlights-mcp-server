"""Shared pixel art, colours and timing for the PAW Patrol Theme (Nick Jr. YouTube video, 2026-12-10; 46.9 s file,
the theme ends 35.6 s, then a 'watch more videos' end screen - the mp3 stops at 35.6 s).

Built for ShowFolderAI -> ShowFolderScott only (user: no QA / production copy). The video: Adventure Bay and the
Lookout, job badges lighting up on a screen, a pup sliding down the tower chute, the fire
truck, the pups' vehicles racing through town, a rescue on a cliff, the PAW Patrol logo with the team.
Colours: one per pup (Marshall red, Chase blue, Rubble yellow, Rocky green, Skye pink, Zuma orange), the Adventure
Bay sky and the Lookout's mint glass. Face: RescueKid (ghibli_face.py --look rescue, an original character) on 1L; Nellis Gnome sings (male lead).

`choruses(s)` returns the hook runs with the key names the copied generic prop scripts expect: 'santa' = each 'paw'
of a 'paw patrol', 'town' = its 'patrol', 'thunder' / 'strike' = 'double' / 'roll' / 'go'.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from paw_art import ART, PUP_BADGES, VEHICLES  # noqa: E402,F401

# song parts (phrases of fixed.json; sections.json gives the same parts to enhance_layout):
#   intro 0-1.1 / hook 1 1.1-5.3 / verse 5.3-9.8 (a problem in Adventure Bay) / the team 9.8-16.9 (Ryder, then the
#   six pups by name: marshall 13.68 rubble 14.25 chase 14.73 rocky 15.29 zuma 15.80 skye 16.29) /
#   hook 2 16.9-27.0 (on the way, trouble, the double) / peak 27.0-31.9 (big / small / roll) / last hook 31.9-35.6
SPANS: list[tuple[float, float]] = [(1.1, 5.3), (16.9, 27.0), (27.0, 31.9), (31.9, 35.6)]
DEFAULT_SPANS = SPANS

INTRO = (0.0, 1.1)
CHORUS1 = (1.1, 5.3)
VERSE1 = (5.3, 9.8)
VERSE2 = (9.8, 16.9)        # the team: Ryder + the roll call
ROLL = (13.6, 16.9)
CHORUS2 = (16.9, 22.9)
CHORUS3 = (22.9, 27.0)
PEAK = (27.0, 31.9)
FINAL = (31.9, 35.6)
END = 35.6
PRE1 = PEAK
OUTRO = FINAL
BRIDGE = PEAK
PARTS = [("intro", INTRO), ("chorus1", CHORUS1), ("verse1", VERSE1), ("verse2", VERSE2), ("chorus2", CHORUS2),
         ("chorus3", CHORUS3), ("peak", PEAK), ("final", FINAL)]
# the roll call: pup name -> (badge, colour letter)
PUPS = {"marshall": "badge_fire", "rubble": "badge_dig", "chase": "badge_police", "rocky": "badge_eco",
        "zuma": "badge_sea", "skye": "badge_air"}

RED, BLUE, YELLOW, GREEN = (236, 28, 60), (0, 60, 210), (255, 216, 0), (48, 198, 90)
PINK, ORANGE, SKY, PURPLE, MINT = (252, 108, 216), (240, 102, 60), (54, 168, 216), (168, 78, 216), (174, 222, 216)
WHITE, SNOW = (255, 255, 255), (220, 236, 255)
GOLD = YELLOW
SANTA, WINTER, ICEP, VIOL, MAGEN = RED, BLUE, YELLOW, GREEN, PINK
PUP_COLOURS = {"marshall": RED, "rubble": YELLOW, "chase": BLUE, "rocky": GREEN, "zuma": ORANGE, "skye": PINK}
# names the copied scripts expect
SCARLET, AMBER, XGREEN, LIME, TOXIC = RED, YELLOW, GREEN, GREEN, GREEN
ICE, ICEC, MOONY, GHOST = MINT, MINT, YELLOW, MINT

from song_palette import load as _load_palette  # noqa: E402
PALETTE = _load_palette("F:/ShowFolderAI/PAW Patrol-Theme Song.story.json")

# sprite letters (paw_art.py); K = dark slate, never black (unlit LED)
PAL = {"R": RED, "r": (130, 10, 30), "B": BLUE, "b": (0, 30, 120), "Y": YELLOW, "y": (200, 150, 0),
       "G": GREEN, "g": (20, 110, 50), "P": PINK, "p": (150, 50, 130), "O": ORANGE, "o": (160, 60, 30),
       "S": SKY, "s": (20, 90, 140), "W": WHITE, "w": (180, 190, 205), "M": MINT, "T": (180, 110, 55),
       "t": (110, 65, 30), "K": (70, 80, 110), "C": (255, 232, 190), "U": PURPLE, "F": (255, 170, 40)}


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
    return s.drawn(f"paw_{name}{scale}{'f' if flip else ''}{tag}", w * scale, h * scale, draw)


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
    return s.drawn(f"paw_{name}x{round(f * 100)}t{round(fy * 100)}{'f' if flip else ''}{tag}", W, H, draw)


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
    dot = s.drawn(f"paw_dot{color[0]}", 1, 1, lambda d, im: d.point((0, 0), fill=color + (255,)))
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
    """Hook runs; 'paw' of each 'paw patrol' -> santa, 'patrol' -> town, 'double' / 'roll' / 'go' -> thunder/strike."""
    c = s.cues
    out = []
    for a, z in SPANS:
        z = min(z, c.duration - 0.6)
        words = [t for _, t, _ in c.words if a <= t < z]
        town = times(s, "patrol", a, z)
        hit = times(s, "double", a, z) + times(s, "roll", a, z) + times(s, "go", a, z) + times(s, "trouble", a, z)
        hit = sorted(hit)
        santa = [x for x in times(s, "paw", a - 0.3, z) if any(0 < h - x < 1.2 for h in town)]
        bars = c.bars_in(a, z) or [a]
        light = santa[0] if santa else (words[0] if words else c.beat_after(a + 0.2))
        onyx = town[0] if town else bars[min(2, len(bars) - 1)]
        opal1 = bars[len(bars) // 2]
        sky2 = town[-1] if town and town[-1] > opal1 + 0.5 else (
            words[-1] if words and words[-1] > opal1 + 0.5 else bars[-1])
        out.append(dict(a=a, z=z, words=words, text=town, merry=santa, lightning=light, onyx=onyx,
                        sky1=onyx + 0.8, opal1=opal1, sky2=sky2, opal2=min(sky2 + 1.0, z - 0.3),
                        sunshine=None, sleepless=None, rounds=santa, happy=santa, boys=town, snow=town,
                        diego=town, thunder=hit or town, strike=hit or town, low=town, drink=town,
                        frosty=santa, thump=hit or town, santa=santa, town=town, scream=hit,
                        kiss=light, stars=sky2, arms=None))
    return out


def lines(s):
    """Every 'paw patrol': (a, b, t) from its 'paw' to its 'patrol' (+0.6 s hold)."""
    out = []
    for t in times(s, "patrol"):
        ss = [x for x in times(s, "paw") if t - 1.2 < x < t]
        if ss and (not out or ss[-1] - 0.05 > out[-1][1]):
            out.append((ss[-1] - 0.05, min(t + 0.6, s.cues.duration - 0.3), t))
    return out


def runs(s):
    return [(h["a"], h["z"]) for h in choruses(s)]


def verses(s):
    end = s.cues.duration - 0.2
    marks = [0.2] + [t for h in choruses(s) for t in (h["a"], h["z"])] + [end]
    return [(a, b) for a, b in zip(marks[::2], marks[1::2]) if b - a > 0.6]

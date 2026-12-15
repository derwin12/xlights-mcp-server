"""Shared parts, colours and drawn pixel art for Flo Rida 'My House' (YouTube uo35R9zQsAI, 196 s; music out ~190,
sequence trimmed to 190.5). Video on Matrix Garage Left; every other matrix carries its own story.

User 2026-12-15: "lots of scenes and images and emphasis the drops", "there are likely lots of swaying movements",
one male singer (drawn face FloHouse on 1L, Nellis Gnome) with a few background echoes ("Lyrics - Backing", Nelly).
A reference house show of the song used an electric cyan HUD look (an eye-scan ring, "WELCOME TO MY HOUSE"); the
music video: the eye-scan "access" screen, a gold throne, fire torches, champagne, silver balloons, confetti, a
keyhole door. Our look: electric blue / cyan HUD + throne gold, Christmas red / green in the hooks, all objects (no
dancers from the video; the party people are simple head-and-shoulders figures in Santa hats).

  intro  0-10.65     spoken intro over the riff ("champagne ... pop")
  v1     10.65-29.5  DROP 0 (the beat comes in)
  pre1   29.5-40.92
  ch1    40.92-63.8  DROP 1 - the title hook
  post1  63.8-71.8   'welcome to my house' chants
  brk1   71.8-76.66  stripped build, dead silence 75.0-75.9
  v2     76.66-90.22 DROP 2
  pre2   90.22-101.23
  ch2    101.23-125.1 DROP 3 at 102.19 (the bass returns after the first 'welcome')
  post2  125.1-132.9
  v3     132.9-152.35 the rap verse (sports words: home run / slam dunk / touchdown)
  brk2   152.35-163.47 breakdown: the hook sung over no bass - the BIG build
  ch3    163.47-176.25 DROP 4 - the biggest
  post3  176.25-186.6
  outro  186.6-190.5
Hook words (from the "Lyrics" track): 'welcome' / 'house' (title), 'champagne', 'pop', 'knock', 'door', 'cheers',
'loud', 'turn', 'control', 'blinds', 'celebrate', 'home' / 'slam' / 'touchdown', 'shot', 'relax'.
"""
import math
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

WHITE, GOLD, GOLD_D = (255, 255, 255), (255, 192, 32), (170, 110, 10)
CYAN, EBLUE, ICE = (0, 192, 255), (16, 96, 255), (160, 220, 255)
PURPLE, RED, GREEN = (130, 40, 220), (230, 20, 40), (20, 190, 60)
ORANGE, SILVER, NIGHT = (255, 100, 0), (190, 200, 215), (4, 6, 24)
SKIN, WOOD = (190, 130, 90), (150, 95, 50)
HUD_D = (0, 60, 110)                      # dim HUD lines (never black: black is unlit)

from song_palette import load as _load_palette  # noqa: E402
STORY = "F:/ShowFolderAI/Flo-Rida-My-House.story.json"
PALETTE = _load_palette(STORY)

PARTS = [("intro", (0.0, 10.65)), ("v1", (10.65, 29.5)), ("pre1", (29.5, 40.92)), ("ch1", (40.92, 63.8)),
         ("post1", (63.8, 71.8)), ("brk1", (71.8, 76.66)), ("v2", (76.66, 90.22)), ("pre2", (90.22, 101.23)),
         ("ch2", (101.23, 125.1)), ("post2", (125.1, 132.9)), ("v3", (132.9, 152.35)), ("brk2", (152.35, 163.47)),
         ("ch3", (163.47, 176.25)), ("post3", (176.25, 186.6)), ("outro", (186.6, 190.5))]
KIND = {"intro": "intro", "v1": "verse", "v2": "verse", "v3": "rap", "pre1": "pre", "pre2": "pre",
        "brk1": "build", "brk2": "build", "ch1": "chorus", "ch2": "chorus", "ch3": "chorus",
        "post1": "post", "post2": "post", "post3": "post", "outro": "outro"}
COLS = {"intro": (CYAN, GOLD), "v1": (EBLUE, GOLD), "pre1": (CYAN, ORANGE), "ch1": (RED, GOLD),
        "post1": (CYAN, WHITE), "brk1": (PURPLE, CYAN), "v2": (GOLD, EBLUE), "pre2": (ORANGE, CYAN),
        "ch2": (GREEN, GOLD), "post2": (RED, WHITE), "v3": (PURPLE, GOLD), "brk2": (EBLUE, ICE),
        "ch3": (RED, GREEN), "post3": (GOLD, CYAN), "outro": (GOLD, EBLUE)}
DROPS = [10.65, 40.92, 76.66, 102.19, 163.47]
BIG_DROPS = [40.92, 76.66, 102.19, 163.47]
BUILDS = [(29.5, 40.92), (71.8, 76.66), (90.22, 102.19), (152.35, 163.47)]   # what each drop answers
SILENCE = (75.0, 75.9)
SPANS = [(40.92, 71.8), (101.23, 132.9), (163.47, 186.6)]                   # the hook runs (--chorus)
MUSIC_END = 189.5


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
    """Downbeats from the drops (the Bars track runs 1-2 beats off the kicks): every 4th beat counted from the
    nearest drop before a (or the first drop)."""
    beats = s.cues.beats
    anchor = max([d for d in DROPS if d <= a + 0.05] or [DROPS[0]])
    i0 = min(range(len(beats)), key=lambda i: abs(beats[i] - anchor))
    return [t for i, t in enumerate(beats) if (i - i0) % 4 == 0 and a - 0.05 <= t < b]


def beats(s, a, b):
    return s.cues.beats_in(a, b)


def welcomes(s, a=0.0, b=1e9):
    return times(s, "welcome", a, b)


def mix(c0, c1, k):
    return tuple(round(x + (y - x) * k) for x, y in zip(c0, c1))


def dim(c, k):
    return tuple(round(x * k) for x in c)


# ---------------------------------------------------------------- drawn pictures (PIL, any size)

def _px(d, x, y, c):
    d.point((x, y), fill=tuple(c) + (255,))


def house(s, w, h, lit=1.0, door=0.0, lights=0, roof=WHITE, wall=(40, 50, 90), key="h"):
    """The house front: roof outline with a string of Christmas lights, lit windows (fraction `lit`, left to right),
    the front door opening by `door` (0..1, warm light behind it). lights = blink phase of the bulbs."""
    def draw(d, im):
        rw = h * 0.42                                           # roof height
        top = 0
        base = round(rw)
        d.rectangle([2, base, w - 3, h - 1], fill=wall + (255,))
        d.polygon([(0, base), (w / 2, top), (w - 1, base)], fill=(30, 36, 70, 255))
        d.line([(0, base), (w / 2, top), (w - 1, base)], fill=roof + (255,))
        bulbs = (RED, GREEN, GOLD, CYAN)
        n = max(4, w // 3)
        for i in range(n + 1):                                  # bulbs along both slopes
            k = i / n
            x = k * (w - 1)
            y = base - (1 - abs(2 * k - 1)) * (base - top)
            _px(d, round(x), round(y) + 1, bulbs[(i + lights) % 4])
        ww, wh = max(2, w // 9), max(2, h // 7)
        ys = [base + 2 + round((h - base) * 0.12)]
        xs = [round(w * f) for f in (0.12, 0.3, 0.62, 0.8)]
        for j, x in enumerate(xs):
            on = j < round(lit * len(xs))
            c = (255, 200, 90) if on else (20, 24, 50)
            for y in ys:
                d.rectangle([x, y, x + ww, y + wh], fill=c + (255,))
                if on:
                    d.line([(x + ww // 2, y), (x + ww // 2, y + wh)], fill=(200, 120, 40, 255))
        dw, dh = max(3, w // 8), max(4, round((h - base) * 0.55))
        dx, dy = round(w / 2 - dw / 2), h - dh
        d.rectangle([dx, dy, dx + dw, h - 1], fill=(255, 210, 120, 255))     # warm inside
        open_w = round(dw * (1 - door))
        if open_w > 0:
            d.rectangle([dx, dy, dx + open_w, h - 1], fill=(150, 20, 30, 255))   # red front door
            _px(d, dx + open_w - 1, dy + dh // 2, GOLD)
        d.ellipse([dx + dw // 2 - 1, dy - 3, dx + dw // 2 + 1, dy - 1], outline=GREEN + (255,))   # wreath
    return s.drawn(f"flo_{key}{w}x{h}_{round(lit * 4)}{round(door * 4)}{lights % 4}", w, h, draw)


def keyhole(s, w, h, glow=GOLD, inner=CYAN, key="kh"):
    """The video's keyhole door: a gold-rimmed keyhole with light pouring through."""
    def draw(d, im):
        r = w / 2 - 1
        cx = (w - 1) / 2
        d.ellipse([cx - r, 0, cx + r, 2 * r], fill=glow + (255,))
        d.polygon([(cx - r * 0.55, r), (cx + r * 0.55, r), (cx + r * 0.95, h - 1), (cx - r * 0.95, h - 1)],
                  fill=glow + (255,))
        ri = r - 2
        d.ellipse([cx - ri, 2, cx + ri, 2 + 2 * ri], fill=inner + (255,))
        d.polygon([(cx - ri * 0.45, r), (cx + ri * 0.45, r), (cx + ri * 0.8, h - 3), (cx - ri * 0.8, h - 3)],
                  fill=inner + (255,))
        d.line([(cx, 3), (cx, h - 4)], fill=(255, 255, 255, 255))
    return s.drawn(f"flo_{key}{w}x{h}{glow[0]}{inner[2]}", w, h, draw)


def eye_scan(s, dpx, phase, open_=1.0, col=CYAN, key="eye"):
    """HUD eye scanner: a segmented ring turning with `phase` (0..1), tick marks, an eye in the middle opening by
    `open_` with a cyan iris and a white catch light."""
    def draw(d, im):
        c = (dpx - 1) / 2
        r = c
        for k in range(24):                                     # ring segments, a gap that turns
            a0 = (k / 24 + phase) * 2 * math.pi
            if k % 6 == 5:
                continue
            for t in (0.0, 0.5):
                a = a0 + t * 2 * math.pi / 24
                _px(d, round(c + r * math.cos(a)), round(c + r * math.sin(a)), col)
        r2 = r * 0.72
        for k in range(8):                                      # inner ticks turning the other way
            a = (k / 8 - phase * 1.5) * 2 * math.pi
            _px(d, round(c + r2 * math.cos(a)), round(c + r2 * math.sin(a)), WHITE)
        ew, eh = r * 0.95, max(1, r * 0.5 * open_)
        if open_ > 0.05:
            d.ellipse([c - ew, c - eh, c + ew, c + eh], fill=(230, 240, 255, 255))
            ir = min(eh, r * 0.32)
            d.ellipse([c - ir, c - ir, c + ir, c + ir], fill=col + (255,))
            pr = max(0.6, ir * 0.45)
            d.ellipse([c - pr, c - pr, c + pr, c + pr], fill=(10, 20, 60, 255))
            _px(d, round(c - ir * 0.4), round(c - ir * 0.4), WHITE)
        else:
            d.line([(c - ew, c), (c + ew, c)], fill=(230, 240, 255, 255))
    return s.drawn(f"flo_{key}{dpx}_{round(phase * 48) % 48}_{round(open_ * 4)}{col[1]}", dpx, dpx, draw)


def bottle(s, w, h, cork=True, key="bt"):
    """A champagne bottle (green glass, gold foil, white label)."""
    def draw(d, im):
        cx = (w - 1) / 2
        neck = max(2, w // 3)
        nh = round(h * 0.38)
        d.rectangle([cx - neck / 2, 2, cx + neck / 2, nh], fill=(20, 120, 50, 255))
        d.rectangle([cx - neck / 2, 1, cx + neck / 2, round(h * 0.2)], fill=GOLD + (255,))
        d.polygon([(cx - neck / 2, nh), (cx + neck / 2, nh), (w - 1, nh + 3), (0, nh + 3)], fill=(20, 120, 50, 255))
        d.rectangle([0, nh + 3, w - 1, h - 1], fill=(20, 120, 50, 255))
        d.rectangle([0, round(h * 0.6), w - 1, round(h * 0.78)], fill=(240, 235, 220, 255))
        _px(d, round(cx), round(h * 0.69), GOLD)
        d.line([(1, nh + 4), (1, h - 3)], fill=(120, 220, 150, 255))
        if cork:
            d.rectangle([cx - neck / 2, 0, cx + neck / 2, 1], fill=(210, 170, 110, 255))
    return s.drawn(f"flo_{key}{w}x{h}{int(cork)}", w, h, draw)


def glass(s, w, h, fill=0.7, bubbles=0, key="gl"):
    """A champagne flute: clear outline, gold fizz up to `fill`, bubbles rising (phase)."""
    def draw(d, im):
        cx = (w - 1) / 2
        bowl = round(h * 0.62)
        d.polygon([(0, 0), (w - 1, 0), (cx + 1, bowl), (cx - 1, bowl)], outline=SILVER + (255,))
        top = round(bowl * (1 - fill))
        for y in range(max(1, top), bowl):
            k = y / bowl
            half = (w - 1) / 2 * (1 - k)
            d.line([(cx - half + 1, y), (cx + half - 1, y)], fill=GOLD + (255,))
        for i in range(2):
            y = (bubbles * 3 + i * bowl // 2) % max(1, bowl - top) + top
            _px(d, round(cx + (i * 2 - 1)), round(y), WHITE)
        d.line([(cx, bowl), (cx, h - 2)], fill=SILVER + (255,))
        d.line([(cx - w / 3, h - 1), (cx + w / 3, h - 1)], fill=SILVER + (255,))
    return s.drawn(f"flo_{key}{w}x{h}_{round(fill * 8)}_{bubbles % 8}", w, h, draw)


def spray(s, w, h, phase, key="sp"):
    """Champagne spray fountain (gold and white drops) shooting UP out of the bottle neck at the bottom centre and
    fanning out as it rises (user: the first version was upside down - wide at the bottom); phase moves the drops
    up and out, the top ones curling over."""
    def draw(d, im):
        rnd = random.Random(7)
        cx = (w - 1) / 2
        for i in range(w * h // 5):
            v = (rnd.random() + phase * 0.12) % 1.0                 # 0 = at the neck, 1 = the top of the spray
            side = rnd.uniform(-1, 1)
            x = cx + side * (w / 2 - 0.5) * v ** 0.8                # narrow at the neck, wide at the top
            y = (h - 1) * (1 - v) + (h * 0.25) * max(0.0, v - 0.75) * abs(side) * 4   # the outer top drops curl over
            if 0 <= y <= h - 1:
                _px(d, round(x), round(y), (GOLD, WHITE, (255, 230, 150))[i % 3])
    return s.drawn(f"flo_{key}{w}x{h}_{round(phase * 100)}", w, h, draw)


def crown(s, w, h=None, key="cr"):
    h = h or max(4, round(w * 0.6))

    def draw(d, im):
        pts = [(0, h - 1), (0, 1), (w * 0.25, h * 0.55), (w / 2 - 0.5, 0), (w * 0.75 - 1, h * 0.55), (w - 1, 1),
               (w - 1, h - 1)]
        d.polygon(pts, fill=GOLD + (255,))
        d.line([(0, h - 1), (w - 1, h - 1)], fill=GOLD_D + (255,))
        _px(d, round(w / 2 - 0.5), round(h * 0.65), RED)
        if w >= 9:
            _px(d, round(w * 0.2), round(h * 0.75), CYAN)
            _px(d, round(w * 0.8) - 1, round(h * 0.75), GREEN)
        for x in (0, round(w / 2 - 0.5), w - 1):
            _px(d, x, 0, WHITE)
    return s.drawn(f"flo_{key}{w}x{h}", w, h, draw)


def throne(s, w, h, key="th"):
    """The gold tufted throne from the video, white cushion."""
    def draw(d, im):
        d.rounded_rectangle([1, 0, w - 2, round(h * 0.7)], radius=max(1, w // 4), fill=GOLD + (255,))
        d.rounded_rectangle([3, 2, w - 4, round(h * 0.62)], radius=max(1, w // 5), fill=(200, 140, 30, 255))
        for y in range(4, round(h * 0.6), 3):                   # tufting
            for x in range(4 + (y // 3) % 2, w - 4, 3):
                _px(d, x, y, GOLD_D)
        d.rectangle([0, round(h * 0.55), w - 1, round(h * 0.72)], fill=GOLD + (255,))     # arms
        d.rectangle([2, round(h * 0.62), w - 3, round(h * 0.78)], fill=(245, 245, 240, 255))   # cushion
        for x in (2, w - 3):
            d.line([(x, round(h * 0.78)), (x, h - 1)], fill=GOLD + (255,))
    return s.drawn(f"flo_{key}{w}x{h}", w, h, draw)


def speaker(s, w, h, pump=0.0, ring=CYAN, key="spk"):
    """A speaker cabinet: two cones, the woofer pushing out by `pump` (0..1), a light ring round it."""
    def draw(d, im):
        d.rectangle([0, 0, w - 1, h - 1], fill=(36, 36, 48, 255), outline=(90, 90, 110, 255))
        cx = (w - 1) / 2
        rt = max(1, w * 0.16)
        d.ellipse([cx - rt, h * 0.2 - rt, cx + rt, h * 0.2 + rt], fill=(140, 140, 160, 255))
        rw = w * 0.36 * (1 + 0.12 * pump)
        cy = h * 0.64
        d.ellipse([cx - rw - 1, cy - rw - 1, cx + rw + 1, cy + rw + 1], outline=ring + (255,))
        d.ellipse([cx - rw, cy - rw, cx + rw, cy + rw], fill=(70, 70, 90, 255))
        rc = max(1, rw * 0.35)
        d.ellipse([cx - rc, cy - rc, cx + rc, cy + rc], fill=(170, 170, 190, 255) if pump < 0.5 else WHITE + (255,))
    return s.drawn(f"flo_{key}{w}x{h}_{round(pump * 4)}{ring[0]}", w, h, draw)


def balloon(s, w, col=SILVER, key="bl"):
    h = round(w * 1.25) + 3

    def draw(d, im):
        bh = round(w * 1.2)
        d.ellipse([0, 0, w - 1, bh - 1], fill=col + (255,))
        _px(d, max(1, w // 4), max(1, bh // 4), WHITE)
        _px(d, w // 2, bh, col)
        for y in range(bh + 1, h):
            _px(d, w // 2 + (1 if y % 3 == 0 else 0), y, (200, 200, 200))
    return s.drawn(f"flo_{key}{w}{col[0]}{col[1]}{col[2]}", w, h, draw)


def ball(s, dpx, kind, rot=0.0, key="ball"):
    """Sports balls for the rap verse: 'basket' (orange, seams), 'base' (white, red stitches), 'foot' (brown oval)."""
    def draw(d, im):
        c = (dpx - 1) / 2
        if kind == "foot":
            d.ellipse([0, dpx * 0.2, dpx - 1, dpx * 0.8], fill=(140, 70, 30, 255))
            d.line([(c - dpx * 0.2, c), (c + dpx * 0.2, c)], fill=WHITE + (255,))
            for k in (-1, 0, 1):
                _px(d, round(c + k * dpx * 0.12), round(c) - 1, WHITE)
                _px(d, round(c + k * dpx * 0.12), round(c) + 1, WHITE)
            return
        body = {"basket": ORANGE, "base": (245, 245, 240)}[kind]
        line = {"basket": (60, 20, 0), "base": RED}[kind]
        d.ellipse([0, 0, dpx - 1, dpx - 1], fill=body + (255,))
        a = rot * 2 * math.pi
        if kind == "basket":
            d.line([(c + c * math.cos(a), c + c * math.sin(a)), (c - c * math.cos(a), c - c * math.sin(a))],
                   fill=line + (255,))
            d.line([(c - c * math.sin(a), c + c * math.cos(a)), (c + c * math.sin(a), c - c * math.cos(a))],
                   fill=line + (255,))
        else:
            for sgn in (-1, 1):
                for k in range(-2, 3):
                    _px(d, round(c + sgn * c * 0.55 + k * 0.2 * math.cos(a)), round(c + k * c * 0.3), line)
    return s.drawn(f"flo_{key}{kind}{dpx}_{round(rot * 8) % 8}", dpx, dpx, draw)


def hoop(s, w, h, key="hp"):
    def draw(d, im):
        d.rectangle([0, 0, w - 1, round(h * 0.55)], outline=WHITE + (255,))
        d.rectangle([round(w * 0.3), round(h * 0.2), round(w * 0.7), round(h * 0.45)], outline=RED + (255,))
        d.line([(round(w * 0.2), round(h * 0.55)), (round(w * 0.8), round(h * 0.55))], fill=ORANGE + (255,))
        for x in range(round(w * 0.22), round(w * 0.8), 2):
            d.line([(x, round(h * 0.55) + 1), (w / 2 + (x - w / 2) * 0.6, h - 1)], fill=(210, 210, 220, 255))
    return s.drawn(f"flo_{key}{w}x{h}", w, h, draw)


def goalpost(s, w, h, key="gp"):
    def draw(d, im):
        y = round(h * 0.55)
        d.line([(w / 2, y), (w / 2, h - 1)], fill=GOLD + (255,))
        d.line([(0, y), (w - 1, y)], fill=GOLD + (255,))
        d.line([(0, 0), (0, y)], fill=GOLD + (255,))
        d.line([(w - 1, 0), (w - 1, y)], fill=GOLD + (255,))
    return s.drawn(f"flo_{key}{w}x{h}", w, h, draw)


def bat(s, w, key="bat"):
    h = max(3, w // 4)

    def draw(d, im):
        d.polygon([(0, h / 2 - 0.5), (w * 0.35, h / 2 - 0.5), (w - 1, 0), (w - 1, h - 1), (w * 0.35, h / 2 + 0.5),
                   (0, h / 2 + 0.5)], fill=WOOD + (255,))
        _px(d, 0, round(h / 2), (90, 50, 20))
    return s.drawn(f"flo_{key}{w}", w, h, draw)


def sun(s, dpx, rays=0, key="sun"):
    def draw(d, im):
        c = (dpx - 1) / 2
        r = dpx * 0.3
        d.ellipse([c - r, c - r, c + r, c + r], fill=(255, 210, 60, 255))
        for k in range(8):
            a = (k / 8 + rays / 16) * 2 * math.pi
            for f in (0.42, 0.5):
                _px(d, round(c + dpx * f * math.cos(a)), round(c + dpx * f * math.sin(a)), ORANGE)
    return s.drawn(f"flo_{key}{dpx}_{rays % 2}", dpx, dpx, draw)


def blinds(s, w, h, k, key="bd"):
    """Window blinds coming down by k (0 open .. 1 closed) over a window frame."""
    def draw(d, im):
        d.rectangle([0, 0, w - 1, h - 1], outline=WHITE + (255,))
        n = round((h - 2) * k)
        for y in range(1, 1 + n):
            d.line([(1, y), (w - 2, y)], fill=((230, 230, 235) if y % 2 else (160, 160, 175)) + (255,))
    return s.drawn(f"flo_{key}{w}x{h}_{round(k * 10)}", w, h, draw)


def clock(s, dpx, minute, key="ck"):
    def draw(d, im):
        c = (dpx - 1) / 2
        d.ellipse([0, 0, dpx - 1, dpx - 1], fill=(245, 245, 240, 255), outline=GOLD + (255,))
        a = minute * 2 * math.pi - math.pi / 2
        d.line([(c, c), (c + c * 0.85 * math.cos(a), c + c * 0.85 * math.sin(a))], fill=(20, 20, 60, 255))
        a2 = minute / 12 * 2 * math.pi - math.pi / 2 + 2
        d.line([(c, c), (c + c * 0.5 * math.cos(a2), c + c * 0.5 * math.sin(a2))], fill=RED + (255,))
    return s.drawn(f"flo_{key}{dpx}_{round(minute * 12) % 12}", dpx, dpx, draw)


def chevrons(s, w, h, n, col=CYAN, point="right", key="cv"):
    """HUD build arrows: n chevrons lit (of 4), pointing to `point` (right/left/up)."""
    def draw(d, im):
        for i in range(4):
            c = col if i < n else HUD_D
            if point in ("right", "left"):
                x0 = i * w / 4
                xa, xb = (x0, x0 + w / 4 - 2) if point == "right" else (w - 1 - x0, w - 1 - x0 - w / 4 + 2)
                d.line([(xa, 0), (xb, h / 2 - 0.5), (xa, h - 1)], fill=c + (255,), width=2)
            else:
                y0 = h - 1 - i * h / 4
                d.line([(0, y0), (w / 2 - 0.5, y0 - h / 4 + 2), (w - 1, y0)], fill=c + (255,), width=2)
    return s.drawn(f"flo_{key}{w}x{h}_{n}{point[0]}{col[0]}", w, h, draw)


def up_arrows(s, w, n, col=CYAN, key="ua"):
    """Steep up-chevrons for the mega trees (user: the flat HUD chevrons read as "a grid going up the tree"): n (1-3)
    stacked ^ arms at 45 degrees, 2 px thick, a gap between, no dark placeholders."""
    rise = w // 2
    step = rise + 3
    h = rise + 2 + 2 * step

    def draw(d, im):
        for i in range(n):
            y = h - 2 - i * step                                # the arms' outer ends
            for t in range(2):
                d.line([(0, y - t), ((w - 1) / 2, y - rise - t), (w - 1, y - t)], fill=col + (255,))
    return s.drawn(f"flo_{key}{w}_{n}{col[0]}{col[2]}", w, h, draw)


def hud_ring(s, dpx, phase, col=CYAN, key="hr"):
    """A thin HUD ring with 3 turning arcs (for the WELCOME readout)."""
    def draw(d, im):
        c = (dpx - 1) / 2
        n = max(24, dpx * 3)
        for k in range(n):
            a = k / n
            arc = ((a + phase) % 1) * 3 % 1 < 0.7
            col_k = col if arc else HUD_D
            ang = a * 2 * math.pi
            _px(d, round(c + c * math.cos(ang)), round(c + c * math.sin(ang)), col_k)
    return s.drawn(f"flo_{key}{dpx}_{round(phase * 36) % 36}{col[0]}", dpx, dpx, draw)


CROWD_SHIRTS = ((40, 90, 200), (200, 40, 60), (30, 150, 80), (150, 60, 200), (220, 150, 20))
CROWD_SKIN = ((120, 80, 55), (200, 150, 110), (160, 105, 70), (230, 180, 140))


def person(s, k, pose, hat=True, key="pp"):
    """A party guest, head and shoulders, 9x13: pose 'down' / 'up' (both hands up) / 'left' / 'right' (one hand up,
    leaning) / 'cheers' (a glass up). Santa hat on top."""
    W, H = 9, 13

    def draw(d, im):
        shirt, skin = CROWD_SHIRTS[k % 5], CROWD_SKIN[k % 4]
        lean = {"left": -1, "right": 1}.get(pose, 0)
        hx = 3 + lean
        if hat:
            d.rectangle([hx, 1, hx + 2, 2], fill=RED + (255,))
            _px(d, hx + 3, 0, WHITE)
            _px(d, hx + 2, 0, RED)
            d.line([(hx - 1, 3), (hx + 3, 3)], fill=WHITE + (255,))
        d.rectangle([hx, 4, hx + 2, 6], fill=skin + (255,))
        d.rectangle([1, 8, 7, 12], fill=shirt + (255,))
        d.line([(2, 7), (6, 7)], fill=shirt + (255,))
        if pose in ("up", "left"):
            d.line([(1, 7), (0, 3)], fill=skin + (255,))
        if pose in ("up", "right", "cheers"):
            d.line([(7, 7), (8, 3)], fill=skin + (255,))
        if pose == "cheers":
            _px(d, 8, 2, GOLD)
            _px(d, 8, 1, WHITE)
    return s.drawn(f"flo_{key}{k % 5}{pose}{int(hat)}", W, H, draw)


def crowd(s, a, b, n, y, x0=0.0, x1=None, raise_at=(), hold=0.8, cheers=(), z=8, every=1):
    """Party guests along y swaying side to side on the beats (neighbours out of step: left / right lean), hands up
    at the drops / raise_at, glasses up on `cheers`. every=2 sways on every other beat."""
    x1 = s.W if x1 is None else x1
    bts = s.cues.beats_in(a, b)[::every]
    marks = sorted(set([a, b] + bts + [t for r in raise_at for t in (r, r + hold)] +
                       [t for r in cheers for t in (r, r + hold)]))
    marks = [t for t in marks if a <= t <= b]
    gap = (x1 - x0) / n
    for t0, t1 in zip(marks, marks[1:]):
        if t1 - t0 < 0.02:
            continue
        up = any(r <= t0 < r + hold for r in raise_at)
        ch = any(r <= t0 < r + hold for r in cheers)
        nb = sum(1 for bt in bts if bt <= t0 + 0.01)
        for k in range(n):
            side = (nb + k) % 2
            pose = "up" if up else "cheers" if ch else ("left", "right")[side]
            x = x0 + gap * (k + 0.5) + (-1 if side == 0 else 1) * 0.5
            s.pic(person(s, k, pose), t0, t1, x, y, z=z + (k % 2))


def sway(s, key, a, b, x, y, amp=2, every=1, z=20, dy=0, fade_in=0.0, fade_out=0.0, hits=None):
    """A picture swaying side to side: slides amp px left / right between beats (every n-th beat), a pixel lower at
    the ends of the swing (dy) - a pendulum."""
    bts = hits if hits is not None else s.cues.beats_in(a, b)[::every]
    pts = [a] + [t for t in bts if a + 0.05 < t < b - 0.05] + [b]
    for i, (p, q) in enumerate(zip(pts, pts[1:])):
        xa = x + (amp if i % 2 else -amp)
        xb = x + (-amp if i % 2 else amp)
        if i == 0:
            xa = x
        s.pic(key, p, q, xa, y + dy, to=(xb, y + dy), z=z,
              fade_in=fade_in if i == 0 else 0, fade_out=fade_out if q == b else 0)


def drop_burst(s, t, x, y, cols=(WHITE, GOLD), r=None, z=40):
    """On a drop: a white flash wash and two rings out from (x, y)."""
    r = r or max(s.W, s.H)
    s.wash(t - 0.025, t + 0.15, WHITE, z=z, fade_out=0.1)
    s.ring(t, x, y, cols[0], r=r, width=3, dur=0.6, z=z - 1)
    s.ring(t + 0.15, x, y, cols[1], r=r, width=2, dur=0.7, z=z - 2)


def countdown(s, a, b, x, y, cols=(CYAN, WHITE), font=6, z=30):
    """3-2-1 on the last three beats before b (a build into a drop)."""
    bts = [t for t in s.cues.beats if a <= t < b - 0.1][-3:]
    for n, (t0, t1) in zip((3, 2, 1), zip(bts, bts[1:] + [b])):
        s.show(s.word(str(n), cols[1], font=font, shade=cols[0], scale=2 if s.H >= 30 else 1), t0, t1, x, y,
               enter="pop", z=z)


def swing_line(s, a, b, cols, every=1, head=2, duration=92, z=10, hits=None, box=None):
    """The sway (user 2026-12-15: "a vertical line that moves across the prop"): a vertical line swings left -> right
    on one beat and right -> left on the next, a short fading tail behind it (Morph, duration % = head / tail)."""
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


def choruses(s):
    """The hook runs for the generic prop scripts (minitrees_generic): a, z, the first 'welcome' and every one."""
    out = []
    for a, z in SPANS:
        z = min(z, s.cues.duration - 1.0)
        hook = welcomes(s, a - 1.2, z)
        out.append(dict(a=a, z=z, first=hook[0] if hook else a, hook=hook))
    return out


NEON, NEON_D = (40, 255, 230), (0, 90, 90)


def neon_sign(s, w, h, on=1.0, key="neon"):
    """Our own neon 'MY HOUSE' sign (user 2026-12-15: "incorporate the logo" - the EP cover is a cyan neon house
    outline over the title; we draw our own in that spirit, no cover art and no artist wordmark, since the
    sequence is shared): a neon house outline with a chimney, MY inside it, HOUSE below. on < 1 = a flicker frame
    (dim tubes)."""
    col = NEON if on >= 1 else mix(NEON_D, NEON, on)
    my = s.word("MY", col, font=6)
    hs = s.word("HOUSE", col, font=6)
    mw, mh = s.size(my)
    hw, hh = s.size(hs)

    def draw(d, im):
        roof_y, base = 0, h - hh - 2
        eave = round(h * 0.28)
        x0, x1 = 1, w - 2
        cx = w / 2
        d.line([(x0, eave), (cx, roof_y), (x1, eave)], fill=col + (255,))
        d.line([(x0 + 2, eave), (x0 + 2, base)], fill=col + (255,))
        d.line([(x1 - 2, eave), (x1 - 2, base)], fill=col + (255,))
        chx = round(x1 - w * 0.22)
        d.line([(chx, roof_y + eave * 0.45), (chx, roof_y + 1), (chx + 3, roof_y + 1),
                (chx + 3, roof_y + eave * 0.75)], fill=col + (255,))
        im.alpha_composite(s.images[my], (round(cx - mw / 2), max(0, base - mh - 1)))
        im.alpha_composite(s.images[hs], (round(cx - hw / 2), h - hh))
    return s.drawn(f"flo_{key}{w}x{h}_{round(on * 4)}", w, h, draw)


def neon_on(s, a, b, x, y, w, h, z=25, fade_out=0.0):
    """The neon sign flickering on (dim / on / dim / on), then lit to b."""
    seq = [(0.0, 0.25), (0.12, 1.0), (0.2, 0.25), (0.3, 1.0), (0.36, 0.5)]
    t = a
    for i, (dt, lv) in enumerate(seq):
        q = a + (seq[i + 1][0] if i + 1 < len(seq) else 0.45)
        s.pic(neon_sign(s, w, h, lv), a + dt, q, x, y, z=z)
        t = q
    s.pic(neon_sign(s, w, h, 1.0), t, b, x, y, z=z, fade_out=fade_out)


def front_door(s, w, h, k_open=0.0, guests=0, key="fd"):
    """The front door of the house (verse 1 on the mega trees): a gold frame, a red door with a wreath and a gold
    keyhole, swinging open by k_open (0..1) on its left hinge to show the warm party inside - a little lit tree and
    `guests` (0-2) heads in Santa hats."""
    def draw(d, im):
        d.rectangle([0, 0, w - 1, h - 1], fill=GOLD + (255,))                 # door frame
        x0, y0, x1, y1 = 1, 1, w - 2, h - 1
        for y in range(y0, y1):                                               # warm light inside
            k = (y - y0) / max(1, y1 - y0)
            d.line([(x0, y), (x1, y)], fill=mix((255, 215, 120), (200, 90, 20), k) + (255,))
        tx = x1 - 3                                                            # a little Christmas tree inside
        d.polygon([(tx, y1 - 9), (tx - 2, y1 - 2), (tx + 2, y1 - 2)], fill=(20, 130, 40, 255))
        _px(d, tx, y1 - 10, WHITE)
        for gx, k in ((x0 + 2, 0), (x0 + 5, 1))[:guests]:
            sk = CROWD_SKIN[(k + 1) % 4]
            d.rectangle([gx, y1 - 6, gx + 1, y1 - 5], fill=sk + (255,))
            d.rectangle([gx, y1 - 8, gx + 1, y1 - 7], fill=RED + (255,))
            _px(d, gx + 2, y1 - 8, WHITE)
            d.rectangle([gx - 1, y1 - 4, gx + 2, y1 - 1], fill=CROWD_SHIRTS[k + 1] + (255,))
        dw = round((x1 - x0 + 1) * (1 - k_open))                              # the door, foreshortened
        if dw > 0:
            red = (160, 18, 30) if k_open < 0.05 else (110, 12, 22)
            d.rectangle([x0, y0, x0 + dw - 1, y1 - 1], fill=red + (255,))
            if dw >= 4:
                cx, cy = x0 + dw / 2 - 0.5, y0 + (y1 - y0) * 0.3
                d.ellipse([cx - 2, cy - 2, cx + 2, cy + 2], outline=(20, 160, 50, 255))   # wreath
                _px(d, round(cx), round(cy - 2), RED)
                kx, ky = x0 + dw - 2, y0 + (y1 - y0) * 0.58                   # keyhole by the handle
                _px(d, kx, round(ky), GOLD)
                _px(d, kx, round(ky) + 1, GOLD_D)
    return s.drawn(f"flo_{key}{w}x{h}_{round(k_open * 8)}{guests}", w, h, draw)


def door_key(s, w=7, turned=False, key="dk"):
    """A gold key: ring bow on the left, blade to the right (turned = seen end-on, a short upright)."""
    if turned:
        return s.drawn(f"flo_{key}t", 3, 5, lambda d, im: (d.ellipse([0, 0, 2, 2], outline=GOLD + (255,)),
                                                        d.line([(1, 3), (1, 4)], fill=GOLD + (255,))))
    return s.drawn(f"flo_{key}{w}", w, 3, lambda d, im: (d.ellipse([0, 0, 2, 2], outline=GOLD + (255,)),
                                                      d.line([(3, 1), (w - 1, 1)], fill=GOLD + (255,)),
                                                      _px(d, w - 2, 2, GOLD), _px(d, w - 4, 2, GOLD)))


HAIR = [(40, 24, 16), (20, 16, 12), (120, 70, 30), (60, 40, 30), (200, 160, 80)]


def guest_big(s, k, pose, key="gb"):
    """A full-size party guest for the 25x24 minis (user 2026-12-15: redraw the 2x-blown-up crowd guest): 20x23,
    Santa hat flopping with the sway, hair, party shades + smile (no eye sprites), Christmas sweater with a zigzag
    band, arms with hands. pose 'left' / 'right' (sway + wave), 'up' (both hands up), 'cheers' (a flute up)."""
    W, H = 20, 23

    def draw(d, im):
        shirt, skin = CROWD_SHIRTS[k % 5], CROWD_SKIN[k % 4]
        hair = HAIR[k % 5]
        skin_d = dim(skin, 0.75)
        lean = {"left": -1, "right": 1}.get(pose, 0)
        hx = 6 + lean                                            # head x0 (8 wide)

        def P(x, y, c):
            if 0 <= x < W and 0 <= y < H:
                _px(d, x, y, c)
        # Santa hat: a cone flopping to the lean side, white band, pom-pom
        tip = hx + (8 if lean >= 0 else -1)
        d.polygon([(hx, 5), (hx + 7, 5), (tip, 1)], fill=RED + (255,))
        d.rectangle([hx - 1, 5, hx + 8, 6], fill=WHITE + (255,))
        d.rectangle([tip - 1, 0, tip, 1], fill=WHITE + (255,))
        # head: hair at the sides, face, ears, shades, smile
        d.rectangle([hx, 7, hx + 7, 13], fill=skin + (255,))
        d.rectangle([hx, 7, hx + 7, 7], fill=hair + (255,))
        P(hx, 8, hair); P(hx + 7, 8, hair)
        P(hx - 1, 9, skin_d); P(hx - 1, 10, skin_d); P(hx + 8, 9, skin_d); P(hx + 8, 10, skin_d)
        d.rectangle([hx + 1, 9, hx + 3, 10], fill=(10, 10, 14, 255))       # shades
        d.rectangle([hx + 4, 9, hx + 6, 10], fill=(10, 10, 14, 255))
        P(hx + 1, 9, (120, 200, 255)); P(hx + 4, 9, (120, 200, 255))      # glints
        P(hx + 2, 12, (150, 40, 40)); P(hx + 5, 12, (150, 40, 40))         # smile
        d.line([(hx + 3, 13), (hx + 4, 13)], fill=(150, 40, 40, 255))
        # neck + sweater
        d.rectangle([8, 14, 11, 14], fill=skin_d + (255,))
        d.rectangle([5, 15, 14, 22], fill=shirt + (255,))
        d.rectangle([4, 16, 15, 22], fill=shirt + (255,))
        P(9, 15, skin_d); P(10, 15, skin_d); P(9, 16, skin_d)             # collar
        for x in range(4, 16):                                             # zigzag band
            P(x, 19 if x % 2 else 18, WHITE)
        P(7, 21, GOLD); P(12, 21, GOLD)

        def arm(side, up):
            sx = 3 if side < 0 else 16                            # shoulder column
            if up:
                hxs = 1 if side < 0 else 18
                d.line([(sx, 17), (hxs, 7)], fill=shirt + (255,), width=2)
                d.rectangle([hxs - 1 if side < 0 else hxs - 1, 5, hxs if side < 0 else hxs, 6], fill=skin + (255,))
            else:
                d.rectangle([sx - (1 if side < 0 else 0), 17, sx + (0 if side < 0 else 1), 21], fill=shirt + (255,))
                d.rectangle([sx - (1 if side < 0 else 0), 22, sx + (0 if side < 0 else 1), 22], fill=skin + (255,))
        if pose == "up":
            arm(-1, True); arm(1, True)
        elif pose == "left":
            arm(-1, True); arm(1, False)
        elif pose == "right":
            arm(-1, False); arm(1, True)
        else:                                                    # cheers: a flute up in the right hand
            arm(-1, False); arm(1, True)
            d.rectangle([18, 1, 19, 3], fill=GOLD + (255,))
            P(18, 0, WHITE); P(19, 0, WHITE); P(18, 4, WHITE)
    return s.drawn(f"flo_{key}{k}{pose}", W, H, draw)

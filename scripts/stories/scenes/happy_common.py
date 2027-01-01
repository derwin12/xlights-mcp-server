"""Shared pixel art and timing for The Beat Farmers 'Happy Boy' (1985 cowpunk, 79 s of song in a 107 s video).

The video: the band in cowboy hats on the railroad tracks under a bridge, a Southern Pacific freight train, the singer
swigging from a bottle; a memorial card for Country Dick Montana at the end (the music stops at ~79 s).
The song (never quote it): a carefree stroll on a sunny day, call-and-response 'hubba' fills, the happy boy hook with
a backing echo; verse 2 is a dark joke about his little dog Spot, a car and a box in a drawer; verse 3 he finds the
drawer a month and a half later and laughs; a 'ra pa pa' outro (Whisper hears it as 'bum').
Stories keep it cartoon-gentle: Spot gets angel wings and a halo and floats up, the box is a wrapped present, the
calendar flips, and Christmas arrives at the end (Santa hat on the cowboy, a star, red / green / gold).

Hook runs (SPANS) = the three 'happy boy' choruses. `choruses(s)` returns Opalite's key names for the copied generic
prop scripts: lightning = first 'happy', onyx = second 'happy', sky1 = +1 s, opal1 = middle bar, sky2 = 'good' (or the
last word), opal2 = +1.2 s, sunshine = first 'hey' (or None). HUBBA = the 'hubba' fills (verses).
"""

SPANS = [(20.6, 28.4), (35.9, 43.0), (66.7, 74.5)]
BREAK = (43.0, 59.2)          # the instrumental (the train)
OUTRO = (74.5, 80.0)          # 'ra pa pa'

PAL = {"R": (230, 20, 20), "r": (130, 0, 10), "P": (255, 120, 190), "G": (20, 190, 50),
       "g": (0, 110, 30), "Y": (255, 220, 40), "y": (200, 130, 0), "W": (255, 255, 255), "w": (190, 190, 205),
       "B": (120, 75, 35), "b": (70, 40, 20), "O": (255, 110, 10), "o": (170, 60, 10), "K": (20, 18, 24),
       "k": (70, 68, 78), "S": (165, 165, 178), "s": (95, 95, 108), "C": (120, 210, 255), "T": (230, 180, 90),
       "t": (180, 120, 50), "M": (140, 85, 40), "m": (95, 55, 25), "E": (250, 200, 160), "D": (40, 80, 180),
       "d": (25, 45, 120), "V": (200, 60, 255), "N": (30, 30, 40)}

SUN, SKY, DENIM, SP_ORANGE = (255, 210, 30), (90, 180, 255), (40, 80, 180), (255, 110, 10)
RED, GREEN, WHITE, GOLD = (255, 16, 16), (20, 210, 60), (255, 255, 255), (255, 192, 32)
DEEP, CREAM, BROWN = (150, 0, 16), (255, 230, 180), (140, 85, 40)
NIGHT = (6, 4, 12)
DAY_TOP, DAY_BOT = (30, 110, 230), (150, 215, 255)
# names the copied Opalite / Spin Me Round prop scripts expect
TEAL, LAV, AQUA, PINK, CYAN, PURPLE, ORANGE = SKY, (180, 140, 255), (120, 230, 255), (255, 120, 190), \
    (120, 210, 255), (170, 90, 255), SP_ORANGE
OPAL = (SUN, SKY, SP_ORANGE, GREEN, WHITE)

ART = {
    # the happy boy: cowboy hat, beard, red plaid shirt, jeans, boots - walking right, stride frame
    "cowboy": """
....MMMMM....
....MmmmM....
..MMMMMMMMM..
....EEEEE....
....EEKEK....
....EEEEE....
....BBBBB....
.....BBB.....
...RrRRrRR...
..RRrRRrRRR..
..E.RrRRr.E..
....RrRRr....
....ddddd....
...DD...DD...
..DD.....DD..
.KK.......KK.""",
    # legs together
    "cowboy2": """
....MMMMM....
....MmmmM....
..MMMMMMMMM..
....EEEEE....
....EEKEK....
....EEEEE....
....BBBBB....
.....BBB.....
...RrRRrRR...
..RRrRRrRRR..
...ERrRRrE...
....RrRRr....
....ddddd....
....DD.DD....
....DD.DD....
...KKK.KKK...""",
    # small cowboy for the windows (7x10)
    "cowboy_s": """
..MMM..
MMMMMMM
..EEE..
..BBB..
.RrRrR.
E.RrR.E
..ddd..
..D.D..
.D...D.
K.....K""",
    # Spot: little white dog with a black patch and a red collar, facing right
    "spot": """
.......kk..
.......WWWK
W......WKWW
.WWWWWWRW..
.WWKKWWWW..
.WWKKWWWW..
.W.W..W.W..""",
    "spot2": """
.......kk..
.......WWWK
.W.....WKWW
.WWWWWWRW..
.WWKKWWWW..
.WWKKWWWW..
..W.W..W.W.""",
    # Spot the angel: halo and little wings
    "angel_spot": """
.......YYY..
.......Y.Y..
.ww.........
www....kk...
wwww...WWWK.
.ww....WKWW.
.WWWWWWRW...
.WWKKWWWW...
.WWKKWWWW...
.W.W..W.W...""",
    # the car: red sedan facing right
    "car": """
.....RRRRR.....
....RCCRCCR....
.RRRRRRRRRRRRR.
RRRRRRRRRRRRRRY
.RRKKRRRRRKKRR.
...KK.....KK...""",
    # the box: a wrapped present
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
    # Southern Pacific diesel, side view facing right (grey body, orange nose band, headlight)
    "loco": """
....................OOO...
..sssssssssssssss..OOOOO..
..sSSSSSSSSSSSSSs.OOCCOOO.
..sSSSSSSSSSSSSSsOOOCCOOOO
..sSSSSSSSSSSSSSsOOOOOOOOO
.OOOOOOOOOOOOOOOOOOOOOOOOY
.ssssssssssssssssssssssss.
..KKK..KKK.......KKK..KKK.""",
    # the loco nose-on (the video's shot of SP 'bloody nose')
    "loco_front": """
...sssssss...
..sSSSSSSSs..
..sCCCsCCCs..
..sSSSSSSSs..
.sSSSSSSSSSs.
.sSSSYSYSSSs.
.OOOOOOOOOOO.
.OOORRRRROOO.
.OOOOOOOOOOO.
.sSSSSSSSSSs.
KKKKKKKKKKKKK
.KK.......KK.""",
    # a brown boxcar
    "boxcar": """
MMMMMMMMMMMMMMMMMM
MmmMMMMMMMMMMMmmMM
MmmMMMMMMMMMMMmmMM
MmmMMMMMMMMMMMmmMM
MMMMMMMMMMMMMMMMMM
.KKK..........KKK.""",
    # Spot's doghouse
    "doghouse": """
......r......
.....rRr.....
....rRRRr....
...rRRRRRr...
..rRRRRRRRr..
.rRRRRRRRRRr.
rrrrrrrrrrrrr
.MMMMMMMMMMM.
.MMMMKKKMMMM.
.MMMKKKKKMMM.
.MMMKKKKKMMM.
.MMMKKKKKMMM.""",
    "bone": """
W...W
.WWW.
W...W""",
    "cloud": """
..WWW....
.WWWWW.W.
WWWWWWWWW
.wwwwwww.""",
    "house": """
.....rrr.....
...rrrrrrr...
.rrrrrrrrrrr.
rrrrrrrrrrrrr
.TTTTTTTTTTT.
.TYYTTTTTYYT.
.TYYTTKTTYYT.
.TTTTTKTTTTT.
.TTTTTKTTTTT.""",
    "house2": """
.....ggg.....
...ggggggg...
.ggggggggggg.
ggggggggggggg
.CCCCCCCCCCC.
.CYYCCCCCYYC.
.CYYCCKCCYYC.
.CCCCCKCCCCC.
.CCCCCKCCCCC.""",
    "hat": """
...MMM...
..MmmmM..
MMMMMMMMM""",
    # red acoustic guitar
    "guitar": """
..k..
..k..
..k..
..k..
.RRR.
RRRRR
RRKRR
RRRRR
.RRR.""",
    # bass drum front with the band's red star
    "drum": """
..WWWWW..
.WWWWWWW.
WWWWRWWWW
WWWRRRWWW
WWRRRRRWW
WWWRWRWWW
.WWWWWWW.
..WWWWW..""",
    "sun": """
..YYYY..
.YYYYYY.
YYYOOYYY
YYOOOOYY
YYOOOOYY
YYYOOYYY
.YYYYYY.
..YYYY..""",
    "note": """
.YYY
.Y.Y
.Y.Y
YY.Y
YYYY
...Y""",
    "star": """
....Y....
....Y....
...YYY...
YYYYWYYYY
.YYWWWYY.
..YYYYY..
..YY.YY..
.YY...YY.""",
    "santa": """
.......WW
....RRRWW
...RRRR..
..RRRRR..
WWWWWWWW.""",
    "heart": """
.RR.RR.
RRRRRRR
RRRRRRR
.RRRRR.
..RRR..
...R...""",
    "pine": """
...g...
..ggg..
.ggggg.
..ggg..
.ggggg.
ggggggg
...b...""",
    "cactus": """
..G..
..G.G
G.G.G
G.GGG
GGG..
..G..
..G..""",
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
    return s.drawn(f"hb_{name}{scale}{'f' if flip else ''}", w * scale, h * scale, draw)


def sky(s, key, top=DAY_TOP, bot=DAY_BOT, w=None, h=None):
    W, H = w or s.W, h or s.H

    def draw(d, im):
        for y in range(H):
            f = y / max(1, H - 1)
            d.line([(0, y), (W - 1, y)], fill=tuple(int(top[i] + (bot[i] - top[i]) * f) for i in range(3)) + (255,))
    return s.drawn(f"{key}{W}x{H}", W, H, draw)


def calendar(s, k, scale=1):
    """Calendar page k: a red header, a 4x3 grid of days, k days crossed off in red (k = 0..12)."""
    w, h = 11 * scale, 12 * scale

    def draw(d, im):
        d.rectangle([0, 0, w - 1, h - 1], fill=(250, 250, 245, 255))
        d.rectangle([0, 0, w - 1, 3 * scale - 1], fill=((200, 20, 20), (20, 150, 50), (40, 90, 200))[k % 3] + (255,))
        for n in range(12):
            gx, gy = n % 4, n // 4
            x0, y0 = (1 + gx * 2.5) * scale, (4 + gy * 2.6) * scale
            col = (220, 20, 20) if n < k else (120, 120, 130)
            d.rectangle([x0, y0, x0 + scale * 1.5 - 1, y0 + scale * 1.5 - 1], fill=col + (255,))
    return s.drawn(f"hb_cal{k}_{scale}", w, h, draw)


def dresser(s, w, h, open_px=0):
    """A wooden dresser w x h with three drawers; the top drawer pulled out by open_px (shown as a lighter band)."""
    def draw(d, im):
        d.rectangle([0, 0, w - 1, h - 1], fill=(110, 65, 30, 255))
        d.rectangle([0, 0, w - 1, 0], fill=(150, 95, 45, 255))
        dh = (h - 2) // 3
        for i in range(3):
            y0 = 1 + i * dh
            d.rectangle([1, y0 + 1, w - 2, y0 + dh - 1], fill=(140, 85, 40, 255))
            d.point((w // 2, y0 + dh // 2), fill=(255, 200, 40, 255))
        if open_px:
            d.rectangle([0, 1, w - 1, 1 + open_px], fill=(90, 50, 20, 255))
    return s.drawn(f"hb_dresser{w}x{h}o{open_px}", w, h, draw)


def times(s, prefix, t0=0.0, t1=1e9):
    return [t for w, t, _ in s.cues.words if w.lower().strip(",.!?'\"()").startswith(prefix) and t0 <= t < t1]


def choruses(s):
    c = s.cues
    out = []
    for a, z in SPANS:
        z = min(z, c.duration - 1.0)
        words = [t for _, t, _ in c.words if a <= t < z]
        happy = times(s, "happy", a, z)
        bars = c.bars_in(a, z) or [a]
        light = happy[0] if happy else (words[0] if words else c.beat_after(a + 0.2))
        onyx = happy[1] if len(happy) > 1 else bars[min(2, len(bars) - 1)]
        opal1 = bars[len(bars) // 2]
        good = times(s, "good", a, z)
        sky2 = good[0] if good and good[0] > opal1 + 0.5 else (words[-1] if words and words[-1] > opal1 + 1 else bars[-1])
        hey = times(s, "hey", a, z + 1.5)
        out.append(dict(a=a, z=z, words=words, happy=happy, boys=times(s, "boy", a, z), lightning=light, onyx=onyx,
                        sky1=onyx + 1.0, opal1=opal1, sky2=sky2, opal2=min(sky2 + 1.2, z - 0.3),
                        sunshine=hey[0] if hey else None, sleepless=None, rounds=happy))
    return out


def runs(s):
    return [(h["a"], h["z"]) for h in choruses(s)]


def verses(s):
    end = s.cues.duration - 0.2
    marks = [0.4] + [t for h in choruses(s) for t in (h["a"], h["z"])] + [end]
    return [(a, b) for a, b in zip(marks[::2], marks[1::2])]


def hubbas(s, t0=0.0, t1=1e9):
    """First 'hubba' of each fill (a fill = hubbas less than 0.8 s apart)."""
    hs = times(s, "hubba", t0, t1)
    return [t for i, t in enumerate(hs) if i == 0 or t - hs[i - 1] > 0.8]


def walker(s, keys, t0, t1, p0, p1, z=20, beats=None):
    """Walk from p0 (x, y) to p1 over t0..t1, switching between the stride frames `keys` on every beat."""
    marks = [t0] + [t for t in (beats if beats is not None else s.cues.beats_in(t0 + 0.05, t1 - 0.05))] + [t1]
    span = max(1e-6, t1 - t0)

    def at(t):
        f = (t - t0) / span
        return p0[0] + (p1[0] - p0[0]) * f, p0[1] + (p1[1] - p0[1]) * f
    for i, (a, b) in enumerate(zip(marks, marks[1:])):
        s.pic(keys[i % len(keys)], a, b, *at(a), to=at(b), z=z)


def wreath(s, scale=1):
    """A green wreath with a red bow (for the loco's nose)."""
    r = 4 * scale

    def draw(d, im):
        d.ellipse([0, 0, 2 * r, 2 * r], outline=(20, 170, 50, 255), width=max(2, scale + 1))
        d.rectangle([r - scale, 2 * r - scale, r + scale, 2 * r], fill=(230, 20, 20, 255))
        for x, y in ((r, 0), (0, r), (2 * r, r)):
            d.point((x, y), fill=(230, 20, 20, 255))
    return s.drawn(f"hb_wreath{scale}", 2 * r + 1, 2 * r + 1, draw)

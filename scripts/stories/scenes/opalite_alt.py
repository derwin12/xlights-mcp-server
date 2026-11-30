"""Opalite - alternate scenes for verse 2 and the bridge on the window matrices and Matrix Seeds (user 2026-11-30: "add
some variety to the storybook scenes used in the matrix-seeds and the 2 window matrices").

Each story keeps its main scene in the intro, verses 1 and the choruses; `carve(s, windows)` cuts the main scene out of
the alt windows (verse 2 = chorus 1 end -> chorus 2 start, the bridge = chorus 2 end -> chorus 3 start) and the
scene functions below fill them:
  TV window (13x27)    verse 2: a red retro phone ringing (the infomercial's 'call now')
                       bridge:  a disco ball turning, light beams, flashes on 'storm'
  rock window (17x27)  verse 2: the pet rock's wedding (the video's caption: Rock and Opalite married) - rock in a veil
                                beside an opal, hearts, gold rings
                       bridge:  the rock under an umbrella in the rain, lightning, a hop on 'bump'
  Matrix Seeds (28x27) verse 2: candlelit dinner for two - table, flickering candles, glasses clinking on the bars
                       bridge:  Christmas by the fireplace - fire, stockings, presents, lightning in the window
"""

from opalite_common import ART, AQUA, GOLD, LAV, PINK, RED, TEAL, WHITE, art, choruses, times

ART.update({
    "phone": """
..RRRRRRR..
.RRrrrrrRR.
RR.......RR
R..RRRRR..R
..RRWRWRR..
.RRRWRWRRR.
.RRRRRRRRR.
.RRRRRRRRR.""",
    "phone_up": """
.RRRRRRR...
RRrrrrrRR..
R.......RR.
...........
..RRWRWRR..
.RRRWRWRRR.
.RRRRRRRRR.
.RRRRRRRRR.""",
    "discoball": """
...SWS...
.SWSuSWS.
SWSuWSuSW
WSuSWSuSW
SuWSuWSWS
.SWSuSWS.
...SWS...""",
    "discoball2": """
...WSW...
.WSuSWSW.
WSuSWuSWS
SuSWSuWSW
uSWSuSWuS
.WSuWSWS.
...WSW...""",
    "veil": """
.WWWWW.
WwWwWwW
W.....W
w.....w""",
    "ring": """
.YY.
Y..Y
Y..Y
.YY.""",
    "umbrella": """
.....T.....
...PPTPP...
.PPPTTTPPP.
PPPPTTTPPPP
P.P.T.P.P.P
....T......
....T......
....TT.....""",
    "table": """
WWWWWWWWWWWWWWWWWWWW
WpWWWWWWWWWWWWWWWWpW
.p................p.
.p................p.
.p................p.
.B................B.""",
    "candle_s": """
W
W
W
y""",
    "flame_s": """
Y
O""",
    "flame_s2": """
.Y
O.""",
    "wine": """
P.P
PPP
.W.
.W.
WWW""",
    "fireplace": """
SSSSSSSSSSSSSSSS
SsssssssssssssSS
Ss............sS
Ss............sS
Ss............sS
Ss............sS
Ss............sS
SSSSSSSSSSSSSSSS""",
    "fire": """
...Y..O...
..YOY.OY..
.YOROYORY.
YORRROORRO
ORRrRRRrRR""",
    "fire2": """
..O....Y..
.OYO..YOY.
YORYO.ORYO
ORRROYRRRO
RRrRRRRrRR""",
    "stocking": """
RRR
WWW
RRR
RRR
RRRR
RRRRR
.RRR.""",
    "stocking_g": """
GGG
WWW
GGG
GGG
GGGG
GGGGG
.GGG.""",
})


def alt_windows(s):
    ch = choruses(s)
    return [(ch[0]["z"], ch[1]["a"]), (ch[1]["z"], ch[2]["a"])]


def carve(s, windows, pad=0.0):
    """Remove the main scene's effects inside `windows` (trimming the ones that overlap an edge)."""
    keep = []
    for f in s.fx:
        parts = [(f.t0, f.t1)]
        for a, b in windows:
            a, b = int(round((a - pad) * 1000)), int(round((b + pad) * 1000))
            nxt = []
            for p, q in parts:
                if q <= a or p >= b:
                    nxt.append((p, q))
                    continue
                if p < a:
                    nxt.append((p, a))
                if q > b:
                    nxt.append((b, q))
            parts = nxt
        for p, q in parts:
            if q - p >= 50:
                g = type(f)(f.name, p, q, dict(f.settings), f.palette, f.z, dict(f.look))
                keep.append(g)
    s.fx[:] = keep


def _hearts_on_love(s, a, b, x, y, spread=3):
    for i, t in enumerate(times(s, "love", a, b)):
        s.glide(art(s, "heart_s"), [(t, x + (i % 3 - 1) * spread, y), (t + 2.0, x + (i % 2) * 2, -4)], z=30)


# ---------------------------------------------------------------- TV window (13x27)

def tv_phone(s, a, b):
    c = s.cues
    s.wash(a, b, (30, 12, 25), z=0, fade_in=0.4, fade_out=0.4)
    keys = [art(s, "phone"), art(s, "phone_up")]
    bars = c.bars_in(a + 0.3, b - 0.3)
    ts = [a]
    for bar in bars:                      # rings twice every other bar: handset jumps on the beats
        ts += c.beats_in(bar, bar + 1.0)
    ts = sorted(set(t for t in ts if a <= t < b - 0.2))
    s.flash(keys, ts, 6, 19, z=20, end=b)
    for i, bar in enumerate(bars[::2]):
        for k in range(2):
            s.ring(bar + k * 0.25, 6, 15, (PINK, GOLD)[k], r=8, width=1, dur=0.5)
    _hearts_on_love(s, a, b, 6, 10)


def tv_disco(s, a, b):
    c = s.cues
    s.wash(a, b, (12, 4, 25), z=0, fade_in=0.4, fade_out=0.4)
    line = s.drawn("ball_line", 1, 5, lambda d, im: d.line([(0, 0), (0, 4)], fill=(150, 150, 160, 255)))
    s.pic(line, a, b, 6, 2, z=18)
    s.flash([art(s, "discoball"), art(s, "discoball2")], [a] + c.beats_in(a + 0.2, b), 6, 8, z=20, end=b)
    s.twinkle(a, b, (PINK, TEAL, LAV, GOLD, WHITE), count=14, steps=12, z=4)
    for i, bar in enumerate(c.bars_in(a, b)):
        s.sweep(bar, bar + 0.8, (TEAL, PINK, LAV)[i % 3], ("left", "right")[i % 2], band=(12, 26), z=8)
    for t in times(s, "storm", a, b):
        s.wash(t, t + 0.2, WHITE, z=30, fade_out=0.15)
    for t in times(s, "bump", a, b):
        s.ring(t, 6, 8, GOLD, r=12, width=2, dur=0.6)


# ---------------------------------------------------------------- rock window (17x27)

def rock_wedding(s, a, b):
    c = s.cues
    s.wash(a, b, (60, 25, 60), z=0, fade_in=0.4, fade_out=0.4)
    s.show(art(s, "pedestal"), a, b, 8, 22, enter="fade", z=16)
    s.show(art(s, "rock"), a, b, 5, 15, enter="fade", hits=c.bars_in(a + 0.5, b), amp=1, z=20)
    s.show(art(s, "veil"), a + 0.6, b, 5, 11, enter="top", z=21)
    s.show(art(s, "opal_s"), a + 1.0, b, 13, 15, enter="pop", hits=c.bars_in(a + 0.5, b)[1:], amp=1, z=20)
    for i, bar in enumerate(c.bars_in(a + 1.5, b - 1.0)[::2]):
        s.glide(art(s, "heart_s"), [(bar, 9, 12), (bar + 2.0, 8 + (i % 3) - 1, -4)], z=24)
    for k, t in enumerate(c.bars_in(a + 2, b)[::4]):
        s.show(art(s, "ring"), t, t + 1.6, 8 + (k % 2) * 2, 5, enter="pop", exit="fade", z=24)
        s.ring(t, 8, 5, GOLD, r=9, width=1, dur=0.5)
    s.twinkle(a, b, (PINK, WHITE, GOLD), count=6, z=2)
    _hearts_on_love(s, a, b, 8, 12)


def rock_umbrella(s, a, b):
    c = s.cues
    s.wash(a, b, (10, 12, 35), z=0, fade_in=0.4, fade_out=0.4)
    s.show(art(s, "pedestal"), a, b, 8, 22, enter="fade", z=16)
    bump = times(s, "bump", a, b)
    hits = [t for t in bump] + [t + 0.35 for t in bump]
    s.show(art(s, "rock"), a, b, 8, 14, enter="fade", hits=hits, amp=3, z=20)
    s.show(art(s, "umbrella"), a + 0.5, b, 9, 7, enter="top", hits=hits, amp=3, z=21)
    drop = art(s, "drop")
    for i, t in enumerate(c.beats_in(a, b - 0.8)):
        for j in range(2):
            x = (i * 5 + j * 9) % 17
            if 3 <= x <= 14:          # the umbrella keeps the middle dry
                x = (x + 11) % 17 if x < 9 else x
            s.glide(drop, [(t + j * 0.2, x, -1), (t + j * 0.2 + 0.9, x, 28)], z=18)
    for t in times(s, "storm", a, b):
        s.wash(t, t + 0.2, WHITE, z=30, fade_out=0.15)
        s.pic(art(s, "bolt_s"), t, t + 0.35, 14, 4, z=25)


# ---------------------------------------------------------------- Matrix Seeds (28x27)

def seeds_dinner(s, a, b):
    c = s.cues
    s.wash(a, b, (35, 14, 10), z=0, fade_in=0.4, fade_out=0.4)
    s.show(art(s, "table"), a, b, 14, 21, enter="fade", z=16)
    for x in (10, 18):
        s.pic(art(s, "candle_s"), a, b, x, 15, fade_in=0.4, z=18)
        s.flash([art(s, "flame_s"), art(s, "flame_s2")], [a] + c.beats_in(a + 0.2, b), x, 12, z=19, end=b)
    for x, ph in ((5, 0), (23, 1)):       # the two glasses clink together every bar
        pts = [(a, x, 15)]
        for i, bar in enumerate(c.bars_in(a + 1, b - 1)):
            pts += [(bar, x, 15), (bar + 0.25, 14 + (-2 if x < 14 else 2), 14), (bar + 0.6, x, 15)]
        pts.append((b, x, 15))
        s.glide(art(s, "wine"), pts, z=20)
    for bar in c.bars_in(a + 1, b - 1):
        s.ring(bar + 0.25, 14, 13, GOLD, r=5, width=1, dur=0.35)
    s.twinkle(a, b, (GOLD, (255, 160, 60)), count=5, z=2)
    _hearts_on_love(s, a, b, 14, 10, spread=5)


def seeds_fireplace(s, a, b):
    c = s.cues
    s.wash(a, b, (25, 12, 18), z=0, fade_in=0.4, fade_out=0.4)
    s.show(art(s, "fireplace"), a, b, 14, 19, enter="fade", z=14)
    s.flash([art(s, "fire"), art(s, "fire2")], [a] + c.beats_in(a + 0.2, b), 14, 21, z=16, end=b)
    s.twinkle(a, b, ((255, 140, 30), GOLD), count=4, z=3)
    for x, k in ((8, "stocking"), (14, "stocking_g"), (20, "stocking")):
        s.show(art(s, k), a + 0.3, b, x, 9, enter="top", hits=c.bars_in(a + 1, b)[x % 2::2], amp=1, z=18)
    s.show(art(s, "gift"), a + 0.8, b, 3, 23, enter="bottom", z=18)
    s.show(art(s, "gift_g"), a + 1.0, b, 25, 23, enter="bottom", z=18)
    win = s.drawn("small_window", 6, 5, lambda d, im: d.rectangle([0, 0, 5, 4], fill=(10, 15, 50, 255),
                                                                     outline=(200, 190, 170, 255)))
    s.pic(win, a, b, 24, 4, fade_in=0.4, z=12)
    s.snow(a, b, count=2, speed=4, z=13)
    for t in times(s, "storm", a, b):
        s.wash(t, t + 0.2, WHITE, z=30, fade_out=0.15)
    _hearts_on_love(s, a, b, 14, 10, spread=5)

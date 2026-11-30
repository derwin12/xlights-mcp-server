"""Taylor Swift 'Patient Zero' - a few SuperStar-style scenes on the Mega Tree (20x75, 180 degrees).

    cd scripts
    python matrix_scenes.py stories/scenes/patient_zero_tree.py F:/ShowFolderAI/Taylor-Swift-Patient-Zero.xsq \
        --model "Mega Tree" --size 20x75 --overlay --out F:/ShowFolderAI/Taylor-Swift-Patient-Zero-MatrixScenes.xsq

Only five short scenes: with --overlay the tree keeps its shaders/tint and lyric pictures everywhere else and goes
dark under each scene. Colours follow the song's Christmas story (ice blue/white verses, red/gold, red/green).
Words are stacked vertically (one bold letter per row) because the tree is 20 LEDs wide and 75 tall.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

PREFIX = "patient_zero_tree"

RED, GREEN, WHITE, GOLD = (255, 20, 20), (20, 220, 60), (255, 255, 255), (255, 190, 30)
ICE, SNOW = (64, 160, 255), (190, 230, 255)
Z_BG, Z_SWEEP, Z_RING, Z_BACK, Z_PIC, Z_FRONT, Z_WORD = 0, 10, 12, 18, 20, 25, 30
W, H, CX = 20, 75, 10
L, R = 5, 15
SH = 75


def Y(v):
    """A row laid out for the 75-row tree, scaled to this tree's height."""
    return round(v * SH / 75)


# ---------------------------------------------------------------- pixel art (user: no emoji faces, drawn pixel art)

PAL = {"R": (230, 20, 30), "r": (140, 0, 10), "P": (255, 120, 120), "G": (20, 190, 50), "g": (0, 110, 30),
       "L": (140, 255, 120), "Y": (255, 200, 30), "y": (200, 120, 0), "W": (255, 255, 255), "w": (190, 220, 255),
       "B": (110, 70, 30), "O": (255, 120, 0)}

ART = {
    "heart": """
.RR...RR.
RPRR.RRRR
RPRRRRRRR
RRRRRRRRR
.RRRRRRR.
..RRRRr..
...RRr...
....r....""",
    "star": """
.....Y.....
.....Y.....
....YWY....
....YYY....
YYYYYYYYYYY
.YYYYYYYYy.
..YYYYYYy..
...YYYYy...
...YYyYY...
..YYy..Yy..
.Yy.....yY.""",
    "tree": """
.......Y.......
......YWY......
.......Y.......
.......G.......
......GGG......
.....GGRGG.....
......GGG......
.....GGGGG.....
....GGGgGYG....
...GGWGGGGGG...
.....GGGGG.....
....GGGGGRGG...
...GGYGGGGGGG..
..GGGGGGgGGWGG.
.GGRGGGGGGGGGGG
.......B.......
......BBB......""",
    "gift": """
....Y...Y....
...YyY.YyY...
....YYYYY....
RRRRRRYRRRRRR
RPRRRRYRRRRRr
YYYYYYYYYYYYY
RRRRRRYRRRRRr
RPRRRRYRRRRRr
RRRRRRYRRRRRr
RRRRRRYRRRRRr
RRRRRRYRRRRRr
rrrrrrYrrrrrr""",
    "bauble": """
.....YYY.....
.....y.y.....
....yYYYy....
...RRRRRRR...
..RWWRRRRRR..
.RWWRRRRRRRR.
.RWRRRRRRRRR.
RRRRRRRRRRRRr
YYYYYYYYYYYYY
RRRRRRRRRRRRr
.RRRRRRRRRRr.
.RRRRRRRRRRr.
..RRRRRRRRr..
...rRRRRRr...
.....rrr.....""",
    "germ": """
.......L.......
.L.....G.....L.
..G...GGG...G..
...GGGGGGGGG...
...GgGGGGGGG...
..GGGGGLGGgGG..
..GGLGGGGGGGG..
LGGGGGGGGgGGGGL
..GGGGgGGGGLG..
..GGGGGGGGGGG..
...GGGLGGGgG...
...GGGGGGGGG...
..G...GGG...G..
.L.....G.....L.
.......L.......""",
    "trident": """
R....R....R
R....R....R
R...RRR...R
RR..RRR..RR
.RR..R..RR.
..RRRRRRR..
.....r.....
.....R.....
.....r.....
.....R.....
.....r.....
.....R.....
.....r.....
.....R.....
.....r.....
.....R.....
.....r.....
.....R.....
....RRR....""",
    "halo": """
.....YYYYYYY.....
...YY.......YY...
..Y...........Y..
...YY.......YY...
.....YYYYYYY.....
.................
WW.............WW
WWW...........WWW
wWWW.........WWWw
.wWWW.......WWWw.
..wWWW.....WWWw..
...wWWW...WWWw...
....wWW...WWw....
.....wW...Ww.....""",
    "flake": """
.....w.....
...w.W.w...
....WWW....
.w..wWw..w.
..W..W..W..
WWWWWWWWWWW
..W..W..W..
.w..wWw..w.
....WWW....
...w.W.w...
.....w.....""",
}


def art(s, name, scale=1):
    rows = [r for r in ART[name].strip().splitlines() if r]
    w, h = max(len(r) for r in rows), len(rows)

    def draw(d, im):
        for y, row in enumerate(rows):
            for x, ch in enumerate(row):
                if ch in PAL:
                    d.rectangle([x * scale, y * scale, x * scale + scale - 1, y * scale + scale - 1],
                                fill=PAL[ch] + (255,))
    return s.drawn(f"{name}{scale}", w * scale, h * scale, draw)


def vword(s, text, t0, t1, x, ytop, color, shade=None, stagger=0.08, step=None, hits=(), z=Z_WORD):
    """A word written down the tree, one letter per row; letters drop in one after another."""
    step = step or max(7, round(9 * s.H / 75))
    ytop = max(0, min(ytop, s.H - len(text) * step))   # the whole word stays on the tree
    for i, ch in enumerate(text):
        if ch == " ":
            continue
        key = s.word(ch, color, font=6, shade=shade)
        y = ytop + i * step + s.size(key)[1] / 2
        s.show(key, t0 + i * stagger, t1, x, y, enter="top", enter_s=0.25, hits=hits, amp=1, z=z)


def sweeps(s, t0, t1, colors, side=("bottom", "top")):
    for i, b in enumerate(s.cues.bars_in(t0, t1)):
        s.sweep(b, min(b + 0.6, t1), colors[i % len(colors)], side[i % len(side)], z=Z_SWEEP)


def devil_halo(s):
    """Party intro: confetti, then a red trident up top and a gold halo with wings below."""
    c = s.cues
    party, devil = c.w("party", 10), c.w("devil", 12)
    halo = c.w("halo", devil)
    t1 = halo + 1.6
    s.show(art(s, "bauble"), party - 0.3, devil, CX, Y(37), enter="pop", exit="shrink", exit_s=0.2,
           hits=c.beats_in(party, devil), amp=2)
    s.twinkle(party - 0.3, devil, (GOLD, RED, GREEN, WHITE), count=18)
    s.show(art(s, "trident"), devil, t1, CX, Y(14), enter="top", hits=c.beats_in(devil + 0.4, t1), amp=2)
    s.ring(devil + 0.2, CX, Y(14), RED, r=16)
    s.show(art(s, "halo"), halo, t1, CX, Y(58), enter="bottom", hits=c.beats_in(halo + 0.4, t1), amp=2)
    s.ring(halo + 0.2, CX, Y(58), GOLD, r=16)
    return party - 0.3, t1


def first_zero(s):
    """First 'patient zero': PATIENT / ZERO down the tree, a pixel germ pops, then snow and trees in the gap."""
    c = s.cues
    pat = c.w("patient", 75)
    zero = c.w("zero", pat)
    t1 = min(zero + 5.5, c.w("bet", zero) - 0.3)
    vword(s, "PATIENT", pat, zero + 1.6, L, Y(4), WHITE, shade=RED)
    vword(s, "ZERO", zero, zero + 1.6, R, Y(18), GOLD, shade=RED)
    s.ring(zero, CX, Y(37), RED, r=22)
    s.show(art(s, "germ"), zero + 1.6, t1, CX, Y(30), enter="pop", exit="shrink", exit_s=0.2,
           hits=c.beats_in(zero + 1.8, t1), amp=2)
    s.show(art(s, "tree"), zero + 2.2, t1, CX, Y(60), enter="bottom", hits=c.beats_in(zero + 2.4, t1)[1::2], amp=2,
           z=Z_BACK)
    s.snow(zero + 1.6, t1, count=6)
    sweeps(s, pat, t1, (ICE, WHITE))
    return pat - 0.2, t1


def zero_swaps(s):
    """Chorus repeats of 'patient zero': quick picture swaps on every hit, words stay up."""
    c = s.cues
    p1 = c.w("patient", 134)
    hits = [t for w, t, _ in c.words if p1 <= t <= p1 + 5.5 and (w.startswith("patient") or w.startswith("zero"))]
    t1 = hits[-1] + 1.4
    vword(s, "ZERO", p1, t1, CX, Y(4), WHITE, shade=GREEN, stagger=0.05)
    s.flash([art(s, n) for n in ("germ", "tree", "gift", "germ", "star", "flake")][:len(hits)], hits, CX, Y(56), end=t1)
    for i, h in enumerate(hits):
        s.ring(h, CX, Y(56), (RED, GREEN, GOLD)[i % 3], r=14, dur=0.5)
    return p1 - 0.2, t1


def loves(s):
    """'loves' x3: hearts float up the tree, one per beat."""
    c = s.cues
    t0 = c.w("loves", 145) - 0.3
    t1 = c.w_end("loves", c.w("loves", c.w("loves", t0 + 0.5) + 0.2)) + 1.2
    for i, b in enumerate(c.beats_in(t0, t1 - 1.0)):
        x = (L, R, CX)[i % 3]
        s.glide(art(s, "heart"), [(b, x, Y(72)), (b + 1.6, x + (2 if i % 2 else -2), Y(4))], z=Z_FRONT)
    s.twinkle(t0, t1, (RED, WHITE), count=10)
    return t0, t1


def ending(s):
    """Last 'patient zero': words down the tree, a pixel star on top, snowfall to the end."""
    c = s.cues
    pat = c.w("patient", 285)
    zero = c.w("zero", pat)
    t1 = min(c.duration - 0.1, zero + 6)
    vword(s, "PATIENT", pat, t1, L, Y(10), SNOW, shade=ICE)
    vword(s, "ZERO", zero, t1, R, Y(24), WHITE, shade=RED)
    s.show(art(s, "star"), zero + 0.6, t1, CX, Y(4), enter="pop", z=Z_FRONT)
    s.ring(zero, CX, Y(37), WHITE, r=24, dur=1.0)
    s.snow(pat, t1, count=8)
    return pat - 0.2, t1


def build(s):
    """Works on any tree width: centre and the two word columns follow s.W (20 on ShowFolderAI, 32 on ShowFolderQA)."""
    global CX, L, R, SH
    CX, L, R = s.W // 2, s.W // 4, s.W - s.W // 4
    SH = s.H
    s.windows = [sc(s) for sc in (devil_halo, first_zero, zero_swaps, loves, ending)]
    for a, b in s.windows:
        print(f"  scene {a:6.2f} - {b:6.2f}")

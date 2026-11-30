"""Taylor Swift 'Opalite' - five short storybook scenes on the mega trees (32x75 QA, 28x50 production), --overlay.

    python matrix_scenes.py stories/scenes/opalite_tree.py F:/ShowFolderQA/Taylor-Swift-Opalite.xsq \
        --model "AAA Mega Super Tree" --size 32x75 --overlay --out ...

The tree keeps its shaders everywhere else and goes dark under each scene:
1. first chorus: lightning bolts on 'lightning strikes', a moon and stars on 'onyx night', OPALITE drops down the
   tree and becomes a big opal gem;
2. 'sunshine': a sun climbs the tree, opals flash on the second 'opalite';
3. second chorus: sleepless moon, then a shower of opals falls down the tree;
4. the bridge 'storm': a storm cloud, rain and lightning;
5. the finale: the sun, OPALITE and the big opal, and a lit Christmas tree on 'amazing'.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from opalite_common import AQUA, GOLD, LAV, OPAL, PINK, TEAL, WHITE, art, choruses, times  # noqa: E402

PREFIX = "opalite_tree"
W, H, CX, L, R, SH = 32, 75, 16, 8, 24, 75


def Y(v):
    """A row laid out for the 75-row tree, scaled to this tree's height."""
    return round(v * SH / 75)


def vword(s, text, t0, t1, x, ytop, color, shade=None, stagger=0.08, hits=(), z=30):
    """A word down the tree, one bold letter per row; letters drop in one after another."""
    step = max(7, round(9 * s.H / 75))
    ytop = max(0, min(ytop, s.H - len(text) * step))
    for i, ch in enumerate(text):
        key = s.word(ch, color, font=6, shade=shade)
        s.show(key, t0 + i * stagger, t1, x, ytop + i * step + s.size(key)[1] / 2, enter="top", enter_s=0.25,
               hits=hits, amp=1, z=z)


def bolts(s, t0, t1):
    """Lightning: bolts flash left and right on the beats, a white ring each time."""
    hits = s.cues.beats_in(t0, t1) or [t0]
    for i, b in enumerate(hits):
        x = (L, R)[i % 2]
        s.pic(art(s, "bolt", 2), b, b + 0.35, x, Y(28 + 10 * (i % 2)), z=25)
        s.ring(b, x, Y(20), WHITE, r=14, width=2, dur=0.4)


def night(s, t0, t1):
    s.show(art(s, "moon", 2), t0, t1, R, Y(14), enter="top", exit="fade", z=22)
    s.twinkle(t0, t1, (WHITE, AQUA, LAV), count=14, z=2)


def big_opal(s, t0, t1, y):
    s.show(art(s, "opal", 2), t0, t1, CX, y, enter="pop", exit="fade", hits=s.cues.beats_in(t0 + 0.4, t1)[::2], z=24)
    s.ring(t0, CX, y, PINK, r=22, width=2, dur=0.6)
    s.ring(t0 + 0.3, CX, y, TEAL, r=26, width=2, dur=0.7)
    s.twinkle(t0, t1, OPAL, count=16, z=2)


def chorus_one(s, h):
    t0 = h["dancing"] - 0.3
    s.twinkle(t0, h["lightning"], OPAL, count=12, z=2)
    bolts(s, h["lightning"], h["onyx"] - 0.2)
    night(s, h["onyx"], h["sky1"] + 0.3)
    vword(s, "ONYX", h["onyx"], h["sky1"], L, Y(30), WHITE, shade=LAV)
    vword(s, "OPALITE", h["sky1"], h["opal1"] + 1.6, CX, Y(4), WHITE, shade=TEAL, stagger=0.06)
    t1 = h["opal1"] + 4.0
    big_opal(s, h["opal1"] + 1.6, t1, Y(40))
    return t0, t1


def sunshine(s, h):
    t0 = h["sunshine"] - 0.3
    t1 = h["z"] + 0.5
    sun = art(s, "sun", 2)
    s.glide(sun, [(t0, CX, Y(80)), (t0 + 2.0, CX, Y(22)), (h["opal2"], CX, Y(22))], z=22)
    s.pic(sun, h["opal2"], t1, CX, Y(22), fade_out=0.6, z=22)
    s.twinkle(t0, t1, (GOLD, WHITE), count=10, z=2)
    gems = [art(s, "opal_s", 2)]
    for i, b in enumerate(s.cues.beats_in(h["opal2"], t1)):
        s.show(gems[0], b, t1, (L, R, CX)[i % 3], Y(50 + 8 * (i % 3)), enter="pop", z=24)
    return t0, t1


def chorus_two(s, h):
    t0 = (h["sleepless"] or h["onyx"]) - 0.3
    night(s, t0, h["sky1"])
    if h["sleepless"]:
        vword(s, "NIGHT", h["onyx"], h["sky1"], L, Y(24), AQUA, shade=LAV)
    t1 = h["opal1"] + 3.5
    gem = art(s, "opal_s", 2)
    for i, b in enumerate(s.cues.beats_in(h["sky1"], t1 - 1.2)):    # a shower of opals
        for j in range(2):
            x = 4 + ((i * 11 + j * 17) % (s.W - 8))
            s.glide(gem, [(b + j * 0.2, x, -6), (b + j * 0.2 + 1.4, x + (2 if j else -2), s.H + 6)], z=24)
    s.ring(h["opal1"], CX, Y(40), PINK, r=26, width=2, dur=0.7)
    s.twinkle(h["sky1"], t1, OPAL, count=18, z=2)
    return t0, t1


def storm(s):
    t = times(s, "storm")[0]
    t0, t1 = t - 0.5, t + 4.5
    s.show(art(s, "storm", 2), t0, t1, CX, Y(10), enter="top", exit="fade", z=24)
    drop = art(s, "drop")
    for i, b in enumerate(s.cues.beats_in(t0, t1 - 1.0)):
        for j in range(4):
            x = 3 + ((i * 7 + j * 9) % (s.W - 6))
            s.glide(drop, [(b + j * 0.12, x, Y(18)), (b + j * 0.12 + 1.0, x - 2, s.H + 2)], z=22)
    s.pic(art(s, "bolt", 2), t, t + 0.4, R - 3, Y(34), z=25)
    s.pic(art(s, "bolt", 2), t + 1.0, t + 1.3, L + 3, Y(36), z=25)
    s.ring(t, CX, Y(12), WHITE, r=30, width=3, dur=0.5)
    return t0, t1


def finale(s, h):
    c = s.cues
    t0 = (h["sunshine"] or h["sky2"]) - 0.3
    end = c.duration - 0.1
    s.glide(art(s, "sun", 2), [(t0, CX, Y(80)), (t0 + 2.0, CX, Y(22)), (h["sky2"], CX, Y(22))], z=22)
    vword(s, "OPALITE", h["sky2"], h["opal2"] + 2.0, CX, Y(4), WHITE, shade=PINK, stagger=0.06)
    amaz = times(s, "amazing", h["opal2"])
    t_tree = amaz[0] if amaz else end - 3
    big_opal(s, h["opal2"] + 2.0, t_tree, Y(30))
    s.show(art(s, "xtree_lit", 3), t_tree, end, CX, Y(50), enter="bottom", hits=c.beats_in(t_tree + 0.4, end), z=24)
    s.show(art(s, "star_s", 2), t_tree + 0.5, end, CX, Y(50) - 23, enter="top", z=26)
    s.twinkle(t_tree, end, (GOLD, WHITE, PINK, TEAL), count=20, z=2)
    return t0, end


def build(s):
    """Works on any tree size: columns follow s.W, rows scale with s.H."""
    global CX, L, R, SH
    CX, L, R, SH = s.W // 2, s.W // 4, s.W - s.W // 4, s.H
    ch = choruses(s)
    s.windows = [chorus_one(s, ch[0]), sunshine(s, ch[0]), chorus_two(s, ch[1]), storm(s), finale(s, ch[2])]
    for a, b in s.windows:
        print(f"  scene {a:6.2f} - {b:6.2f}")

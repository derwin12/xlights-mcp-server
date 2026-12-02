"""Pretty Baby - the window / Seeds / minis / column stories (one story per prop, each different; thin wrappers
pretty_window_cane.py, pretty_window_scale.py, pretty_seeds_pond.py, pretty_minis.py, pretty_columns.py run them).

  Window Frame-Upper-1 Matrix 13x27  the candy cane: a big red / white cane in a warm glow; it bounces on the
        chorus beats, a heart hangs on its crook on 'kiss', a gold star over it on 'stars'; verse 2 / bridge swap to
        a lipstick tube that rises on 'lipstick' and leaves a kiss; the outro ends with a bow and a twinkle
  Window Frame-Upper-3 Matrix 17x27  'lose my balance': a balance scale (his red pan, her pink pan) tips towards
        her on 'balance'; choruses: a night sky that fills with stars, a shooting star on 'stars', the moon; verse 2: a
        big light-brown eye that blinks on the bars; bridge: notes; outro: stars and shooting stars to the end
  Matrix Seeds 28x27 (prod 28x41)    the couple skating on a frozen pond between two candy-cane lampposts: they glide
        apart and together on the bars, hearts trail in the choruses, stars on 'stars', snow in verse 2
  Matrix-mini-left / right 25x24     him in the left window, her in the right, the wall between them: a heart flies
        across on each 'pretty', lips on 'kiss', both dance in 'keep dancing inside my head', notes cross in the
        bridge, and in the outro she walks over to his window and a gold star rises over both
  Matrix - ColL / ColR               the hook words: PRETTY / BABY, CRAZY, KISS / ME, WILD, STARS, ARMS, LA / DA
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from fastcar_columns import word_on  # noqa: E402
from pretty_common import (BLUE, CREAM, DEEP, GOLD, GREEN, NIGHT, PINK, RED, ROSE, SILVER, WHITE, art,  # noqa: E402
                           choruses, first, times, verses)

WARM = (40, 10, 4)


def words_in(s, a, b):
    return [t for _, t, _ in s.cues.words if a <= t < b]


# ------------------------------------------------------------------ window 1: the candy cane

def window_cane(s):
    c = s.cues
    end = c.duration - 0.2
    cx = s.W // 2
    ch = choruses(s)
    vs = verses(s)
    cane = art(s, "cane", 2)
    s.wash(0.4, end, WARM, z=0, fade_in=1.5, fade_out=1.5)
    for n, (a, b) in enumerate(vs):
        if n in (1, 2):                      # verse 2 / bridge: the lipstick tube
            tl = times(s, "lipstick", a, b)
            t0 = tl[0] - 2.0 if tl else a
            s.show(art(s, "cane", 2), a, max(a + 0.5, t0), cx, 14, enter="fade", enter_s=0.4, exit="fade",
                   exit_s=0.4, z=20)
            stick = art(s, "lipstick", 2)
            s.show(stick, max(a + 0.5, t0), b, cx, 17, enter="bottom", enter_s=0.6, exit="fade", exit_s=0.3,
                   hits=c.beats_in(t0 + 1, b)[::2], amp=1, z=20)
            for t in tl:
                s.show(art(s, "lips"), t, t + 2.0, cx, 4, enter="pop", enter_s=0.2, exit="fade", exit_s=0.5, z=24)
        else:
            s.show(cane, a, b, cx, 14, enter="fade", enter_s=0.6, exit="fade", exit_s=0.3, z=20)
            s.twinkle(a, b, (CREAM, WHITE), count=3, z=2)
    for h in ch:
        a, b = h["a"], h["z"]
        s.show(cane, a, b, cx, 14, enter="fade", enter_s=0.2, exit="fade", exit_s=0.2,
               hits=c.beats_in(a + 0.3, b)[::2], amp=1, z=20)
        s.show(art(s, "heart"), h["kiss"], h["stars"], 3, 5, enter="top", enter_s=0.3, exit="fade", exit_s=0.2, z=24)
        s.show(art(s, "star_s"), h["stars"], b, cx, 2, enter="pop", enter_s=0.2, exit="fade", exit_s=0.3, z=24)
        for t in h["pretty"]:
            s.ring(t, cx, 14, (RED, WHITE)[int(t) % 2], r=14, width=2, dur=0.5, z=12)
    a = vs[-1][0]
    s.show(art(s, "heart_p"), end - 12, end, cx, 6, enter="pop", enter_s=0.3, exit="fade", exit_s=1.5, z=24)
    s.twinkle(end - 12, end, (RED, WHITE, GOLD), count=6, z=3)
    s.windows = [(0.0, c.duration)]


# ------------------------------------------------------------------ window 3: balance / stars

def window_scale(s):
    c = s.cues
    end = c.duration - 0.2
    cx = s.W // 2
    ch = choruses(s)
    vs = verses(s)
    # verse 1: the balance scale tips her way on 'balance'
    a, b = vs[0]
    sc = art(s, "scale")
    tb = first(s, "balance", a, b, 14.0)
    s.show(sc, a + 1, tb, cx, 18, enter="fade", enter_s=1.0, z=20)
    s.glide(sc, [(tb, cx, 18), (tb + 0.3, cx, 19), (tb + 0.6, cx, 18), (tb + 0.9, cx, 19)], z=20)
    s.show(sc, tb + 0.9, b, cx, 19, enter=None, exit="fade", exit_s=0.4, hits=words_in(s, tb + 1, b - 0.5), amp=1,
           z=20)
    s.show(art(s, "heart"), tb, b, cx, 6, enter="pop", enter_s=0.3, exit="fade", exit_s=0.4,
           hits=words_in(s, 32.0, b - 0.4), amp=1, z=24)
    s.wash(a, b, (8, 4, 18), z=0, fade_in=1.0, fade_out=0.3)
    # choruses: the night sky
    for n, h in enumerate(ch):
        a, b = h["a"], h["z"]
        s.wash(a, b, NIGHT, z=0, fade_in=0.4, fade_out=0.4)
        s.show(art(s, "moon"), a, b, 4, 5, enter="fade", enter_s=0.6, exit="fade", exit_s=0.3, z=16)
        for k, t in enumerate(c.bars_in(a, b)):
            s.show(art(s, "star_s"), t, b, 3 + (k * 5) % 12, 3 + (k * 7) % 22, enter="pop", enter_s=0.15,
                   exit="fade", exit_s=0.3, z=18)
        t = h["stars"]
        s.glide(art(s, "star_s"), [(t, s.W + 2, 2), (t + 0.8, -2, 14)], z=24)
        s.twinkle(t, b, (WHITE, SILVER, (RED, GREEN, GOLD)[n]), count=6, z=2)
        if h["arms"]:
            s.show(art(s, "heart"), h["arms"], b, cx, 20, enter="pop", enter_s=0.2, exit="fade", exit_s=0.3, z=24)
    # verse 2 'your light brown eyes, what a view': her portrait in a gold heart locket, swaying on the bars;
    # 'perfect smile': a heart pops under it
    a, b = vs[1]
    s.wash(a, b, (14, 6, 4), z=0, fade_in=0.4, fade_out=0.4)
    s.show(art(s, "locket"), a, b, cx, 12, enter="top", enter_s=0.5, exit="fade", exit_s=0.3,
           hits=c.bars_in(a + 0.6, b - 0.4), amp=1, z=20)
    s.twinkle(a, b, (GOLD, CREAM), count=4, z=2)
    t = first(s, "smile", a, b)
    if t:
        s.show(art(s, "heart_p"), t, t + 3, cx, 22, enter="pop", enter_s=0.2, exit="fade", exit_s=0.3, z=24)
    # bridge: notes; outro: stars and shooting stars
    a, b = vs[2]
    s.wash(a, b, (20, 4, 10), z=0, fade_in=0.4, fade_out=0.4)
    for k, t in enumerate(x for w, x, _ in c.words if a <= x < b and w in ("la", "da")):
        s.glide(art(s, "note"), [(t, 4 + (k % 3) * 4, 28), (t + 1.6, 4 + (k % 3) * 4, -4)], z=24)
    a, b = vs[3]
    s.wash(a, end, NIGHT, z=0, fade_in=0.6, fade_out=1.5)
    s.twinkle(a, end, (WHITE, SILVER, CREAM), count=10, z=2)
    for k, t in enumerate(c.bars_in(a, end - 1)[::2]):
        s.glide(art(s, "star_s"), [(t, s.W + 2, 2 + (k * 5) % 10), (t + 0.8, -2, 10 + (k * 5) % 10)], z=24)
    s.windows = [(0.0, c.duration)]


# ------------------------------------------------------------------ Seeds: skating on the pond

def seeds_pond(s):
    c = s.cues
    end = c.duration - 0.2
    cx = s.W // 2
    H = s.H
    ch = choruses(s)
    vs = verses(s)
    gy = H - 6                     # feet on the ice

    def ice(d, im):
        d.rectangle([0, 0, s.W - 1, 5], fill=(150, 190, 255, 255))
        for x in range(1, s.W, 6):
            d.line([(x, 2), (x + 2, 2)], fill=(255, 255, 255, 255))
    s.pic(s.drawn(f"pond{s.W}", s.W, 6, ice), 0.6, end, cx, H - 3, fade_in=1.0, fade_out=1.5, z=4)
    s.wash(0.4, end, NIGHT, z=0, fade_in=1.0, fade_out=1.5)
    for x, fl in ((2, False), (s.W - 3, True)):        # candy-cane lampposts
        s.pic(art(s, "cane", flip=fl), 0.8, end, x, H - 12, fade_in=1.0, fade_out=1.5, z=10)
    s.twinkle(0.6, end, (WHITE, CREAM), count=4, z=2)
    he, she = art(s, "alex_s"), art(s, "girl_s")
    # skate: apart on odd bars, together on even ones (a glide path through every bar)
    bars = [0.8] + c.bars_in(1.0, end - 1.0) + [end - 0.3]
    ph, ps = [], []
    for k, t in enumerate(bars):
        together = k % 2 == 0
        off = 3 if together else 8
        sway = (-3, 3)[(k // 2) % 2]
        ph.append((t, cx - off + sway, gy))
        ps.append((t, cx + off + sway, gy + 1))
    s.glide(he, ph, z=20)
    s.glide(she, ps, z=20)
    for n, h in enumerate(ch):
        for k, t in enumerate(c.beats_in(h["a"], h["z"])[::2]):
            s.glide(art(s, "heart"), [(t, cx, gy - 6), (t + 1.6, cx + (-10, 10)[k % 2], -4)], z=24)
        t = h["stars"]
        for k in range(6):
            s.show(art(s, "star_s"), t + k * 0.15, h["z"], 4 + k * 4, 3 + (k * 3) % 6, enter="pop", enter_s=0.1,
                   exit="fade", exit_s=0.3, z=18)
    a, b = vs[1]
    s.snow(a, b, count=6, speed=6, z=3)
    ts = times(s, "stars", vs[3][0])
    top = ts[-1] if ts else end - 10
    s.show(art(s, "star"), top, end, cx, 5, enter="pop", enter_s=0.3, exit="fade", exit_s=1.5, z=24)
    s.windows = [(0.0, c.duration)]


# ------------------------------------------------------------------ minis: him | wall | her

def minis(s, L="Matrix-mini-left", R="Matrix-mini-right"):
    c = s.cues
    end = c.duration - 0.2
    ch = choruses(s)
    vs = verses(s)
    lx, ly = s.center(L)
    rx, ry = s.center(R)
    y = ly + 2
    for m in (L, R):
        s.on(m).wash(0.4, end, (10, 4, 16), z=0, fade_in=1.5, fade_out=1.5)
        s.on(m).twinkle(0.4, end, (CREAM, PINK), count=3, z=2)
    he, she = art(s, "alex"), art(s, "girl", flip=True)

    def across(key, t, x0, x1, dur=1.2, lift=9, z=25):
        s.glide(key, [(t, x0, y - 6), (t + dur / 2, (x0 + x1) / 2, y - 6 - lift), (t + dur, x1, y - 6)], z=z)

    # verses: both sway on the bars; verse 2 'keep dancing inside my head': they dance (hop) on every beat
    for n, (a, b) in enumerate(vs[:3]):
        beats = c.beats_in(a + 0.5, b - 0.5)
        hits = beats if n == 1 else beats[::4]
        s.show(he, a, b, lx, y, enter="fade", enter_s=0.4, exit="fade", exit_s=0.3, hits=hits, amp=1, z=20)
        s.show(she, a, b, rx, y + 1, enter="fade", enter_s=0.4, exit="fade", exit_s=0.3, hits=hits[1:], amp=1, z=20)
        for t in times(s, "lipstick", a, b):
            across(art(s, "lips"), t, rx - 4, lx + 3)
        if n == 2:                  # bridge: notes cross both ways on 'la' / 'da'
            for k, t in enumerate(x for w, x, _ in c.words if a <= x < b and w in ("la", "da")):
                across(art(s, "note"), t, *((lx + 5, rx - 5) if k % 2 == 0 else (rx - 5, lx + 5)), dur=1.0)
    # choruses: a heart across on each 'pretty', lips on 'kiss', stars over both on 'stars'
    for n, h in enumerate(ch):
        a, b = h["a"], h["z"]
        s.show(he, a, b, lx, y, enter="fade", enter_s=0.3, exit="fade", exit_s=0.3,
               hits=c.beats_in(a + 0.5, b - 0.5)[::2], amp=1, z=20)
        s.show(she, a, b, rx, y + 1, enter="fade", enter_s=0.3, exit="fade", exit_s=0.3,
               hits=c.beats_in(a + 0.8, b - 0.5)[::2], amp=1, z=20)
        for k, t in enumerate(h["pretty"]):
            across(art(s, ("heart", "heart_p")[k % 2]), t, *((lx + 5, rx - 5) if k % 2 == 0 else (rx - 5, lx + 5)))
        across(art(s, "lips"), h["kiss"], rx - 4, lx + 3)
        for m, cxm in ((L, lx), (R, rx)):
            for k in range(4):
                s.on(m).ring(h["stars"] + k * 0.2, s.on(m).W / 2, 4, (WHITE, GOLD, RED, GREEN)[k], r=12, width=1,
                             dur=0.6)
    # outro: she walks over into his window, a gold star rises over both
    a = vs[3][0]
    tw = a + 4
    s.show(he, a, end, lx, y, enter="fade", enter_s=0.4, exit="fade", exit_s=1.5, z=20)
    s.show(she, a, tw, rx, y + 1, enter="fade", enter_s=0.4, exit=None, z=20)
    s.glide(she, [(tw, rx, y + 1), (tw + 3, lx + 8, y + 1)], z=21)
    s.show(she, tw + 3, end, lx + 8, y + 1, enter=None, exit="fade", exit_s=1.5, z=21)
    ts = times(s, "stars", a)
    top = ts[-1] if ts else end - 10
    s.glide(art(s, "star"), [(top, (lx + rx) / 2, y + 10), (top + 1.5, (lx + rx) / 2, 4), (end, (lx + rx) / 2, 4)],
            z=26)
    for t in times(s, "arms", a, end):
        s.show(art(s, "heart"), t, t + 1.5, lx + 4, y - 12, enter="pop", enter_s=0.2, exit="fade", exit_s=0.3,
               z=26)
    s.windows = [(0.0, c.duration)]


# ------------------------------------------------------------------ columns: the hook words

def columns(s, L="Matrix - ColL", R="Matrix - ColR"):
    c = s.cues
    cl, cr = s.on(L), s.on(R)
    used = []

    def free(t0, t1):
        return all(t1 <= a or t0 >= b for a, b in used)

    for lw, rw, lt, rt, lc, ls, rc, rs in (("pretty", "baby", "PRETTY", "BABY", RED, DEEP, WHITE, RED),
                                           ("kiss", "me", "KISS", "ME", ROSE, DEEP, WHITE, ROSE)):
        for t in times(s, lw, exact=True):
            try:
                t2 = c.w(rw, t + 0.05)
            except KeyError:
                continue
            if t2 - t > 1.5:
                continue
            t1 = max(t + 1.4, t2 + 1.2)
            if not free(t, t1):
                continue
            used.append((t, t1))
            word_on(cl, s, lt, t, t1, lc, ls)
            word_on(cr, s, rt, t2, t1, rc, rs)
    for prefix, text, col, sh in (("crazy", "CRAZY", WHITE, GREEN), ("wild", "WILD", GOLD, DEEP),
                                  ("stars", "STARS", WHITE, BLUE), ("arms", "ARMS", PINK, DEEP),
                                  ("lipstick", "KISS", RED, (80, 0, 0)), ("balance", "BALANCE", WHITE, ROSE),
                                  ("dancing", "DANCE", GOLD, RED), ("weak", "WEAK", PINK, DEEP)):
        for t in times(s, prefix):
            t1 = t + 1.1
            if not free(t, t1):
                continue
            used.append((t, t1))
            for st in (cl, cr):
                word_on(st, s, text, t, t1, col, sh)
    la = [t for w, t, _ in c.words if w in ("la", "da")]
    for k, t in enumerate(la):
        t1 = t + 0.5
        if free(t, t1):
            used.append((t, t1))
            word_on((cl, cr)[k % 2], s, ("LA", "DA")[k % 2], t, t1, (GOLD, RED)[k % 2], DEEP)
    s.windows = [(0.0, c.duration)]

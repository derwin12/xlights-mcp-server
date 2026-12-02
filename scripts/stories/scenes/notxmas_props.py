"""Not Christmas Till Somebody Cries - window / Seeds / minis / columns / 2R stories (one story per prop, each different;
thin wrappers notxmas_window_candle.py, notxmas_window_stocking.py, notxmas_seeds_dinner.py, notxmas_minis.py,
notxmas_columns.py, notxmas_2r.py run them). Scenes key off single hook words.

  Window Frame-Upper-1 Matrix 13x27  a red candle in a warm glow; the flame jumps on the chorus beats and a blue tear
        runs down the candle on each 'cries'; snow in the choruses
  Window Frame-Upper-3 Matrix 17x27  the stocking on the mantel; it bounces on the beats, a gift pops out on each
        chorus's first 'christmas', a snowman in the bridge, snow and a star in the outro
  Matrix Seeds 28x27 (prod 28x41)    the family dinner: grandma, Carly and the uncle behind the table; a tear over
        somebody on each 'cries', Santa joins on 'santa', they sway in the choruses
  Matrix-mini-left / right 25x24     Carly in the left window, the family / Santa in the right; tears fly across the
        wall on 'cries', a gift on 'presents', snow in both in the outro
  Matrix - ColL / ColR               the hook words CHRISTMAS, CRIES, SOMEBODY, TEARS, SANTA
  Matrix - 2R 48x32                  the video: the snow globe opening with Carly inside, the red damask dining room
        with the tree, CHRISTMAS / tears in the choruses, the pink snow globe in the bridge, the globe finale
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from fastcar_columns import word_on  # noqa: E402
from notxmas_common import (BRIDGE, CHORUS, CREAM, DEEP, GOLD, GREEN, ICE, NIGHT, OUTRO, PINK, RED, SILVER,  # noqa: E402
                            TEAR, WHITE, art, first, globe, table, times)

WARM = (40, 10, 4)


def parts(s):
    end = s.cues.duration - 0.2
    (c1a, c1z), (c2a, c2z), (c3a, c3z) = CHORUS
    return [("intro", 0.4, 16.5), ("verse1", 16.5, c1a), ("chorus1", c1a, c1z), ("verse2", c1z, c2a),
            ("chorus2", c2a, c2z), ("bridge", BRIDGE[0], BRIDGE[1]), ("verse3", BRIDGE[1], c3a),
            ("chorus3", c3a, c3z), ("outro", OUTRO[0], end)]


def loud(name):
    return name.startswith("chorus") or name == "outro"


# ------------------------------------------------------------------ window 1: the candle

def window_candle(s):
    c = s.cues
    end = c.duration - 0.2
    cx = s.W // 2
    s.wash(0.4, end, WARM, z=0, fade_in=1.5, fade_out=1.5)
    candle = art(s, "candle", 2)
    s.show(candle, 0.6, end, cx, s.H - 8, enter="fade", enter_s=1.0, exit="fade", exit_s=1.5, z=18)
    for name, a, b in parts(s):
        beats = c.beats_in(a, b) if loud(name) else c.bars_in(a, b)
        for t in beats:
            s.ring(t, cx, s.H - 15, (255, 170, 40), r=6, width=2, dur=0.35, z=16)
        if loud(name):
            s.snow(a, b, count=3, speed=6, z=3)
    for t in times(s, "cries"):
        s.glide(art(s, "tear_s"), [(t, cx + 2, s.H - 13), (t + 1.2, cx + 2, s.H - 3)], z=24)
    s.windows = [(0.0, c.duration)]


# ------------------------------------------------------------------ window 3: the stocking

def window_stocking(s):
    c = s.cues
    end = c.duration - 0.2
    cx = s.W // 2
    st = art(s, "stocking", 2)
    for name, a, b in parts(s):
        s.wash(a, b, (30, 6, 4) if name != "bridge" else (8, 10, 30), z=0, fade_in=0.4, fade_out=0.4)
        if name == "bridge":
            s.show(art(s, "snowman"), a, b, cx, s.H - 7, enter="bottom", enter_s=0.5, exit="fade", exit_s=0.4, z=20)
            s.snow(a, b, count=5, speed=6, z=3)
            continue
        hits = c.beats_in(a + 0.2, b)[::2] if loud(name) else c.bars_in(a, b)
        s.show(st, a, b, cx, 15, enter="fade", enter_s=0.4, exit="fade", exit_s=0.3, hits=hits, amp=1, z=20)
        d = s.drawn(f"nx_mantel{s.W}", s.W, 2, lambda dr, im: dr.rectangle([0, 0, s.W - 1, 1], fill=(110, 70, 40, 255)))
        s.pic(d, a, b, cx, 4, fade_in=0.3, fade_out=0.3, z=10)
        if loud(name):
            tx = first(s, "christmas", a, b)
            if tx:
                s.glide(art(s, "gift"), [(tx, cx, 12), (tx + 0.6, cx + 2, 1), (tx + 2.5, cx + 2, 1)], z=24)
    s.snow(OUTRO[0], end, count=6, speed=6, z=3)
    s.show(art(s, "star"), end - 8, end, cx, 4, enter="pop", enter_s=0.3, exit="fade", exit_s=1.5, z=26)
    s.windows = [(0.0, c.duration)]


# ------------------------------------------------------------------ Seeds: the family dinner

def seeds_dinner(s):
    c = s.cues
    end = c.duration - 0.2
    cx, H = s.W // 2, s.H
    ty = H - 6
    s.wash(0.4, end, (34, 4, 6), z=0, fade_in=1.0, fade_out=1.5)       # red damask room

    def damask(d, im):
        for y in range(0, im.height, 4):
            for x in range((y // 4) % 2 * 2, im.width, 4):
                d.point((x, y), fill=(120, 0, 18, 255))
    s.pic(s.drawn(f"nx_damask{s.W}x{H}", s.W, H, damask), 0.4, end, cx, H / 2, fade_in=1.0, fade_out=1.5, z=1)
    s.pic(table(s, s.W - 2), 0.6, end, cx, ty, fade_in=1.0, fade_out=1.5, z=22)
    folks = [("grandma", cx - 9), ("carly", cx), ("uncle", cx + 9)]
    for name, a, b in parts(s):
        hits = c.beats_in(a + 0.2, b)[::2] if loud(name) else c.bars_in(a, b)
        for k, (who, x) in enumerate(folks):
            s.show(art(s, who), a, b, x, ty - 10, enter="fade", enter_s=0.3, exit="fade", exit_s=0.3,
                   hits=hits[k % 2::2], amp=1, z=20)
        if loud(name):
            s.twinkle(a, b, (GOLD, CREAM), count=4, z=3)
    for n, t in enumerate(times(s, "cries")):
        x = folks[n % 3][1]
        s.glide(art(s, "tear_s"), [(t, x + 1, ty - 18), (t + 1.0, x + 1, ty - 6)], z=26)
    ts = first(s, "santa", 0, end)
    if ts:
        s.glide(art(s, "santa"), [(ts, s.W + 6, ty - 11), (ts + 1.5, cx + 14, ty - 11), (ts + 4.0, cx + 14, ty - 11)],
                z=21)
    s.windows = [(0.0, c.duration)]


# ------------------------------------------------------------------ minis: Carly | wall | the family

def minis(s, L="Matrix-mini-left", R="Matrix-mini-right"):
    c = s.cues
    end = c.duration - 0.2
    lx, ly = s.center(L)
    rx, ry = s.center(R)
    y = ly + 3
    for m in (L, R):
        s.on(m).wash(0.4, end, (24, 4, 6), z=0, fade_in=1.5, fade_out=1.5)
    carly, uncle, grandma = art(s, "carly"), art(s, "uncle", flip=True), art(s, "grandma", flip=True)

    def across(key, t, x0, x1, dur=1.2, lift=8, z=25):
        s.glide(key, [(t, x0, y - 6), (t + dur / 2, (x0 + x1) / 2, y - 6 - lift), (t + dur, x1, y - 6)], z=z)

    for name, a, b in parts(s):
        hits = c.beats_in(a + 0.3, b - 0.3)[::2] if loud(name) else c.bars_in(a, b)
        s.show(carly, a, b, lx, y, enter="fade", enter_s=0.4, exit="fade", exit_s=0.3, hits=hits, amp=1, z=20)
        s.show(uncle, a, b, rx - 4, y, enter="fade", enter_s=0.4, exit="fade", exit_s=0.3, hits=hits[1:], amp=1, z=20)
        s.show(grandma, a, b, rx + 5, y + 1, enter="fade", enter_s=0.4, exit="fade", exit_s=0.3, z=19)
        if loud(name):
            for m in (L, R):
                s.on(m).snow(a, b, count=3, speed=6, z=3)
    for k, t in enumerate(times(s, "cries")):
        across(art(s, "tear"), t, *((rx - 4, lx + 3) if k % 2 == 0 else (lx + 3, rx - 4)))
    for t in times(s, "presents"):
        across(art(s, "gift"), t, rx - 4, lx + 3, dur=1.6)
    for t in times(s, "santa"):
        s.glide(art(s, "santa"), [(t, rx + 16, y), (t + 3.0, lx - 16, y)], z=26)
    s.windows = [(0.0, c.duration)]


# ------------------------------------------------------------------ columns: the hook words

def columns(s, L="Matrix - ColL", R="Matrix - ColR"):
    c = s.cues
    cl, cr = s.on(L), s.on(R)
    used = []

    def free(t0, t1):
        return all(t1 <= a or t0 >= b for a, b in used)

    for prefix, text, col, sh in (("cries", "CRIES", ICE, (20, 50, 140)), ("tears", "TEARS", ICE, (20, 50, 140)),
                                  ("santa", "SANTA", RED, WHITE), ("presents", "GIFTS", GOLD, DEEP),
                                  ("somebody", "SOMEBODY", PINK, DEEP), ("christmas", "CHRISTMAS", WHITE, RED)):
        for t in times(s, prefix):
            t1 = t + 1.3
            if not free(t, t1):
                continue
            used.append((t, t1))
            for st in (cl, cr):
                word_on(st, s, text, t, t1, col, sh)
    s.windows = [(0.0, c.duration)]


# ------------------------------------------------------------------ 2R: the video

def m2r(s):
    c = s.cues
    end = c.duration - 0.1
    cx = s.W // 2

    def globe_scene(a, b, snow=WHITE, big=True):
        s.wash(a, b, (6, 10, 30), z=0, fade_in=0.6, fade_out=0.4)
        g = globe(s, 26 if big else 22)
        gy = s.H // 2 - 1
        shakes = sorted(times(s, "cries", a, b) + times(s, "christmas", a, b))
        pts = [(a, cx, gy)]
        for t in shakes:
            pts += [(t, cx, gy), (t + 0.1, cx - 2, gy), (t + 0.2, cx + 2, gy), (t + 0.3, cx, gy)]
        s.glide(g, pts + [(b, cx, gy)], z=20)
        s.show(art(s, "carly"), a + 0.4, b, cx, gy - 1, enter="fade", enter_s=0.6, exit="fade", exit_s=0.4,
               hits=c.bars_in(a + 0.8, b), amp=1, z=22)
        s.twinkle(a, b, (snow, WHITE, SILVER), count=14, z=24)
        s.snow(a, b, count=6, speed=6, z=3)
        for t in times(s, "cries", a, b):
            s.glide(art(s, "tear"), [(t, cx + 12, 2), (t + 1.2, cx + 12, s.H - 6)], z=26)

    def dining(a, b):
        s.wash(a, b, (40, 4, 8), z=0, fade_in=0.4, fade_out=0.4)
        s.show(art(s, "tree", 2), a, b, 8, s.H - 9, enter="fade", enter_s=0.5, exit="fade", exit_s=0.3, z=12)
        s.pic(table(s, 30), a, b, 31, s.H - 5, fade_in=0.4, fade_out=0.3, z=18)
        for k, (who, x) in enumerate((("grandma", 22), ("carly", 31), ("uncle", 40))):
            s.show(art(s, who), a + 0.2 * k, b, x, s.H - 15, enter="fade", enter_s=0.4, exit="fade", exit_s=0.3,
                   hits=c.bars_in(a + 0.6, b)[k % 2::2], amp=1, z=16)
        for n, t in enumerate(times(s, "cries", a, b) + times(s, "somebody", a, b)):
            x = (22, 31, 40)[n % 3]
            s.glide(art(s, "tear_s"), [(t, x + 1, s.H - 25), (t + 1.0, x + 1, s.H - 12)], z=24)
        for t in times(s, "presents", a, b):
            s.glide(art(s, "gift"), [(t, -6, s.H - 6), (t + 1.2, 12, s.H - 6), (b, 12, s.H - 6)], z=19)
        for t in times(s, "santa", a, b):
            s.glide(art(s, "santa"), [(t, s.W + 6, s.H - 10), (t + 1.5, s.W - 6, s.H - 10), (b, s.W - 6, s.H - 10)],
                    z=20)

    def chorus(n, a, b):
        col = (WHITE, RED, PINK)[n]
        s.wash(a, b, (4, 8, 24), z=0, fade_in=0.3, fade_out=0.3)
        s.snow(a, b, count=8, speed=10, z=3)
        for t in times(s, "christmas", a, b):
            s.show(s.word("CHRISTMAS", col, font=5, shade=(40, 60, 140)), t, t + 1.4, cx, 6, enter="top",
                   enter_s=0.25, exit="fade", exit_s=0.2, z=24)
        for k, t in enumerate(times(s, "cries", a, b)):
            s.glide(art(s, "tear", 2), [(t, cx + (-10, 10)[k % 2], 4), (t + 1.4, cx + (-10, 10)[k % 2], s.H + 6)],
                    z=26)
        t = first(s, "tears", a, b)
        if t:
            for m in range(10):
                x = 3 + (m * 9) % 42
                s.glide(art(s, "tear_s"), [(t + m * 0.1, x, -3), (t + 1.3 + m * 0.1, x, s.H + 3)], z=25)
        s.show(art(s, "santa"), a + 0.5, b, s.W - 7, s.H - 9, enter="right", enter_s=0.5, exit="fade", exit_s=0.3,
               hits=c.beats_in(a + 1, b)[::4], amp=1, z=20) if n == 1 else None

    (c1a, c1z), (c2a, c2z), (c3a, c3z) = CHORUS
    globe_scene(0.4, 16.5)
    dining(16.5, c1a)
    chorus(0, c1a, c1z)
    dining(c1z, c2a)
    chorus(1, c2a, c2z)
    globe_scene(BRIDGE[0], BRIDGE[1], snow=PINK, big=False)
    dining(BRIDGE[1], c3a)
    chorus(2, c3a, c3z)
    globe_scene(OUTRO[0], end, snow=PINK)
    s.show(art(s, "star"), end - 8, end, cx, 4, enter="pop", enter_s=0.3, exit="fade", exit_s=1.5, z=30)
    s.windows = [(0.0, c.duration)]

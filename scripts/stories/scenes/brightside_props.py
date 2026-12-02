"""Mr. Brightside - the window / Seeds / minis / column stories (one story per prop, each different; thin wrappers
brightside_window_cage.py, brightside_window_bell.py, brightside_seeds_stage.py, brightside_minis.py,
brightside_columns.py run them). Scenes key off single hook words.

  Window Frame-Upper-1 Matrix 13x27  the cardinal in its gold cage on red velvet; it gets out on 'cage' and perches
        on top, hops on the chorus beats, notes on the guitar breaks; verse 2 it goes back in; the outro it flies away
  Window Frame-Upper-3 Matrix 17x27  a gold bell that swings on the bars and rings on 'calling' / 'destiny';
        verses at night with the moon on 'asleep'; a firework over the bell on each 'never'
  Matrix Seeds 28x27 (prod 28x41)    the theatre stage: red curtains, gold-glitter backdrop, she dances centre
        stage in mint; the curtains close on the pre-choruses and open on 'jealousy', gold rings on 'eyes'; a bow and the curtain at the end
  Matrix-mini-left / right 25x24     him in the left window; her and the rival in the right; the taxi drives from
        her window into his on 'cab', lips cross on 'kiss', green hearts on 'jealousy', a sun rises over both on
        'brightside'; the outro: him alone, fireworks over both
  Matrix - ColL / ColR               the hook words: JEALOUSY, DESTINY, MR / BRIGHTSIDE, NEVER, KISS, CAGE, CAB
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from fastcar_columns import word_on  # noqa: E402
from brightside_common import (BLUE, CHORUS, CREAM, DEEP, GOLD, GREEN, MINT, NIGHT, OUTRO, RED, SILVER,  # noqa: E402
                               VELVET, WHITE, art, curtain, first, times)

GLITTER = (GOLD, CREAM, (255, 150, 20))


def words_in(s, a, b):
    return [t for _, t, _ in s.cues.words if a <= t < b]


def parts(s):
    """(name, a, b) for the song parts used by the prop stories."""
    end = s.cues.duration - 0.2
    (c1a, c1z), (c2a, c2z) = CHORUS
    return [("intro", 0.4, 9.8), ("verse1", 9.8, 35.6), ("pre1", 35.6, c1a), ("chorus1", c1a, c1z),
            ("break1", c1z, 101.3), ("verse2", 101.3, 126.1), ("pre2", 126.1, c2a), ("chorus2", c2a, c2z),
            ("break2", c2z, OUTRO[0]), ("outro", OUTRO[0], OUTRO[1]), ("end", OUTRO[1], end)]


# ------------------------------------------------------------------ window 1: the cardinal and its cage

def window_cage(s):
    c = s.cues
    end = c.duration - 0.2
    cx = s.W // 2
    cage, bird, up = art(s, "cage"), art(s, "bird"), art(s, "bird_up")
    cy, inside, perch = s.H - 7, s.H - 6, s.H - 16
    s.wash(0.4, end, (40, 0, 6), z=0, fade_in=1.5, fade_out=1.5)
    s.twinkle(0.4, end, GLITTER, count=3, z=2)
    s.show(cage, 0.4, end, cx, cy, enter="fade", enter_s=1.0, exit="fade", exit_s=1.5, z=18)
    t1 = first(s, "cage", 9.8, 30, 11.3)
    t2 = first(s, "cage", 101, 120, 102.5)
    s.show(bird, 0.8, t1, cx, inside, enter="fade", enter_s=0.6, exit=None, z=20)
    s.glide(up, [(t1, cx, inside), (t1 + 0.5, cx + 3, inside - 8), (t1 + 1.0, cx, perch)], z=22)
    nv = times(s, "never")
    t_away = nv[-1] if nv else end - 6
    for p0, p1 in ((t1 + 1.0, t2), (t2 + 2.6, t_away)):         # perched on top of the cage
        for name, a, b in parts(s):
            a0, b0 = max(a, p0), min(b, p1)
            if b0 - a0 < 0.3:
                continue
            loud = name.startswith(("chorus", "break"))
            hits = c.beats_in(a0 + 0.2, b0)[::2] if loud else c.bars_in(a0, b0)
            s.show(bird, a0, b0, cx, perch, enter=None, exit=None, hits=hits, amp=1, z=22)
            if name.startswith("break"):
                for k, t in enumerate(c.bars_in(a0, b0)):
                    s.glide(art(s, "note"), [(t, cx + 3, perch - 2), (t + 1.4, cx + (5, -5)[k % 2], -4)], z=24)
            for t in times(s, "jealous", a0, b0):
                s.ring(t, cx, perch, GREEN, r=12, width=2, dur=0.5, z=16)
    # verse 2: back into the cage on 'cage'
    s.glide(up, [(t2, cx, perch), (t2 + 0.6, cx - 3, inside - 6), (t2 + 1.2, cx, inside)], z=22)
    s.show(bird, t2 + 1.2, t2 + 2.0, cx, inside, enter=None, exit=None, z=20)
    s.glide(up, [(t2 + 2.0, cx, inside), (t2 + 2.6, cx, perch)], z=22)
    # the outro: it flies away on the last 'never'
    s.glide(up, [(t_away, cx, perch), (t_away + 1.0, cx + 4, 8), (t_away + 2.0, s.W + 6, -6)], z=22)
    s.windows = [(0.0, c.duration)]


# ------------------------------------------------------------------ window 3: the bell

def window_bell(s):
    c = s.cues
    end = c.duration - 0.2
    cx = s.W // 2
    bell = art(s, "bell")
    by = 15
    for name, a, b in parts(s):
        night = name in ("verse1", "verse2", "outro", "end")
        s.wash(a, b, NIGHT if night else (34, 18, 0), z=0, fade_in=0.4, fade_out=0.4)
        if night:
            s.twinkle(a, b, (WHITE, SILVER), count=4, z=2)
        else:
            s.twinkle(a, b, GLITTER, count=4, z=2)
        # the bell swings on the bars (beats in the loud parts)
        ts = c.beats_in(a, b) if name.startswith(("chorus", "break")) else c.bars_in(a, b)
        pts = [(a, cx, by)] + [(t, cx + ((k % 2) * 2 - 1), by) for k, t in enumerate(ts)] + [(b, cx, by)]
        s.glide(bell, pts, z=20)
    for t in times(s, "asleep"):
        s.show(art(s, "moon"), t, t + 5, 4, 5, enter="fade", enter_s=0.6, exit="fade", exit_s=0.5, z=16)
    for t in times(s, "calling") + times(s, "destiny"):
        for k in range(3):
            s.ring(t + k * 0.15, cx, by + 2, (GOLD, WHITE)[k % 2], r=10 + 3 * k, width=1, dur=0.5, z=22)
    for t in times(s, "brightside"):
        s.show(art(s, "sun"), t, t + 3.5, cx, 7, enter="bottom", enter_s=0.4, exit="fade", exit_s=0.6, z=24)
    for k, t in enumerate(times(s, "never")):
        col = ((RED, GOLD), (GREEN, WHITE), (GOLD, RED), (MINT, WHITE))[k % 4]
        x = (4, 12, 6, 11)[k % 4]
        s.glide(art(s, "star_s"), [(t - 0.5, x, s.H), (t, x, 5)], z=24)
        for j in range(3):
            s.ring(t + j * 0.12, x, 5, col[j % 2], r=6 + 2 * j, width=1, dur=0.6, z=24)
    s.windows = [(0.0, c.duration)]


# ------------------------------------------------------------------ Seeds: the theatre stage

def seeds_stage(s):
    c = s.cues
    end = c.duration - 0.2
    cx, H = s.W // 2, s.H
    fy = H - 3                                      # her feet on the stage
    s.wash(0.4, end, (30, 12, 0), z=0, fade_in=1.0, fade_out=1.5)
    s.twinkle(0.4, end, GLITTER, count=10, z=2)     # the gold-glitter backdrop

    def boards(d, im):
        d.rectangle([0, 0, s.W - 1, 1], fill=(120, 70, 30, 255))
        d.line([(0, 0), (s.W - 1, 0)], fill=(255, 200, 30, 255))
    s.pic(s.drawn(f"mb_boards{s.W}", s.W, 2, boards), 0.6, end, cx, H - 1, fade_in=1.0, fade_out=1.5, z=6)
    her = art(s, "her")
    hw = s.W // 2 + 1
    L, R = curtain(s, hw, H, "L"), curtain(s, hw, H, "R")
    shut_l, shut_r, open_l, open_r = hw / 2 - 0.5, s.W - hw / 2 + 0.5, -hw / 2 + 3, s.W + hw / 2 - 3

    def move(t0, t1, opening):
        a, b = (shut_l, open_l) if opening else (open_l, shut_l)
        cc, d = (shut_r, open_r) if opening else (open_r, shut_r)
        s.glide(L, [(t0, a, H / 2), (t1, b, H / 2)], z=30)
        s.glide(R, [(t0, cc, H / 2), (t1, d, H / 2)], z=30)

    def hold(t0, t1, shut):
        if t1 - t0 < 0.2:
            return
        s.show(L, t0, t1, shut_l if shut else open_l, H / 2, enter=None, exit=None, z=30)
        s.show(R, t0, t1, shut_r if shut else open_r, H / 2, enter=None, exit=None, z=30)

    # curtains: open in the intro, close through each pre-chorus, open on 'eyes', close at the end
    eyes = times(s, "eyes")
    (c1a, _), (c2a, _) = CHORUS
    e1 = eyes[0] if eyes else c1a + 19
    e2 = eyes[1] if len(eyes) > 1 else c2a + 19
    move(0.6, 3.6, True)
    hold(3.6, 44.0, False)
    move(44.0, 47.0, False)
    hold(47.0, c1a, True)
    move(c1a, c1a + 1.2, True)               # open on 'jealousy'
    hold(c1a + 1.2, 134.0, False)
    move(134.0, 137.0, False)
    hold(137.0, c2a, True)
    move(c2a, c2a + 1.2, True)
    hold(c2a + 1.2, OUTRO[1] + 1, False)
    for t in (e1, e2):                       # 'eyes': gold rings round her
        for j in range(3):
            s.ring(t + j * 0.2, cx, fy - 8, (GOLD, WHITE)[j % 2], r=14, width=1, dur=0.6, z=24)
    move(OUTRO[1] + 1, OUTRO[1] + 5, False)
    hold(OUTRO[1] + 5, end, True)
    # she dances centre stage: sways on the bars in the verses, on the beats in the loud parts
    for name, a, b in parts(s):
        if name in ("intro", "end"):
            continue
        loud = name.startswith(("chorus", "break")) or name == "outro"
        pts = [(a, cx, fy - 7)] + [(t, cx + ((k % 2) * 4 - 2) * (2 if loud else 1), fy - 7)
                                   for k, t in enumerate(c.bars_in(a, b))] + [(b, cx, fy - 7)]
        s.glide(her, pts, z=20)
    for t in times(s, "jealous"):
        s.wash(t, t + 2.0, (0, 80, 20), z=4, fade_in=0.2, fade_out=0.8)
    for t in times(s, "brightside"):
        for j, col in enumerate((GOLD, WHITE, GOLD)):
            s.ring(t + j * 0.15, cx, fy - 8, col, r=20, width=2, dur=0.7, z=24)
    # the bow at the end, before the curtain
    s.glide(her, [(OUTRO[1], cx, fy - 7), (OUTRO[1] + 0.6, cx, fy - 5), (OUTRO[1] + 1.2, cx, fy - 7)], z=20)
    s.windows = [(0.0, c.duration)]


# ------------------------------------------------------------------ minis: him | wall | her and the rival

def minis(s, L="Matrix-mini-left", R="Matrix-mini-right"):
    c = s.cues
    end = c.duration - 0.2
    lx, ly = s.center(L)
    rx, ry = s.center(R)
    y = ly + 3
    for m in (L, R):
        s.on(m).wash(0.4, end, (20, 2, 6), z=0, fade_in=1.5, fade_out=1.5)
        s.on(m).twinkle(0.4, end, GLITTER, count=3, z=2)
    him, her, rival = art(s, "him"), art(s, "her", flip=True), art(s, "rival")

    def across(key, t, x0, x1, dur=1.2, lift=8, z=25):
        s.glide(key, [(t, x0, y - 6), (t + dur / 2, (x0 + x1) / 2, y - 6 - lift), (t + dur, x1, y - 6)], z=z)

    for name, a, b in parts(s):
        if name == "end":
            continue
        loud = name.startswith(("chorus", "break"))
        beats = c.beats_in(a + 0.3, b - 0.3)
        hits = beats[::2] if loud else c.bars_in(a, b)
        s.show(him, a, b, lx, y, enter="fade", enter_s=0.4, exit="fade", exit_s=0.3, hits=hits, amp=1, z=20)
        if name != "outro":
            s.show(her, a, b, rx - 3, y, enter="fade", enter_s=0.4, exit="fade", exit_s=0.3, hits=hits[1:], amp=1,
                   z=20)
            if name in ("verse1", "verse2", "chorus1", "chorus2"):
                s.show(rival, a, b, rx + 5, y, enter="right", enter_s=0.6, exit="fade", exit_s=0.3, z=19)
    for t in times(s, "kiss"):
        across(art(s, "lips"), t, rx - 4, lx + 4)
    for t in times(s, "cab"):
        cab = art(s, "cab")
        s.glide(cab, [(t - 0.2, rx + 14, ry + 7), (t + 2.6, lx - 14, ly + 7)], z=26)
    for k, t in enumerate(times(s, "jealous") + times(s, "sick")):
        across(art(s, "heart_g"), t, *((lx + 5, rx - 5) if k % 2 == 0 else (rx - 5, lx + 5)))
    for t in times(s, "brightside"):
        s.glide(art(s, "sun"), [(t, (lx + rx) / 2, y + 14), (t + 1.2, (lx + rx) / 2, ly - 4),
                                (t + 4.0, (lx + rx) / 2, ly - 4)], z=27)
    for k, t in enumerate(times(s, "never")):
        for m, mx in ((L, lx), (R, rx)):
            for j in range(3):
                s.on(m).ring(t + j * 0.12, s.on(m).W / 2 + (-4, 4)[k % 2], 5,
                             ((RED, GOLD), (GREEN, WHITE), (GOLD, RED), (MINT, WHITE))[k % 4][j % 2], r=8 + 3 * j,
                             width=1, dur=0.6)
    s.windows = [(0.0, c.duration)]


# ------------------------------------------------------------------ columns: the hook words

def columns(s, L="Matrix - ColL", R="Matrix - ColR"):
    c = s.cues
    cl, cr = s.on(L), s.on(R)
    used = []

    def free(t0, t1):
        return all(t1 <= a or t0 >= b for a, b in used)

    for t in times(s, "brightside"):            # MR / BRIGHTSIDE across the pair
        t1 = t + 2.4
        if free(t - 0.6, t1):
            used.append((t - 0.6, t1))
            word_on(cl, s, "MR", t - 0.6, t1, GOLD, DEEP)
            word_on(cr, s, "BRIGHT", t, t1, WHITE, (140, 90, 0))
    for prefix, text, col, sh in (("jealous", "JEALOUSY", GREEN, (0, 60, 20)), ("destiny", "DESTINY", GOLD, DEEP),
                                  ("never", "NEVER", WHITE, RED), ("kiss", "KISS", RED, DEEP),
                                  ("cage", "CAGE", GOLD, DEEP), ("cab", "CAB", GOLD, (90, 60, 0)),
                                  ("price", "PRICE", GOLD, DEEP), ("sea", "SEA", BLUE, (0, 0, 80))):
        for t in times(s, prefix):
            t1 = t + 1.4
            if not free(t, t1):
                continue
            used.append((t, t1))
            for st in (cl, cr):
                word_on(st, s, text, t, t1, col, sh)
    s.windows = [(0.0, c.duration)]

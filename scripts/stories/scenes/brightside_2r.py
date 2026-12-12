"""Mr. Brightside - Matrix - 2R (48x32) story, echoing the video section by section (the singing face is on 1L).

    python matrix_scenes.py stories/scenes/brightside_2r.py F:/ShowFolderQA/The-Killers-Mr-Brightside.xsq \
        --model "Matrix - 2R" --size 48x32 --out ...

  intro      the curtains part on the gold-glitter stage
  verse 1    the theatre box: her (white curls, mint dress) and the rival in red seats, him watching from the side;
             'kiss' a heart pops between them and he goes green
  pre 1      a spotlight on him, the curtains close
  chorus 1   JEALOUSY in green, 'sea' the halo sinks into waves, 'destiny' bells, 'brightside' the sun with rays
  break 1    the dancers: she twirls in the glitter, gold rings on the beats
  verse 2    a night city, the moon on 'asleep', the taxi drives through on 'cab', green rings on 'sick'
  pre 2      the curtain drops from the top
  chorus 2   the green heart cracks, coins on 'price', bells, the sun
  break 2    the band on the glitter stage: him in the gold waistcoat hopping, notes flying
  outro      fireworks over the city on each 'never' (the video's rooftop scene)
  end        the curtains close, a gold star
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from brightside_common import (BLUE, CHORUS, CREAM, GOLD, GREEN, MINT, NIGHT, OUTRO, RED, SILVER,  # noqa: E402
                               WHITE, art, curtain, first, times)
from brightside_tree import skyline  # noqa: E402

PREFIX = "mb_2r"
GLITTER = (GOLD, CREAM, (255, 150, 20))


def curtains(s, t0, t1, opening, z=30):
    hw = s.W // 2 + 1
    L, R = curtain(s, hw, s.H, "L"), curtain(s, hw, s.H, "R")
    lin, lout, rin, rout = hw / 2 - 0.5, -hw / 2 - 1, s.W - hw / 2 + 0.5, s.W + hw / 2 + 1
    a, b = (lin, lout) if opening else (lout, lin)
    c, d = (rin, rout) if opening else (rout, rin)
    s.glide(L, [(t0, a, s.H / 2), (t1, b, s.H / 2)], z=z)
    s.glide(R, [(t0, c, s.H / 2), (t1, d, s.H / 2)], z=z)
    if not opening:
        return lambda t2, fade=0.4: (
            s.show(L, t1, t2, lin, s.H / 2, enter=None, exit="fade", exit_s=fade, z=z),
            s.show(R, t1, t2, rin, s.H / 2, enter=None, exit="fade", exit_s=fade, z=z))


def seats(s, name):
    def draw(d, im):
        for x0 in range(0, im.width, 8):
            d.rectangle([x0 + 1, 2, x0 + 6, im.height - 1], fill=(150, 0, 20, 255))
            d.rectangle([x0 + 1, 0, x0 + 6, 1], fill=(200, 20, 40, 255))
    return s.drawn(f"mb_seats{name}", 32, 6, draw)


def intro(s, a, b):
    s.wash(a, b, (30, 12, 0), z=0, fade_in=0.6, fade_out=0.4)
    s.twinkle(a, b, GLITTER, count=20, z=2)
    curtains(s, a + 0.4, a + 4.0, opening=True)


def theatre_box(s, a, b):
    c = s.cues
    s.wash(a, b, (24, 4, 4), z=0, fade_in=0.4, fade_out=0.4)
    s.twinkle(a, b, GLITTER, count=6, z=2)
    s.pic(seats(s, "a"), a, b, 16, s.H - 3, fade_in=0.4, fade_out=0.4, z=8)
    s.show(art(s, "her"), a + 0.3, b, 18, s.H - 12, enter="fade", enter_s=0.5, exit="fade", exit_s=0.3, z=12)
    s.show(art(s, "rival"), a + 0.6, b, 8, s.H - 12, enter="fade", enter_s=0.5, exit="fade", exit_s=0.3, z=12)
    him = art(s, "him", flip=True)
    s.show(him, a + 1.0, b, 42, s.H - 9, enter="right", enter_s=0.6, exit="fade", exit_s=0.3,
           hits=c.bars_in(a + 1.6, b), amp=1, z=14)
    for t in times(s, "kiss", a, b):
        s.show(art(s, "heart"), t, t + 1.4, 13, s.H - 22, enter="pop", enter_s=0.2, exit="fade", exit_s=0.3, z=20)
        s.ring(t, 42, s.H - 14, GREEN, r=10, width=2, dur=0.5, z=16)


def spotlight_close(s, a, b, drop=False):
    c = s.cues
    s.wash(a, b, (6, 0, 2), z=0, fade_in=0.3, fade_out=0.3)
    him = art(s, "him")
    s.show(him, a, b, 24, s.H - 9, enter="fade", enter_s=0.4, exit="fade", exit_s=0.3,
           hits=c.beats_in(a, b)[::2], amp=1, z=14)
    for t in c.bars_in(a, b - 0.8):
        s.ring(t, 24, s.H - 12, CREAM, r=14, width=6, dur=0.8, z=4)
    tg = first(s, "go", a, b, a + (b - a) * 0.4)
    if not drop:
        hold = curtains(s, tg, tg + 2.5, opening=False)
        hold(b)
    else:
        full = curtain(s, s.W, s.H, "L")
        s.glide(full, [(tg, s.W / 2 - 0.5, -s.H / 2), (tg + 3.0, s.W / 2 - 0.5, s.H / 2)], z=30)
        s.show(full, tg + 3.0, b, s.W / 2 - 0.5, s.H / 2, enter=None, exit="fade", exit_s=0.4, z=30)


def chorus(s, n, a, b):
    c = s.cues
    cx = s.W // 2
    tj = first(s, "jealous", a, b, a + 0.1)
    tsea = first(s, "sea", a, b, tj + 2.3)
    tal = first(s, "alibi", a, b, tsea + 5)
    tp = first(s, "price", a, b, tal + 4)
    td = first(s, "destiny", a, b, tp + 1.3)
    te = first(s, "eyes", a, b, td + 5)
    tb = first(s, "brightside", a, b, te + 1.8)
    # JEALOUSY + the green heart
    s.wash(a, tal, (0, 22, 6), z=0, fade_in=0.2, fade_out=0.3)
    s.show(s.word("JEALOUSY", GREEN, font=5, shade=(0, 70, 20)), tj, tsea, cx, 6, enter="top", enter_s=0.3,
           exit="fade", exit_s=0.2, z=26)
    heart = art(s, "heart_g", 2)
    s.show(heart, tj + 0.2, tsea, cx, 20, enter="pop", enter_s=0.3, exit="fade", exit_s=0.2,
           hits=c.beats_in(tj + 0.4, tsea), amp=2, z=22)
    if n == 1:
        s.ring(tsea - 0.2, cx, 20, WHITE, r=14, width=2, dur=0.4, z=24)
    # the halo sinks into the waves, notes swim
    def waves(d, im):
        for y in range(im.height):
            for x in range(im.width):
                if (x + y * 2) % 6 < 3:
                    d.point((x, y), fill=(40, 90, 255, 255))
                elif (x + y * 2) % 6 == 3:
                    d.point((x, y), fill=(200, 230, 255, 255))
    sea = s.drawn("mb_waves48", s.W, 8, waves)
    s.glide(sea, [(tsea - 0.6, cx - 2, s.H + 4), (tsea, cx, s.H - 4), (tal, cx + 3, s.H - 4)], z=20)
    s.glide(art(s, "halo"), [(tsea - 0.6, cx, 4), (tsea + 0.6, cx, s.H - 6), (tsea + 1.4, cx, s.H + 2)], z=21)
    for k, t in enumerate(times(s, "swim", a, b) + times(s, "lullab", a, b)):
        s.glide(art(s, "note"), [(t, 8 + k * 12, s.H - 6), (t + 1.6, 10 + k * 12, 2)], z=24)
    # 'choking on your alibis': the word ALIBIS in red, shaking on the beats (user 2026-12-04: the three gold '?'
    # that were here didn't read)
    s.wash(tal, tp, (20, 0, 4), z=0, fade_in=0.2, fade_out=0.2)
    s.show(s.word("ALIBIS", RED, font=5, shade=(70, 0, 10)), tal, tp, cx, 14, enter="pop", enter_s=0.2, exit="fade",
           exit_s=0.2, hits=c.beats_in(tal + 0.3, tp), amp=1, z=22)
    # coins on 'price' (chorus 2) / gold rings (chorus 1)
    s.wash(tp, td, (24, 14, 0), z=0, fade_in=0.2, fade_out=0.2)
    if n == 1:
        for m in range(10):
            x = 4 + (m * 9) % 40
            s.glide(art(s, "coin"), [(tp + m * 0.07, x, -3), (tp + 0.9 + m * 0.07, x, s.H - 3 - (m % 2) * 4)], z=22)
    else:
        s.ring(tp, cx, 16, GOLD, r=30, width=3, dur=0.7, z=22)
    # DESTINY with the bells ringing
    s.wash(td, te, (30, 16, 0), z=0, fade_in=0.2, fade_out=0.2)
    s.show(s.word("DESTINY", GOLD, font=5, shade=(110, 60, 0)), td, te, cx, 5, enter="pop", enter_s=0.25,
           exit="fade", exit_s=0.2, z=26)
    bell = art(s, "bell", 2)
    for side in (-1, 1):
        x = cx + side * 12
        pts = [(td, x, 21)] + [(t, x + side * ((j % 2) * 2 - 1), 21) for j, t in enumerate(c.beats_in(td, te))]
        s.glide(bell, pts + [(te, x, 21)], z=22)
    # 'eyes': the curtains part; 'brightside': the sun with its rays
    s.wash(te, b, (40, 22, 0), z=0, fade_in=0.2, fade_out=0.5)
    curtains(s, te, te + 1.2, opening=True)
    s.glide(art(s, "sun", 2), [(te, cx, s.H + 14), (tb, cx, 16), (b, cx, 16)], z=24)
    for j, col in enumerate((GOLD, WHITE, (255, 140, 0))):
        s.ring(tb + j * 0.18, cx, 16, col, r=40, width=3, dur=0.9, z=22)
    s.show(s.word("MR", WHITE, font=5), tb, b, 6, 4, enter="left", enter_s=0.3, exit="fade", exit_s=0.3, z=26)


def dancers(s, a, b, band=False):
    c = s.cues
    s.wash(a, b, (30, 12, 0), z=0, fade_in=0.3, fade_out=0.3)
    s.twinkle(a, b, GLITTER, count=24, z=2)
    beats = c.beats_in(a + 0.2, b)
    if band:
        s.show(art(s, "him"), a, b, 24, s.H - 9, enter="bottom", enter_s=0.4, exit="fade", exit_s=0.3,
               hits=beats[::2], amp=2, z=20)
        for k, t in enumerate(c.bars_in(a, b)):
            s.glide(art(s, "note"), [(t, 24 + (-8, 8)[k % 2], s.H - 14), (t + 1.4, 24 + (-16, 16)[k % 2], -4)], z=22)
    else:
        her = art(s, "her")
        pts = [(a, 24, s.H - 9)] + [(t, 24 + (-10, 10)[k % 2], s.H - 9) for k, t in enumerate(c.bars_in(a, b))]
        s.glide(her, pts + [(b, 24, s.H - 9)], z=20)
    for k, t in enumerate(beats[::2]):
        s.ring(t, 24, s.H - 12, (GOLD, RED, GREEN)[k % 3], r=12, width=1, dur=0.5, z=8)


def night_city(s, a, b):
    c = s.cues
    s.wash(a, b, NIGHT, z=0, fade_in=0.4, fade_out=0.4)
    s.twinkle(a, b, (WHITE, SILVER), count=10, z=2)
    s.pic(skyline(s, "2r", s.W, 14), a, b, s.W / 2, s.H - 7, fade_in=0.5, fade_out=0.4, z=8)
    for t in times(s, "asleep", a, b):
        s.show(art(s, "moon", 2), t, b, 40, 8, enter="fade", enter_s=0.8, exit="fade", exit_s=0.4, z=6)
    for t in times(s, "cab", a, b):
        s.glide(art(s, "cab"), [(t - 0.3, -8, s.H - 4), (t + 3.0, s.W + 8, s.H - 4)], z=20)
    for t in times(s, "sick", a, b) + times(s, "head", a, b):
        s.ring(t, 24, 12, GREEN, r=12, width=2, dur=0.6, z=14)
    for t in times(s, "kiss", a, b):
        s.show(art(s, "heart"), t, t + 1.2, 12 + (int(t * 10) % 24), 10, enter="pop", enter_s=0.2, exit="fade",
               exit_s=0.3, z=16)


def fireworks(s, a, b):
    s.wash(a, b, NIGHT, z=0, fade_in=0.5, fade_out=0.4)
    s.twinkle(a, b, (WHITE, SILVER), count=10, z=2)
    s.pic(skyline(s, "2ro", s.W, 12), a, b, s.W / 2, s.H - 6, fade_in=0.5, fade_out=0.4, z=8)
    s.show(art(s, "him_s"), a + 0.5, b, 30, s.H - 15, enter="fade", enter_s=0.6, exit="fade", exit_s=0.4, z=10)
    s.show(art(s, "her_s"), a + 0.5, b, 35, s.H - 15, enter="fade", enter_s=0.6, exit="fade", exit_s=0.4, z=10)
    cols = [(RED, GOLD), (GREEN, WHITE), (GOLD, RED), (MINT, WHITE)]
    for n, t in enumerate(times(s, "never", a, b)):
        for m in range(2):
            x, y = (10, 38, 18, 30)[(n + m) % 4], 7 + m * 3
            s.glide(art(s, "star_s"), [(t - 0.6 + m * 0.3, x, s.H - 10), (t + m * 0.3, x, y)], z=12)
            for j in range(3):
                s.ring(t + m * 0.3 + j * 0.12, x, y, cols[(n + m) % 4][j % 2], r=8 + 3 * j, width=1, dur=0.7, z=14)


def ending(s, a, end):
    s.wash(a, end, (20, 8, 0), z=0, fade_in=0.5, fade_out=1.5)
    s.twinkle(a, end, GLITTER, count=14, z=2)
    hold = curtains(s, a + 1.0, a + 6.0, opening=False)
    hold(end, 1.5)
    s.show(art(s, "star"), a + 6.5, end, 24, 6, enter="pop", enter_s=0.3, exit="fade", exit_s=1.5, z=34)


def build(s):
    end = s.cues.duration - 0.1
    (c1a, c1z), (c2a, c2z) = CHORUS
    intro(s, 0.4, 9.8)
    theatre_box(s, 9.8, 35.6)
    spotlight_close(s, 35.6, c1a)
    chorus(s, 0, c1a, c1z)
    dancers(s, c1z, 101.3)
    night_city(s, 101.3, 126.1)
    spotlight_close(s, 126.1, c2a, drop=True)
    chorus(s, 1, c2a, c2z)
    dancers(s, c2z, OUTRO[0], band=True)
    fireworks(s, OUTRO[0], OUTRO[1])
    ending(s, OUTRO[1], end)
    s.windows = [(0.0, s.cues.duration)]

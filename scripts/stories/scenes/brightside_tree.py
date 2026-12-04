"""The Killers 'Mr. Brightside' - storybook scenes on the mega trees (--overlay; 32x75 AAA Super, 28x50 AA Mega Tree).

    python matrix_scenes.py stories/scenes/brightside_tree.py F:/ShowFolderQA/The-Killers-Mr-Brightside.xsq \
        --model "AAA Mega Super Tree" --size 32x75 --overlay --out ...

The theatre motif (brightside_common.py). Scenes key off single hook words (times from the Lyrics track):
  intro      red velvet curtains part on a gold-glitter star backdrop
  'cage'     the gold birdcage at the foot of the tree, the cardinal flies out and up to the top
  'kiss'     big lips pop, hearts float up; then a green heart cracks in two (jealousy coming)
  'asleep' / 'cab'  the moon rises over a starry tree, a yellow taxi drives across the bottom
  pre-chorus 1      the curtains swing shut, red
  chorus     JEALOUSY in green with a green heart (chorus 2: the heart cracks), 'sea' a halo sinks into the waves,
             'price' (chorus 2) gold coins fall, 'destiny' gold bells ring, 'brightside' the sun climbs to the top
  verse 2    the cardinal flies back down into the cage, lips rain as hearts, the taxi crosses a night city
  pre-chorus 2      the curtain drops from the top with its gold fringe
  outro      'never': a firework over the city skyline on each one
  ending     the curtains close slowly, a gold star over them
The gaps between scenes keep the tree shaders and brightside_tree_layers.py.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from brightside_common import (BLUE, CREAM, DEEP, GOLD, GREEN, MINT, NIGHT, RED, SILVER, VELVET, WHITE,  # noqa: E402
                               art, curtain, first, times)

PREFIX = "mb_tree"
CX, SH = 16, 75


def Y(v):
    return round(v * SH / 75)


def big(s):
    return 2 if s.H >= 70 else 1


def stack(s, word, cols, t0, t1, y0=None, shade=None, z=26):
    """A word as a vertical stack of letters down the front of the tree (user 2026-12-04: a 360 tree shows only about
    half its width, so DESTINY / JEALOUSY written across wrapped round the cone). Letters drop in one after another;
    cols = one colour per letter (or one for all). Bold 6-row font on the tall tree, 3x5 on the short one.
    Returns the y just below the last letter."""
    tall = s.H >= 70
    step = 7 if tall else 6
    y = (y0 if y0 is not None else (4 if tall else 3))
    for i, ch in enumerate(word):
        col = cols[i] if isinstance(cols[0], (tuple, list)) else cols
        key = s.word(ch, col, font=6, shade=shade) if tall else s.word(ch, col)
        s.show(key, t0 + i * 0.07, t1, CX, y + i * step, enter="top", enter_s=0.2, exit="fade", exit_s=0.2, z=z)
    return y + len(word) * step


def words_in(s, a, b):
    return [t for _, t, _ in s.cues.words if a <= t < b]


def curtains(s, t0, t1, opening, z=30, colour_wash=True):
    """Both halves of the red curtain: opening (meet in the middle -> slide out) or closing (the reverse)."""
    hw = s.W // 2 + 1
    L, R = curtain(s, hw, s.H, "L"), curtain(s, hw, s.H, "R")
    lin, lout = hw / 2 - 0.5, -hw / 2 - 1
    rin, rout = s.W - hw / 2 + 0.5, s.W + hw / 2 + 1
    a, b = (lin, lout) if opening else (lout, lin)
    c, d = (rin, rout) if opening else (rout, rin)
    s.glide(L, [(t0, a, s.H / 2), (t1, b, s.H / 2)], z=z)
    s.glide(R, [(t0, c, s.H / 2), (t1, d, s.H / 2)], z=z)


def skyline(s, name, w, h):
    """A night city: dark blocks with a few lit windows."""
    def draw(d, im):
        x = 0
        k = 0
        while x < w:
            bw = 3 + (k * 5) % 4
            bh = h // 3 + (k * 7) % (h // 2)
            d.rectangle([x, h - bh, x + bw - 1, h - 1], fill=(20, 24, 60, 255))
            for yy in range(h - bh + 1, h - 1, 3):
                for xx in range(x + 1, x + bw - 1, 2):
                    if (xx * 3 + yy * 5 + k) % 4 == 0:
                        d.point((xx, yy), fill=(255, 210, 90, 255))
            x += bw + 1
            k += 1
    return s.drawn(f"mb_sky{name}{w}x{h}", w, h, draw)


def intro(s, a, b):
    s.wash(a, b, (24, 8, 2), z=1, fade_in=0.8, fade_out=0.4)
    s.twinkle(a, b, (GOLD, CREAM, (255, 150, 20)), count=18, z=3)
    curtains(s, a + 0.5, a + 4.0, opening=True)
    for t in s.cues.bars_in(a + 4.0, b):
        s.ring(t, CX, Y(38), GOLD, r=s.H * 0.5, width=2, dur=0.6, z=10)
    return a, b


def cage_scene(s, a, b, back=False):
    """verse 1: the cardinal leaves the cage on 'cage' and flies up the tree; verse 2: it flies back down into it."""
    k = big(s)
    s.wash(a, b, (18, 4, 4), z=1, fade_in=0.4, fade_out=0.4)
    s.twinkle(a, b, (GOLD, CREAM), count=8, z=3)
    cage = art(s, "cage", k)
    gy = Y(60)
    s.show(cage, a, b, CX, gy, enter="bottom", enter_s=0.5, exit="fade", exit_s=0.4, z=18)
    tc = first(s, "cage", a, b, a + 1.0)
    bird, up = art(s, "bird", k), art(s, "bird_up", k)
    if not back:
        s.show(bird, a + 0.3, tc, CX, gy + 1, enter="fade", enter_s=0.3, exit=None, z=20)
        pts = [(tc, CX, gy + 1), (tc + 0.6, CX + 6 * k, gy - Y(8))]
        t, y, n = tc + 0.6, gy - Y(8), 0
        while y > Y(8):
            t += 0.5
            y -= Y(7)
            n += 1
            pts.append((t, CX + (6, -6)[n % 2] * k, max(Y(8), y)))
        s.glide(up, pts, z=24)
        s.show(bird, t, b, CX, Y(8), enter=None, exit="fade", exit_s=0.4, hits=s.cues.beats_in(t + 0.3, b)[::2],
               amp=1, z=24)
        s.ring(tc, CX, gy, GOLD, r=18, width=2, dur=0.5, z=22)
    else:
        s.show(bird, a + 0.3, tc, CX, Y(8), enter="top", enter_s=0.4, exit=None, z=24)
        s.glide(up, [(tc, CX, Y(8)), (tc + 1.2, CX - 6 * k, Y(36)), (tc + 2.2, CX, gy + 1)], z=24)
        s.show(bird, tc + 2.2, b, CX, gy + 1, enter=None, exit="fade", exit_s=0.4, z=20)
    return a, b


def kiss_scene(s, a, b, rain=False):
    """'kiss': big lips pop and hearts float up (verse 2: hearts rain); on the LAST kiss a green heart pops where the
    lips would be and cracks in two (user 2026-12-04: replaces a gold '?') - the jealousy of the chorus coming."""
    k = big(s)
    s.wash(a, b, (26, 0, 8), z=1, fade_in=0.3, fade_out=0.3)
    ks = times(s, "kiss", a, b)
    lips = art(s, "lips", k)
    for n, t in enumerate(ks):
        y = Y(14 + n * 18) if rain else Y(56 - n * 18)
        if rain:          # verse 2: hearts rain from each kiss
            for m in range(3):
                x = CX + (-8, 0, 8)[m] * k / 2 + (n % 2) * 2
                s.glide(art(s, "heart", k), [(t + m * 0.12, x, -4), (t + 2.0 + m * 0.12, x, s.H + 4)], z=22)
        if n == len(ks) - 1:
            crack(s, t, b, y)
            continue
        if rain:
            s.show(lips, t, t + 0.9, CX, y, enter="pop", enter_s=0.2, exit="fade", exit_s=0.3, z=24)
        else:
            s.show(lips, t, min(t + 1.6, b), CX, y, enter="pop", enter_s=0.2, exit="fade", exit_s=0.3, z=24)
            s.ring(t, CX, y, RED, r=14 * k, width=2, dur=0.5, z=22)
            s.glide(art(s, "heart", k), [(t + 0.2, CX, Y(50 - n * 18)), (t + 2.0, CX + (-6, 6)[n % 2] * k, Y(4))],
                    z=23)
    return a, b


def crack(s, t0, b, y):
    """A 14-wide green heart pops at t0, cracks along a jagged line and the halves drift apart until b."""
    tc = t0 + min(0.6, max(0.3, (b - t0) * 0.45))
    s.show(art(s, "heart_g", 2), t0, tc, CX, y, enter="pop", enter_s=0.2, exit=None, z=26)
    for half, dx in (("heart_gL", -2), ("heart_gR", 2)):
        s.glide(art(s, half, 2), [(tc, CX, y), (tc + 0.15, CX + dx, y + 1), (b, CX + dx * 1.5, y + 6)], z=26)
    s.ring(tc, CX, y, WHITE, r=9, width=2, dur=0.4, z=27)


def cab_scene(s, a, b, city=False):
    k = big(s)
    s.wash(a, b, NIGHT, z=1, fade_in=0.3, fade_out=0.4)
    s.twinkle(a, b, (WHITE, SILVER, CREAM), count=12, z=3)
    ta = first(s, "asleep", a, b, a + 0.2)
    moon = art(s, "moon", k + 1)
    s.glide(moon, [(ta, CX + 6 * k, Y(40)), (ta + 2.5, CX + 6 * k, Y(12)), (b, CX + 6 * k, Y(10))], z=16)
    if city:
        sk = skyline(s, "t", s.W, Y(26))
        s.pic(sk, a, b, CX, s.H - Y(13), fade_in=0.4, fade_out=0.4, z=12)
    tc = first(s, "cab", a, b, ta + 1.5)
    cab = art(s, "cab", 1)        # 15 wide = the tree's front face (scale 2 wrapped round the cone)
    yb = s.H - 9 / 2              # wheels on the bottom row (the sprite is 9 rows tall)
    # user 2026-12-04: the cab should show up sooner - it drives in on 'calling' and pulls up on 'cab', waits,
    # then drives off at the end of the scene
    tcall = first(s, "calling", a, tc, tc - 0.8)
    s.glide(cab, [(tcall - 0.5, -10, yb), (tc + 0.2, s.W / 2, yb), (b - 1.0, s.W / 2 + 1, yb), (b, s.W + 10, yb)],
            z=24)
    # (no gold ring on 'calling' - the cab arriving marks it; beside the moon the ring read as a '?', user 2026-12-04)
    return a, b


def curtain_close(s, a, b, drop=False):
    """pre-chorus: the curtains swing shut (verse 1) or drop from the top (verse 2); a spotlight ring per bar."""
    s.wash(a, b, (10, 0, 2), z=1, fade_in=0.3, fade_out=0.3)
    for t in s.cues.bars_in(a, b):
        s.ring(t, CX, Y(40), CREAM, r=s.W * 0.7, width=2, dur=0.6, z=8)
    if not drop:
        curtains(s, a + 0.3, a + 3.0, opening=False, z=30)
        hw = s.W // 2 + 1
        s.show(curtain(s, hw, s.H, "L"), a + 3.0, b, hw / 2 - 0.5, s.H / 2, enter=None, exit="fade", exit_s=0.4,
               z=30)
        s.show(curtain(s, hw, s.H, "R"), a + 3.0, b, s.W - hw / 2 + 0.5, s.H / 2, enter=None, exit="fade",
               exit_s=0.4, z=30)
    else:
        full = curtain(s, s.W, s.H, "L")
        s.glide(full, [(a + 0.3, s.W / 2 - 0.5, -s.H / 2), (a + 3.5, s.W / 2 - 0.5, s.H / 2)], z=30)
        s.show(full, a + 3.5, b, s.W / 2 - 0.5, s.H / 2, enter=None, exit="fade", exit_s=0.4, z=30)
    return a, b


def jealousy(s, n, a, b):
    """'jealousy': the word in green, a green heart (chorus 2: it cracks); 'sea': a halo sinks into the waves."""
    c = s.cues
    k = big(s)
    s.wash(a, b, (0, 18, 6), z=1, fade_in=0.2, fade_out=0.3)
    tj = first(s, "jealous", a, b, a + 0.1)
    ts = first(s, "saint", a, b, tj + 0.9)
    tsea = first(s, "sea", a, b, ts + 1.4)
    stack(s, "JEALOUSY", [GREEN] * 4 + [WHITE] * 4, tj, ts, shade=(0, 70, 20))
    heart = art(s, "heart_g", 2)                     # 14 wide: the tree's front face (was 28 on the tall tree)
    s.show(heart, ts, tsea, CX, Y(48), enter="pop", enter_s=0.3, exit="fade", exit_s=0.3,
           hits=c.beats_in(ts + 0.3, tsea), amp=2, z=22)
    if n == 1:                                       # chorus 2: the heart cracks
        s.glide(heart, [(tsea - 0.6, CX, Y(48)), (tsea - 0.45, CX - 2, Y(48)), (tsea - 0.3, CX + 2, Y(48)),
                        (tsea - 0.15, CX, Y(48))], z=22)
        s.ring(tsea - 0.15, CX, Y(48), WHITE, r=16 * k, width=2, dur=0.4, z=24)
    # 'saints ... sea': a halo sinks into blue waves at the foot of the tree
    def waves(d, im):
        for y in range(im.height):
            for x in range(im.width):
                if (x + y * 2) % 6 < 3:
                    d.point((x, y), fill=(40, 90, 255, 255))
                elif (x + y * 2) % 6 == 3:
                    d.point((x, y), fill=(200, 230, 255, 255))
    sea = s.drawn(f"mb_waves{s.W}x{Y(14)}", s.W, Y(14), waves)
    s.glide(sea, [(ts, CX - 2, s.H + Y(7)), (ts + 0.6, CX - 1, s.H - Y(7)), (b, CX + 2, s.H - Y(7))], z=20)
    halo = art(s, "halo", k)
    s.glide(halo, [(ts, CX, Y(6)), (tsea, CX, s.H - Y(16)), (tsea + 1.2, CX, s.H - Y(4))], z=21)
    for t in times(s, "swim", a, b) + times(s, "lullab", a, b):
        s.glide(art(s, "note", k), [(t, CX + 6 * k, s.H - Y(12)), (t + 1.6, CX + 8 * k, Y(30))], z=24)
    return a, b


def price_scene(s, a, b):
    """chorus 2 'price': gold coins rain down the tree and pile up."""
    k = big(s)
    s.wash(a, b, (20, 10, 0), z=1, fade_in=0.2, fade_out=0.3)
    tp = first(s, "price", a, b, a + 0.2)
    for m in range(12):
        x = 3 + (m * 7) % (s.W - 6)
        t = tp + m * 0.08
        s.glide(art(s, "coin", k), [(t, x, -4), (t + 1.0, x, s.H - Y(4) - (m % 3) * 4 * k)], z=22)
        s.show(art(s, "coin", k), t + 1.0, b, x, s.H - Y(4) - (m % 3) * 4 * k, enter=None, exit="fade", exit_s=0.3,
               z=22)
    s.twinkle(tp, b, (GOLD, WHITE), count=10, z=3)
    return a, b


def destiny(s, a, b):
    """'destiny ... calling': gold bells swing either side and ring on the beats."""
    c = s.cues
    k = big(s)
    s.wash(a, b, (24, 14, 0), z=1, fade_in=0.2, fade_out=0.3)
    td = first(s, "destiny", a, b, a + 0.1)
    below = stack(s, "DESTINY", GOLD, td, b, shade=(110, 60, 0) if s.H >= 70 else None)
    beats = c.beats_in(td, b)
    if s.H >= 70:                                    # small bells under the word, inside the front face
        bell = art(s, "bell", 1)
        yb = below + 6
        for side in (-1, 1):
            x = CX + side * 4
            pts = [(td, x, yb)] + [(t, x + side * ((j % 2) * 2 - 1), yb) for j, t in enumerate(beats)] + [(b, x, yb)]
            s.glide(bell, pts, z=22)
    for j, t in enumerate(beats):
        s.ring(t, CX + (-4, 4)[j % 2], min(below + 6, s.H - 4), (GOLD, WHITE)[j % 2], r=8, width=2, dur=0.4, z=20)
    return a, b


def brightside(s, a, b):
    """'eyes' the curtains open, 'brightside' the sun climbs to the top of the tree in gold rings."""
    k = big(s)
    s.wash(a, b, (40, 20, 0), z=1, fade_in=0.3, fade_out=0.8)
    te = first(s, "eyes", a, b, a + 0.1)
    tb = first(s, "brightside", a, b, te + 1.5)
    curtains(s, te, te + 1.2, opening=True, z=30)
    sun = art(s, "sun", 1)                           # 13 wide: the tree's front face (was 26 on the tall tree)
    s.glide(sun, [(te, CX, s.H + 8), (tb, CX, Y(22)), (tb + 1.0, CX, Y(14)), (b, CX, Y(14))], z=24)
    for j, col in enumerate((GOLD, WHITE, (255, 140, 0), GOLD)):
        s.ring(tb + j * 0.18, CX, Y(14), col, r=s.H * 0.8, width=3, dur=0.9, z=22)
    s.twinkle(tb, b, (GOLD, WHITE, CREAM), count=20, z=3)
    return a, b


def nevers(s, a, b):
    """outro: a firework over the city skyline on each 'never'."""
    k = big(s)
    s.wash(a, b, NIGHT, z=1, fade_in=0.5, fade_out=0.4)
    sk = skyline(s, "o", s.W, Y(22))
    s.pic(sk, a, b, CX, s.H - Y(11), fade_in=0.6, fade_out=0.4, z=12)
    s.twinkle(a, b, (WHITE, SILVER), count=8, z=3)
    cols = [(RED, GOLD), (GREEN, WHITE), (GOLD, RED), (MINT, WHITE)]
    for n, t in enumerate(times(s, "never", a, b)):
        x, y = CX + (-6, 6, -3, 4)[n % 4] * k, Y(18) + (n % 2) * Y(8)
        s.glide(art(s, "star_s", k), [(t - 0.6, x, s.H - Y(20)), (t, x, y)], z=20)
        for j in range(3):
            s.ring(t + j * 0.12, x, y, cols[n % 4][j % 2], r=(10 + j * 4) * k, width=2, dur=0.7, z=22)
        s.twinkle(t, t + 1.5, cols[n % 4], count=14, z=4)
    return a, b


def ending(s, a, end):
    k = big(s)
    s.wash(a, end, (16, 6, 0), z=1, fade_in=0.6, fade_out=1.5)
    s.twinkle(a, end, (GOLD, CREAM), count=14, z=3)
    curtains(s, a + 1.0, a + 7.0, opening=False, z=30)
    hw = s.W // 2 + 1
    s.show(curtain(s, hw, s.H, "L"), a + 7.0, end, hw / 2 - 0.5, s.H / 2, enter=None, exit="fade", exit_s=1.5, z=30)
    s.show(curtain(s, hw, s.H, "R"), a + 7.0, end, s.W - hw / 2 + 0.5, s.H / 2, enter=None, exit="fade",
           exit_s=1.5, z=30)
    s.show(art(s, "star", k), a + 7.5, end, CX, Y(8), enter="pop", enter_s=0.3, exit="fade", exit_s=1.5, z=34)
    return a, end


def build(s):
    global CX, SH
    CX, SH = s.W // 2, s.H
    end = s.cues.duration - 0.1
    s.windows = [intro(s, 0.3, 9.6), cage_scene(s, 9.9, 16.8), kiss_scene(s, 17.6, 24.2), cab_scene(s, 24.3, 30.6),
                 curtain_close(s, 40.6, 47.4),
                 jealousy(s, 0, 61.4, 67.4), destiny(s, 75.6, 80.8), brightside(s, 80.8, 86.8),
                 cage_scene(s, 101.4, 107.8, back=True), kiss_scene(s, 108.6, 115.2, rain=True),
                 cab_scene(s, 115.3, 121.6, city=True), curtain_close(s, 131.4, 138.4, drop=True),
                 jealousy(s, 1, 152.2, 158.2), price_scene(s, 165.2, 166.5), destiny(s, 166.5, 171.6),
                 brightside(s, 171.6, 177.6), nevers(s, 191.0, 211.6), ending(s, 211.6, end)]
    for a, b in s.windows:
        print(f"  scene {a:6.2f} - {b:6.2f}")

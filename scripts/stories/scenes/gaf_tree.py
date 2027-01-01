"""Gene Autry 'Frosty The Snowman' - storybook moments on the mega trees (--overlay, over the shaders).

    python matrix_scenes.py stories/scenes/gaf_tree.py SEQ --model "AAA Mega Super Tree" --size 32x75 --overlay --out SEQ
    python matrix_scenes.py stories/scenes/gaf_tree.py SEQ --model "AA Mega Tree" --size 28x50 --overlay --out SEQ

1. intro: three snowballs roll in and stack up the tree (the kids building him, as in the video)
2. verse 1: the carrot nose on 'button', the coal eyes on 'coal' - the face arrives
3. the magic: gold sparkles rain on 'magic', the top hat drops onto his head on 'hat'
4. he dances: hops on the beats from 'dance', a gold ring bursts on 'alive'
5. the instrumental: the robin on a snowy branch, hopping on the bars (was the owl: it read as a scary face)
6. the hot sun on 'sun' - drips run down him
7. the village: the broomstick sweeps on 'broomstick'; the traffic cop's red STOP paddle on 'stop'
8. goodbye: B-Y-E stacks down the tree, a red heart on 'cry'
9. the finale: a footprint climbs the tree on every 'thump'; on 'hills' he walks off small over the top
Width (user 2026-12-04): objects stay <= half the tree wide (the cone shows ~half its strings).
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from gaf_common import (BREAK, MUSTARD, NAVY, SCARF, SKY, WHITE, art, art_big, choruses, frosty,  # noqa: E402
                        times)

PREFIX = "gaf_tree"
TALL = 1.5            # Frosty on the trees is 50% taller at the same width (user 2026-12-07: "too short on the tree")
CX, SH = 16, 75
NIGHT = (8, 16, 34)
DAY = (20, 40, 70)


def Y(v):
    return round(v * SH / 75)


def ground(s):
    """Where Frosty stands: low on the short AA tree so the tall snowman leaves room for the sun above him."""
    return Y(66) if big(s) else s.H - 2


def big(s):
    return s.H > 60


def first(s, word, a, b, default):
    return (times(s, word, a, b) or [default])[0]


def vword(s, text, t0, t1, x, ytop, color, shade=None, stagger=0.1, z=30):
    """A word as a vertical stack of letters (a tree shows only ~half its width)."""
    # big tree (32x75): the 3x5 font at scale 2 (10 rows a letter) - user 2026-12-07: the 6-row letters were too
    # small there ("ok on the smaller tree"); 6 letters x 12 rows still fit in 75
    font, scale, step = (5, 2, 12) if big(s) else (6, 1, max(7, round(9 * s.H / 75)))
    ytop = max(0, min(ytop, s.H - len(text) * step))
    for i, ch in enumerate(text):
        key = s.word(ch, color, font=font, scale=scale, shade=shade)
        y = ytop + i * step + s.size(key)[1] / 2
        s.show(key, t0 + i * stagger, t1, x, y, enter="top", enter_s=0.25, exit="fade", exit_s=0.25, z=z)


def sparkles(s, a, b, n=10, z=25):
    sp = art(s, "sparkle", 1)
    for k in range(n):
        t = a + (b - a) * k / n
        x = (k * 7 + 3) % s.W
        s.glide(sp, [(t, x, -4), (t + 1.6, x + (1 if k % 2 else -1), Y(60))], z=z)


def build_scene(s, a, b):
    """Snowballs roll in and stack; the face arrives on 'button' / 'coal'."""
    f = 1.2 if big(s) else 1.0
    base = ground(s)
    s.wash(a, b, DAY, z=0, fade_in=0.5, fade_out=0.4)
    plain = frosty(s, f, fy=TALL, hat=False, face=False, scarf=False)
    fw, fh = s.size(plain)
    y = base - fh / 2
    # three balls roll in and pile up to his height, then the snowman stands there (his body: 0.30 / 0.30 / 0.25 of fh)
    bot = art_big(s, "ball", fw / 8, fy=TALL * 0.9)
    mid = art_big(s, "ball", fw / 8 * 0.75, fy=TALL * 0.9)
    top = art_big(s, "ball", fw / 8 * 0.6, fy=TALL * 0.9)
    (bw, bh), (mw, mh), (tw, th) = s.size(bot), s.size(mid), s.size(top)
    yb, ym, yt = base - bh / 2, base - bh - mh / 2 + 2, base - bh - mh - th / 2 + 4
    s.glide(bot, [(a, -bw, yb), (a + 1.2, CX, yb), (a + 4.2, CX, yb)], z=8)
    s.glide(mid, [(a + 1.4, s.W + mw, ym), (a + 2.6, CX, ym), (a + 4.2, CX, ym)], z=9)
    s.glide(top, [(a + 2.8, CX, -th), (a + 3.8, CX, yt), (a + 4.2, CX, yt)], z=10)
    nose = first(s, "button", a, b, a + 12)
    eyes = first(s, "coal", a, b, nose + 2.5)
    s.pic(plain, a + 4.2, nose, CX, y, z=10)
    s.pic(frosty(s, f, fy=TALL, hat=False, face=True, scarf=False), nose, b, CX, y, fade_out=0.4, z=10)
    s.ring(nose, CX, y - fh * 0.2, (240, 130, 40), r=8, width=1, dur=0.4, z=12)
    s.ring(eyes, CX, y - fh * 0.3, WHITE, r=10, width=1, dur=0.5, z=12)
    return a, b


def magic_scene(s, a, b):
    """Gold sparkles on 'magic', the top hat drops on 'hat' and he comes alive."""
    f = 1.2 if big(s) else 1.0
    base = ground(s)
    s.wash(a, b, DAY, z=0, fade_in=0.4, fade_out=0.4)
    nohat = frosty(s, f, fy=TALL, hat=False)
    fw, fh = s.size(nohat)
    y = base - fh / 2
    hat_t = first(s, "hat", a, b, a + 2)
    s.pic(nohat, a, hat_t, CX, y, fade_in=0.3, z=10)
    sparkles(s, a, b - 1.0, n=12)
    hat = art_big(s, "hat", f * 9 / 11, fy=TALL * 4 / 8 * 11 / 9)   # the same size as the hat drawn on him
    hw, hh = s.size(hat)
    full = frosty(s, f, fy=TALL)
    yf = base - s.size(full)[1] / 2                    # each picture is trimmed to itself: place by its own height
    s.glide(hat, [(hat_t - 1.0, CX, -hh), (hat_t, CX, base - s.size(full)[1] + hh / 2)], z=12)
    s.pic(full, hat_t, b, CX, yf, fade_out=0.4, z=10)
    s.ring(hat_t + 0.05, CX, yf, MUSTARD, r=s.H * 0.5, width=3, dur=0.8, z=14)
    return a, b


def dance_scene(s, a, b):
    f = 1.2 if big(s) else 1.0
    base = ground(s)
    s.wash(a, b, DAY, z=0, fade_in=0.3, fade_out=0.4)
    fr = frosty(s, f, fy=TALL)
    fw, fh = s.size(fr)
    s.show(fr, a, b, CX, base - fh / 2, enter=None, exit="fade", hits=s.cues.beats_in(a + 0.3, b - 0.6), amp=Y(4),
           z=10)
    alive = first(s, "alive", a, b, a + 4)
    s.ring(alive, CX, base - fh / 2, MUSTARD, r=s.H * 0.6, width=3, dur=0.8, z=14)
    sparkles(s, alive, b, n=6)
    return a, b


def robin_scene(s, a, b):
    """The instrumental: the robin on a snowy branch, hopping on the bars, snow falling (user 2026-12-07: the owl here
    read as a scary glowing face on the dark tree - its brown body doesn't light, only the orange chest and eyes)."""
    s.wash(a, b, (30, 52, 90), z=0, fade_in=0.8, fade_out=0.8)
    s.snow(a + 0.3, b - 0.3, count=8, speed=6, z=3, fade=0.5)
    rb = art_big(s, "robin", 1.5 if big(s) else 1.2)
    rw, rh = s.size(rb)
    by = Y(46)
    bw = round(s.W * 0.45)
    branch = s.drawn(f"gaf_treebranch{bw}", bw, 3, lambda d, im: (d.line([(0, 1), (bw - 1, 2)], fill=(132, 78, 48, 255)),
                                                                  d.line([(0, 0), (bw - 3, 1)], fill=(246, 249, 255, 255))))
    s.pic(branch, a + 0.3, b, CX, by, fade_in=0.6, fade_out=0.6, z=8)
    s.glide(rb, [(a + 0.5, -rw, by - 12), (a + 2.0, CX, by - rh / 2)], z=10)
    s.show(rb, a + 2.0, b - 1.5, CX, by - rh / 2, enter=None, hits=s.cues.bars_in(a + 2.5, b - 2), amp=Y(3), z=10)
    s.glide(rb, [(b - 1.5, CX, by - rh / 2), (b, s.W + rw, by - 14)], z=10)
    return a, b


def sun_scene(s, a, b):
    """The hot sun; drips run down the snowman."""
    f = 1.2 if big(s) else 1.0
    base = ground(s)
    sun_t = first(s, "sun", a, b, a + 1.2)
    s.wash(a, b, (40, 34, 20), z=0, fade_in=0.4, fade_out=0.4)
    sun = art_big(s, "sun", 1.2 if big(s) else 1.0)
    sw, sh = s.size(sun)
    sy = Y(12) if big(s) else sh / 2          # the short tree: right at the top, clear of his hat
    s.glide(sun, [(a, CX, -sh), (sun_t, CX, sy), (b, CX, sy)], z=8)
    s.ring(sun_t, CX, sy, MUSTARD, r=s.H * 0.35, width=2, dur=0.9, z=9)
    fr = frosty(s, f, fy=TALL)
    fw, fh = s.size(fr)
    s.pic(fr, a, b, CX, base - fh / 2, fade_in=0.3, fade_out=0.4, z=10)
    drop = s.drawn("gaf_drop", 1, 2, lambda d, im: d.line([(0, 0), (0, 1)], fill=(126, 182, 212, 255)))
    for k, t in enumerate(s.cues.beats_in(sun_t + 0.3, b - 0.5)):
        x = CX - fw / 2 + 2 + (k * 5) % max(1, int(fw - 4))
        s.glide(drop, [(t, x, base - fh * 0.6), (t + 0.8, x, base + 1)], z=12)
    return a, b


def broom_scene(s, a, b):
    t = first(s, "broom", a, b, a + 0.5)
    s.wash(a, b, (40, 20, 28), z=0, fade_in=0.3, fade_out=0.3)
    br = art_big(s, "broom", 2.0 if big(s) else 1.75, fy=2.2 if big(s) else 1.8)   # user: larger, more prominent
    bw, bh = s.size(br)
    y = Y(42)
    pts = [(a, CX, s.H + bh)]
    for k, bt in enumerate(s.cues.beats_in(t, b - 0.2)):
        pts.append((bt, CX + (4 if k % 2 else -4), y))
    pts.append((b, CX, y))
    s.glide(br, pts, z=10)
    s.snow(t, b, count=10, speed=12, z=5, fade=0.3)
    s.ring(t, CX, y + bh / 2 - 2, MUSTARD, r=s.H * 0.4, width=2, dur=0.6, z=11)
    return a, b


def stop_sign(s):
    """A 17-wide octagon (the front of the tree) with the word STOP in white (3x5 letters) on a grey post - for the big tree."""
    font = {"S": ("111", "100", "111", "001", "111"), "T": ("111", "010", "010", "010", "010"),
            "O": ("111", "101", "101", "101", "111"), "P": ("111", "101", "111", "100", "100")}

    def draw(d, im):
        d.polygon([(5, 0), (11, 0), (16, 5), (16, 11), (11, 16), (5, 16), (0, 11), (0, 5)], fill=(214, 40, 56, 255))
        for k, ch in enumerate("STOP"):
            for y, row in enumerate(font[ch]):
                for x, bit in enumerate(row):
                    if bit == "1":
                        d.point((1 + 4 * k + x, 6 + y), fill=(246, 249, 255, 255))
        d.rectangle([8, 17, 8, 31], fill=(120, 124, 140, 255))
    return s.drawn("gaf_stopsign17", 17, 32, draw)


def stop_scene(s, a, b):
    t = first(s, "stop", a, b, a + 1.0)
    s.wash(a, b, (30, 10, 18), z=0, fade_in=0.3, fade_out=0.3)
    st = stop_sign(s) if big(s) else art_big(s, "stop", 1.55, fy=1.5)   # user: larger, more prominent
    s.show(st, t - 0.1, b, CX, Y(34), enter="pop", exit="fade", exit_s=0.3, z=12)
    s.ring(t, CX, Y(30), SCARF, r=s.H * 0.5, width=3, dur=0.6, z=14)
    s.ring(t + 0.5, CX, Y(30), WHITE, r=s.H * 0.5, width=2, dur=0.6, z=14)
    return a, b


def goodbye_scene(s, a, b):
    t = first(s, "goodbye", a, b, a + 1.0)
    cry = first(s, "cry", a, b, t + 1.6)
    s.wash(a, b, NIGHT, z=0, fade_in=0.4, fade_out=0.5)
    vword(s, "BYE", t, cry, CX, Y(6), WHITE, shade=SCARF)   # user: two-tone (white over red, candy stripe)
    s.show(art_big(s, "heart", 1.4 if big(s) else 1.0), cry, b, CX, Y(56), enter="pop", exit="fade", exit_s=0.4,
           hits=s.cues.beats_in(cry + 0.3, b - 0.5), amp=1, z=12)
    return a, b


def thump_scene(s, a, b, thumps):
    """A footprint climbs the tree on every 'thump', left / right."""
    s.wash(a, b, DAY, z=0, fade_in=0.3, fade_out=0.3)
    foot = art(s, "foot", 2 if big(s) else 1)
    n = max(1, len(thumps))
    for k, t in enumerate(thumps):
        y = s.H - 6 - (s.H - 12) * k / n
        x = CX + (-3 if k % 2 else 3)
        s.pic(foot, t, b, x, y, fade_out=0.4, z=10)
        s.ring(t, x, y, WHITE, r=6, width=1, dur=0.3, z=12)
    return a, b


def hills_scene(s, a, b):
    """He walks off over the hills, small and smaller towards the top of the tree."""
    t = first(s, "hill", a, b, a + 0.4)
    s.wash(a, b, NIGHT, z=0, fade_in=0.4, fade_out=1.2)
    fr = frosty(s, 1.0 if big(s) else 0.8)
    fw, fh = s.size(fr)
    s.pic(fr, a, b, CX, Y(60), to=(CX, Y(8)), scale=(100, 20), fade_out=1.0, z=10)
    s.snow(t, b, count=8, speed=8, z=5, fade=0.5)
    return a, b


def build(s):
    global CX, SH
    CX, SH = s.W // 2, s.H
    c = s.cues
    ch = choruses(s)
    end = c.duration - 0.1
    w = [build_scene(s, 0.5, 17.0)]
    magic = first(s, "magic", 25.0, 40.0, 29.6)
    w.append(magic_scene(s, magic - 0.3, magic + 4.4))
    dance = first(s, "danc", 35.0, 50.0, 38.0)
    w.append(dance_scene(s, dance - 0.2, dance + 6.0))
    w.append(robin_scene(s, BREAK[0] + 18.0, BREAK[0] + 28.0))
    sun = first(s, "sun", 90.0, 105.0, 97.8)
    w.append(sun_scene(s, sun - 1.0, sun + 3.6))
    broom = first(s, "broom", 100.0, 115.0, 109.0)
    w.append(broom_scene(s, broom - 0.4, broom + 3.6))
    stop = first(s, "stop", 115.0, 130.0, 126.9)
    w.append(stop_scene(s, stop - 0.6, stop + 2.4))
    bye = first(s, "goodbye", 128.0, 140.0, 134.6)
    w.append(goodbye_scene(s, bye - 0.4, bye + 5.0))
    th = [t for t in times(s, "thump", 160.0, 171.0)]
    if th:
        w.append(thump_scene(s, th[0] - 0.2, th[-1] + 1.0, th))
    hill = first(s, "hill", 168.0, end, 171.0)
    w.append(hills_scene(s, max(hill - 0.3, w[-1][1] + 0.05), end))
    w = sorted(w)
    merged = []
    for a, b in w:
        if merged and a < merged[-1][1]:
            merged[-1] = (merged[-1][0], max(b, merged[-1][1]))
        else:
            merged.append((a, b))
    s.windows = merged
    for a, b in s.windows:
        print(f"  scene {a:6.2f} - {b:6.2f}")
    _ = ch, NAVY

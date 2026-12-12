"""'Friends In Low Places' - storybook moments on the mega trees (--overlay, over the shaders).

    python matrix_scenes.py stories/scenes/flp_tree.py SEQ --model "AAA Mega Super Tree" --size 32x75 --overlay --out SEQ
    python matrix_scenes.py stories/scenes/flp_tree.py SEQ --model "AA Mega Tree" --size 28x50 --overlay --out SEQ

1. intro: a spotlight comes up and Garth's hat drops into it
2. verse 1: a boot stomps in on 'boots', a white bow tie on 'tie' (the black-tie affair); a champagne glass fills
   with bubbles on 'champagne' and a second glass clinks it on 'toast'
3. every chorus: LOW drops down the tree letter by letter on the first 'low'; the whiskey bottle on 'whiskey' and a
   foaming beer mug on 'beer'; OASIS flickers like a neon sign on 'oasis'; a gold burst on 'okay'
4. the instrumental: the strumming guitar (the band's break in the video)
5. verse 2: saloon doors swing open on 'door'
6. the end: the hat comes back and tips goodbye
Width (user 2026-12-04): objects stay <= half the tree wide (the cone shows ~half its strings).
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from flp_common import (BEER, BREAK, NEON, STAGE, WHITE, WHISKEY, art, art_big, choruses, times)  # noqa: E402
from thunder_common import guitar_scene  # noqa: E402

PREFIX = "flp_tree"
CX, SH = 16, 75


def Y(v):
    return round(v * SH / 75)


def big(s):
    return s.H > 60



def okay_star(d, n, sparkle):
    """A five-point star n pixels across on an (n+4)-square canvas: white rim, beer-gold inside, a pale centre;
    sparkle=1 adds white glints off the five tips (the twinkle frame)."""
    import math
    c = (n + 4) / 2 - 0.5
    pts = []
    for i in range(10):
        r = (n / 2) if i % 2 == 0 else (n / 2) * 0.45
        ang = -math.pi / 2 + i * math.pi / 5
        pts.append((c + r * math.cos(ang), c + r * math.sin(ang)))
    d.polygon(pts, fill=(255, 255, 255, 255))
    inner = [(c + (x - c) * 0.72, c + (y - c) * 0.72) for x, y in pts]
    d.polygon(inner, fill=(216, 180, 6, 255))
    core = [(c + (x - c) * 0.3, c + (y - c) * 0.3) for x, y in pts]
    d.polygon(core, fill=(255, 236, 150, 255))
    if sparkle:
        for i in range(0, 10, 2):
            ang = -math.pi / 2 + i * math.pi / 5
            x, y = c + (n / 2 + 1.6) * math.cos(ang), c + (n / 2 + 1.6) * math.sin(ang)
            d.point((round(x), round(y)), fill=(255, 255, 255, 255))

def vword(s, text, t0, t1, x, ytop, color, shade=None, stagger=0.08, z=30, flicker=False):
    """A word as a vertical stack of letters (a tree shows only ~half its width)."""
    step = max(7, round(9 * s.H / 75))
    ytop = max(0, min(ytop, s.H - len(text) * step))
    for i, ch in enumerate(text):
        key = s.word(ch, color, font=6, shade=shade)
        y = ytop + i * step + s.size(key)[1] / 2
        if not flicker:
            s.show(key, t0 + i * stagger, t1, x, y, enter="top", enter_s=0.25, exit="fade", exit_s=0.25, z=z)
            continue
        # a neon sign: each letter buzzes on, one blinks now and then
        on = t0 + i * stagger
        cuts = [on + 0.9 + i * 0.37, on + 1.9 + i * 0.21]
        p = on
        for c in cuts:
            if c >= t1 - 0.2:
                break
            s.pic(key, p, c, x, y, fade_in=0.05 if p == on else 0, z=z)
            p = c + 0.09
        s.pic(key, p, t1, x, y, fade_out=0.3, z=z)


def spotlight(s, a, b, z=2):
    """A soft cone of light from the top of the tree."""
    W, H = s.W, s.H

    def draw(d, im):
        for y in range(H):
            half = 1 + y * (W * 0.16) / H
            v = int(34 - 22 * y / H)
            d.line([(round(CX - half), y), (round(CX + half), y)], fill=(v + 24, v + 18, v + 46, 255))
    s.pic(s.drawn(f"flp_spot{W}x{H}", W, H, draw), a, b, W / 2, H / 2, fade_in=0.8, fade_out=0.5, z=z)


def intro(s, a, b):
    s.wash(a, b, (6, 3, 16), z=0, fade_in=0.6, fade_out=0.3)
    spotlight(s, a + 0.3, b)
    hat = art_big(s, "hat", 1.1 if big(s) else 1.0)
    s.glide(hat, [(a + 1.2, CX, -6), (a + 2.6, CX, Y(40)), (b, CX, Y(40))], z=10)
    return a, b


def verse1(s, a, b):
    out = []
    boot = (times(s, "boot", a, b) or [a + 3.6])[0]
    tie = (times(s, "tie", a, b) or [boot + 2.8])[0]
    t0, t1 = boot - 0.3, tie + 2.7
    s.wash(t0, t1, (8, 4, 18), z=0, fade_in=0.3, fade_out=0.3)
    bt = art_big(s, "boot", 1.1 if big(s) else 0.9)
    s.show(bt, t0, t1, CX, Y(58), enter="bottom", enter_s=0.4, exit="fade", exit_s=0.3,
           hits=s.cues.beats_in(boot, tie), amp=1, z=10)
    s.show(art(s, "bowtie", 1), tie - 0.1, t1, CX, Y(26), enter="pop", exit="fade", exit_s=0.3, z=12)
    out.append((t0, t1))
    # champagne: the glass fills, a second glass clinks it on 'toast'
    glass_t = (times(s, "glass", a, b) or times(s, "champagne", a, b) or [a + 24])[0]
    toast = (times(s, "toast", a, b) or [glass_t + 4])[0]
    t0, t1 = glass_t - 0.3, toast + 1.8
    s.wash(t0, t1, (8, 4, 18), z=0, fade_in=0.3, fade_out=0.3)
    g = art(s, "glass", 1)
    gw, gh = s.size(g)
    y = Y(44)
    s.glide(g, [(t0, CX - 4, s.H + gh), (t0 + 0.6, CX - 4, y), (toast - 0.15, CX - 4, y), (toast, CX - 2, y),
                (t1, CX - 2, y)], z=10)
    g2 = art(s, "glass", 1, flip=True)
    s.glide(g2, [(toast - 1.0, s.W + gw, y), (toast, CX + 3, y), (t1, CX + 3, y)], z=10)
    bub = s.drawn("flp_bubble", 1, 1, lambda d, im: d.point((0, 0), fill=(255, 246, 214, 255)))
    for k, t in enumerate(s.cues.beats_in(t0 + 0.6, t1 - 0.4)):
        for j in range(2):
            x = CX - 5 + (k * 3 + j * 2) % 5
            s.glide(bub, [(t + j * 0.2, x, y - 3), (t + j * 0.2 + 0.8, x, y - 3 - Y(14))], z=11)
    spark = s.drawn("flp_clink", 5, 5, lambda d, im: (d.line([(2, 0), (2, 4)], fill=(255, 255, 255, 255)),
                                                      d.line([(0, 2), (4, 2)], fill=(255, 255, 255, 255))))
    s.show(spark, toast, toast + 0.6, CX, y - gh / 2 - 3, enter="pop", exit="fade", exit_s=0.3, z=14)
    out.append((t0, t1))
    return out


def chorus(s, h, k):
    """LOW / whiskey + beer / OASIS / okay - each its own short moment."""
    a, z = h["a"], h["z"]
    out = []
    low = h["low"][:1]
    low_end = a
    for t in low:
        # LOW drops down the tree, then PLACES slides across it right to left (user 2026-12-06: "we show 'low' on
        # the tree so we should also say 'places' perhaps left to right")
        pl = (times(s, "place", t, t + 2.0) or [t + 0.7])[0]
        t0, t1 = t - 0.6, pl + 1.5
        low_end = t1
        vword(s, "LOW", t0, t1, CX, Y(12), WHITE, shade=NEON)
        word = s.word("PLACES", BEER, font=6, shade=NEON)
        ww = s.size(word)[0]
        s.glide(word, [(pl - 0.3, s.W + ww / 2, Y(54)), (t1, -ww / 2, Y(54))], z=30)    # right to left (user)
        out.append((t0, t1))
    wh = times(s, "whiskey", a, z)[:1]
    be = times(s, "beer", a, z)[:1]
    if wh:
        t0 = max(wh[0] - 0.2, low_end + 0.05)          # after PLACES has crossed
        t1 = (be[0] + 2.2) if be else wh[0] + 2.4
        s.wash(t0, t1, (10, 5, 4), z=0, fade_in=0.2, fade_out=0.3)
        bot = art_big(s, "bottle", 1.6 if big(s) else 1.2)
        s.show(bot, t0, t1, CX, Y(22), enter="top", enter_s=0.3, exit="fade", exit_s=0.3, z=10)
        if be:
            mug = art_big(s, "mug", 1.3 if big(s) else 1.0)
            mw, mh = s.size(mug)
            s.show(mug, be[0] - 0.1, t1, CX + 1, Y(52), enter="bottom", enter_s=0.3, exit="fade", exit_s=0.3,
                   hits=s.cues.beats_in(be[0] + 0.3, t1 - 0.3), amp=1, z=12)
            foam = s.drawn("flp_foam", 2, 2, lambda d, im: d.rectangle([0, 0, 1, 1], fill=(255, 246, 214, 255)))
            for j, t in enumerate(s.cues.beats_in(be[0], t1 - 0.6)):
                x = CX - 3 + (j * 3) % 6
                s.glide(foam, [(t, x, Y(52) - mh / 2), (t + 0.7, x, Y(52) - mh / 2 - Y(8))], z=13)
        out.append((t0, t1))
    for t in times(s, "oasis", a, z)[:1]:
        t0, t1 = t - 0.3, t + 2.6
        s.wash(t0, t1, (14, 4, 20), z=0, fade_in=0.2, fade_out=0.3)
        vword(s, "OASIS", t0, t1, CX, Y(12), NEON, shade=WHITE, stagger=0.06, flicker=True)
        out.append((t0, t1))
    for t in times(s, "okay", a, z)[:1]:              # 'okay' is sung out ~2.7 s
        # user 2026-12-06 ("what is that image at 3:02 .. can we improve that?"): the small gold star in a ring read
        # as a yellow blob on the tree - now one big clean five-point star, white rim, twinkling on the beats
        hold = 2.7
        n = 15 if big(s) else 13
        frames = [s.drawn(f"flp_okstar{n}_{k}", n + 4, n + 4, lambda d, im, k=k: okay_star(d, n, k)) for k in (0, 1)]
        y = Y(37)
        s.show(frames[0], t, t + hold, CX, y, enter="pop", exit="fade", exit_s=0.4, z=22)
        for r in s.cues.beats_in(t + 0.2, t + hold - 0.5):
            s.pic(frames[1], r, r + 0.22, CX, y, z=23)
        out.append((t - 0.1, t + hold))
    return out


def band(s, a, b):
    s.wash(a, b, (8, 4, 20), z=0, fade_in=0.5, fade_out=0.5)
    spotlight(s, a, b)
    guitar_scene(s, a + 0.4, b, CX, s.H * 0.45, f=0.85 if big(s) else 0.75, tilt=28, key="flp_gtr", electric=True)
    return a, b


def door_scene(s, a, b):
    t = (times(s, "door", a, b) or [a + 15])[0]
    t0, t1 = t - 1.0, t + 2.6
    s.wash(t0, t1, (10, 6, 4), z=0, fade_in=0.3, fade_out=0.3)
    light = s.drawn(f"flp_doorlight{s.W}", 9, 16, lambda d, im: d.rectangle([0, 0, 8, 15], fill=(255, 220, 140, 255)))
    s.pic(light, t, t1, CX, Y(40), fade_in=0.4, fade_out=0.3, z=8)
    half = s.drawn("flp_halfdoor", 5, 9, lambda d, im: (d.rectangle([0, 0, 4, 8], fill=(140, 84, 40, 255)),
                                                       [d.line([(0, y), (4, y)], fill=(84, 48, 20, 255))
                                                        for y in (2, 4, 6)]))
    y = Y(40)
    s.glide(half, [(t0, CX - 2, y), (t, CX - 2, y), (t + 0.4, CX - 8, y), (t1, CX - 8, y)], z=10)
    s.glide(half, [(t0, CX + 3, y), (t, CX + 3, y), (t + 0.4, CX + 9, y), (t1, CX + 9, y)], z=10)
    return t0, t1


def ivory_tower(s, a, b):
    """'ivory tower' (user 2026-12-06: "what can we use for 'ivory tower'"): a tall ivory castle tower rises from the
    foot of the tree on 'high', standing by 'ivory' - battlements, a violet spire, a lit window, a pink pennant
    waving on the beat."""
    high = (times(s, "high", a, b) or [a + 2])[0]
    tw = (times(s, "tower", a, b) or [high + 2.2])[0]
    t0, t1 = high - 0.3, tw + 3.0
    tw_w = 11 if big(s) else 9
    th = Y(48)
    W = tw_w + 2
    roof_h = Y(12)
    H = th + roof_h + 4

    def tower(d, im, flag):
        ivory, shade, line = (240, 228, 196, 255), (200, 186, 150, 255), (170, 156, 120, 255)
        x0, x1 = 1, tw_w
        top = roof_h + 3
        for i in range(roof_h):                                    # the violet spire
            half = (i + 1) * (tw_w / 2) / roof_h
            d.line([(round(W / 2 - half), 3 + i), (round(W / 2 + half) - 1, 3 + i)], fill=(150, 120, 250, 255))
        d.line([(W // 2, 0), (W // 2, 3)], fill=(200, 200, 210, 255))          # the flag pole
        fx = W // 2 + 1
        if flag:
            d.line([(fx, 0), (fx + 2, 0)], fill=(252, 54, 162, 255))
            d.line([(fx, 1), (fx + 1, 1)], fill=(252, 54, 162, 255))
        else:
            d.line([(fx, 0), (fx + 1, 1)], fill=(252, 54, 162, 255))
            d.point((fx + 2, 1), fill=(252, 54, 162, 255))
        d.rectangle([x0, top, x1, H - 1], fill=ivory)
        d.line([(x1, top), (x1, H - 1)], fill=shade)
        for x in range(x0, x1 + 1, 2):                             # battlements
            d.point((x, top - 1), fill=ivory)
        for y in range(top + 3, H - 1, 4):                         # faint stone courses
            d.line([(x0, y), (x1 - 1, y)], fill=line)
        wy = top + 4
        d.rectangle([W // 2 - 1, wy, W // 2 + 1, wy + 3], fill=(255, 210, 110, 255))   # the lit window
        d.point((W // 2, wy - 1), fill=(255, 210, 110, 255))
        d.rectangle([W // 2 - 1, H - 5, W // 2 + 1, H - 1], fill=(110, 64, 28, 255))   # the door
    imgs = [s.drawn(f"flp_ivory{W}x{H}f{k}", W, H, lambda d, im, k=k: tower(d, im, k)) for k in (0, 1)]
    s.wash(t0, t1, (10, 6, 24), z=0, fade_in=0.3, fade_out=0.4)
    rise = (times(s, "ivory", a, b) or [high + 1.2])[0]
    s.glide(imgs[0], [(t0, CX, s.H + H / 2), (rise, CX, s.H - H / 2), (t1, CX, s.H - H / 2)], z=10)
    for k, t in enumerate(s.cues.beats_in(rise, t1 - 0.1)):        # the pennant waves on the beats
        if k % 2 == 0:
            s.pic(imgs[1], t, t + 0.25, CX, s.H - H / 2, z=11)
    return t0, t1


def finale(s, a, b):
    """The hat comes back and tips goodbye."""
    s.wash(a, b, (6, 3, 16), z=0, fade_in=0.5, fade_out=0.6)
    spotlight(s, a, b)
    hat = art_big(s, "hat", 1.1 if big(s) else 1.0)
    y = Y(40)
    s.glide(hat, [(a, CX, -6), (a + 1.2, CX, y), (b - 2.2, CX, y), (b - 1.9, CX, y - 3), (b - 1.6, CX, y),
                  (b, CX, y)], z=10)
    return a, b


def build(s):
    global CX, SH
    CX, SH = s.W // 2, s.H
    ch = choruses(s)
    end = s.cues.duration - 0.1
    w = [intro(s, 0.4, 6.7)]
    w += verse1(s, 6.9, ch[0]["a"])
    for k, h in enumerate(ch):
        w += chorus(s, h, k)
    w.append(band(s, BREAK[0] + 0.5, BREAK[1] - 0.3))
    w.append(door_scene(s, BREAK[1], ch[1]["a"]))
    w.append(ivory_tower(s, 120.0, ch[1]["a"]))
    w.append(finale(s, 216.0, end))                 # the last tag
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

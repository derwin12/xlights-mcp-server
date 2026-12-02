"""Alex Sampson 'Pretty Baby' - storybook scenes on the mega trees (--overlay; 32x75 AAA Super, 28x50 AA Mega Tree).

    python matrix_scenes.py stories/scenes/pretty_tree.py F:/ShowFolderQA/Alex-Sampson-Pretty-Baby.xsq \
        --model "AAA Mega Super Tree" --size 32x75 --overlay --out ...

0. intro 'oh, maybe I've been a fool': a present rises up the tree, its lid pops off on 'oh' and notes /
   hearts float out on each word
1. 'lose my balance when it comes to you': Alex walks a candy-cane tightrope across the middle of the tree,
   wobbling; on 'balance' he tips and a heart drops to her at the foot of the tree
2. chorus 1 'we'll look up at the stars / holding you in my arms': the tree goes night blue, a star pops on each
   word climbing to the top, a shooting star crosses on 'stars'; the couple at the foot, a heart on 'arms'
3. verse 2 'lipstick on my right cheek': big red lips pop at the top and plant a kiss mark that slides down the tree
4. bridge 'la-da-da': gold music notes climb the tree, one per 'la' / 'da', candy canes either side
5. outro 'look up at the stars': stars fill the tree one by one, the top one becomes the gold Christmas star,
   hearts on 'pretty baby', a red / white candy-cane sparkle to the end
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from pretty_common import (CREAM, GOLD, NIGHT, PINK, RED, ROSE, SILVER, WHITE, art, first, times)  # noqa: E402

PREFIX = "pb_tree"
CX, SH = 16, 75


def Y(v):
    return round(v * SH / 75)


def big(s):
    return 2 if s.H >= 70 else 1


def balance(s):
    a, b = 9.8, 18.2
    k = big(s)
    rope_y = Y(40)
    s.show(art(s, "cane", k), a, b, 3 * k, rope_y + 6 * k, enter="bottom", enter_s=0.4, exit="fade", exit_s=0.4, z=18)
    s.show(art(s, "cane", k, flip=True), a, b, s.W - 3 * k, rope_y + 6 * k, enter="bottom", enter_s=0.4,
           exit="fade", exit_s=0.4, z=18)
    s.sweep(a, a + 0.6, RED, "left", band=(rope_y - 1, rope_y), z=16)
    s.wash(a, b, NIGHT, z=1, fade_in=0.4, fade_out=0.4)
    tb = first(s, "balance", a, b, 14.6)
    al = art(s, "alex_s", k)
    pts = [(a + 0.4, 4, rope_y - 4 * k)]
    t = a + 0.4
    n = 0
    while t < tb - 0.2:                       # wobble across the rope
        t += 0.45
        n += 1
        pts.append((min(t, tb), 4 + (CX - 4) * (t - a) / (tb - a), rope_y - 4 * k - (1 if n % 2 else 0)))
    pts.append((tb + 0.3, CX + 2, rope_y - 4 * k + 1))     # tips over on 'balance'
    pts.append((b - 0.3, s.W - 5, rope_y - 4 * k))
    s.glide(al, pts, z=24)
    s.show(art(s, "girl_s", k), a + 1.0, b, CX, Y(68), enter="bottom", enter_s=0.4, exit="fade", exit_s=0.4, z=22)
    s.glide(art(s, "heart", k), [(tb, CX, rope_y), (tb + 1.4, CX, Y(60)), (tb + 1.8, CX, Y(60))], z=26)
    s.ring(tb + 1.4, CX, Y(60), ROSE, r=14, width=2, dur=0.5)
    return a, b


def stars_scene(s, a, b):
    k = big(s)
    s.wash(a, b, NIGHT, z=1, fade_in=0.3, fade_out=0.4)
    words = [t for w, t, _ in s.cues.words if a <= t < b]
    for n, t in enumerate(words):
        y = Y(60) - n * (Y(52) / max(1, len(words)))
        x = CX + (-8, 6, -4, 9, -10, 3)[n % 6] * k / 2
        s.show(art(s, "star_s", k), t, b, x, y, enter="pop", enter_s=0.15, exit="fade", exit_s=0.4, z=20)
    ts = first(s, "stars", a, b, a + 1)
    s.glide(art(s, "star_s", k), [(ts, -2, Y(8)), (ts + 0.9, s.W + 2, Y(20))], z=26)
    s.twinkle(ts, b, (WHITE, SILVER), count=10, z=3)
    s.show(art(s, "alex_s", k), a, b, CX - 4 * k, Y(68), enter="bottom", enter_s=0.4, exit="fade", exit_s=0.4, z=22)
    s.show(art(s, "girl_s", k, flip=True), a, b, CX + 3 * k, Y(68), enter="bottom", enter_s=0.4, exit="fade",
           exit_s=0.4, z=22)
    ta = first(s, "arms", a, b)
    if ta:
        s.show(art(s, "heart", k), ta, b, CX, Y(56), enter="pop", enter_s=0.2, exit="fade", exit_s=0.3, z=26)
        s.ring(ta, CX, Y(60), ROSE, r=20, width=2, dur=0.6)
    return a, b


def lipstick(s, a, b):
    k = big(s)
    tl = first(s, "lipstick", a, b, a + 0.3)
    s.wash(a, b, (30, 0, 10), z=1, fade_in=0.3, fade_out=0.3)
    s.show(art(s, "lipstick", k), a, tl + 0.8, CX, Y(60), enter="bottom", enter_s=0.3, exit="fade", exit_s=0.3,
           z=20)
    lips = art(s, "lips", k)
    s.show(lips, tl, tl + 1.4, CX, Y(14), enter="pop", enter_s=0.25, z=24)
    s.glide(lips, [(tl + 1.4, CX, Y(14)), (b - 0.2, CX, Y(58))], z=24)
    for t in times(s, "cheek", a, b) + times(s, "right", a, b):
        s.ring(t, CX, Y(30), RED, r=24, width=3, dur=0.6)
    for t in times(s, "slick", a, b + 3) + times(s, "speak", a, b + 3):
        s.ring(t, CX, Y(40), PINK, r=18, width=2, dur=0.5)
    return a, b


def la_da(s, a, b):
    k = big(s)
    s.wash(a, b, NIGHT, z=1, fade_in=0.3, fade_out=0.3)
    for side in (3 * k, s.W - 3 * k):
        s.show(art(s, "cane", k, flip=side > CX), a, b, side, Y(64), enter="bottom", enter_s=0.4, exit="fade",
               exit_s=0.4, z=18)
    syll = [t for w, t, _ in s.cues.words if a <= t < b and w in ("la", "da")]
    for n, t in enumerate(syll):
        x = CX + (-5, 5)[n % 2] * k
        s.glide(art(s, "note", k), [(t, x, Y(70)), (t + 1.6, x + (2, -2)[n % 2], Y(6))], z=24)
    return a, b


def finale(s, a):
    end = s.cues.duration - 0.1
    k = big(s)
    s.wash(a, end, NIGHT, z=1, fade_in=0.5, fade_out=1.5)
    words = [t for w, t, _ in s.cues.words if a <= t < end]
    for n, t in enumerate(words):
        x = CX + ((n * 7) % 21 - 10) * k / 2
        y = Y(66) - ((n * 13) % 50) * Y(56) / 50
        s.show(art(s, "star_s", k), t, end, x, y, enter="pop", enter_s=0.15, exit="fade", exit_s=1.0, z=20)
    ts = times(s, "stars", a)
    top = ts[-1] if ts else end - 12
    s.show(art(s, "star", k), top, end, CX, Y(9), enter="pop", enter_s=0.3, exit="fade", exit_s=1.5, z=26)
    for k2, col in enumerate((GOLD, RED, WHITE, PINK)):
        s.ring(top + k2 * 0.15, CX, Y(9), col, r=36, width=3, dur=0.9)
    for n, t in enumerate(times(s, "pretty", a, end)):
        s.show(art(s, "heart", k), t, t + 1.0, CX + (-7, 7)[n % 2], Y(40), enter="pop", enter_s=0.15, exit="fade",
               exit_s=0.3, z=24)
    s.twinkle(top, end, (RED, WHITE, CREAM), count=20, z=3)
    return a, end


# ---- more scenes (user 2026-12-01 after v1: "can we add a few more scenes or images on the mega trees") - all kept
# out of the chorus candy-cane spans ('kiss' -> 'stars', pretty_tree_layers.py) so the candy-cane tree stays.

def gift_intro(s, a, b):
    """'oh, maybe I've been a fool': a present rises up the tree in a soft glow; on the first sung word its lid pops
    off and notes and hearts float out of it on each word (user: the microphone here 'doesnt look appropriate')."""
    k = big(s)
    s.wash(a, b, (16, 4, 8), z=1, fade_in=1.0, fade_out=0.4)
    s.twinkle(a, b, (GOLD, CREAM), count=6, z=3)
    box, lid = art(s, "gift_box", k), art(s, "gift_lid", k)
    gy = Y(52)
    ly = gy - 6.5 * k
    t_open = first(s, "oh", a, b, 5.3)
    s.glide(box, [(a + 0.3, CX, s.H + 10), (a + 3.0, CX, gy), (b, CX, gy)], z=20)
    s.glide(lid, [(a + 0.3, CX, s.H + 10 - 6.5 * k), (a + 3.0, CX, ly), (t_open, CX, ly)], z=21)
    s.glide(lid, [(t_open, CX, ly), (t_open + 0.5, CX + 3 * k, ly - Y(14)), (t_open + 1.0, CX + 6 * k, ly - Y(10)),
                  (t_open + 1.3, CX + 6 * k, ly - Y(10))], z=21)
    s.ring(t_open, CX, gy - 4 * k, GOLD, r=24, width=3, dur=0.6)
    s.wash(t_open, t_open + 0.25, (80, 60, 20), z=2, fade_out=0.2)
    for n, t in enumerate(t for _, t, _ in s.cues.words if t_open <= t < b):
        key = art(s, ("note", "heart", "note", "heart_p")[n % 4], k)
        s.glide(key, [(t, CX, gy - 5 * k), (t + 1.8, CX + (-9, 9)[n % 2] * k / 2, Y(4))], z=24)
    return a, b


def heart_beat(s, a, b):
    c = s.cues
    k = big(s)
    s.wash(a, b, (24, 0, 10), z=1, fade_in=0.4, fade_out=0.4)
    tg = first(s, "girl", a, b, a + 2)
    tbreak = first(s, "break", a, b, b - 4)
    heart = art(s, "heart", 2 * k)
    s.show(heart, tg, tbreak, CX, Y(36), enter="pop", enter_s=0.4, hits=c.beats_in(tg + 0.5, tbreak - 0.3)[::2],
           amp=2, z=20)
    # 'my habits I'd break for you': the heart shakes apart and comes back together
    s.glide(heart, [(tbreak, CX, Y(36)), (tbreak + 0.15, CX - 2, Y(36)), (tbreak + 0.3, CX + 2, Y(36)),
                    (tbreak + 0.45, CX - 2, Y(36)), (tbreak + 0.6, CX, Y(36))], z=20)
    s.ring(tbreak + 0.6, CX, Y(36), WHITE, r=20, width=3, dur=0.6, z=22)
    s.show(heart, tbreak + 0.6, b, CX, Y(36), enter=None, exit="fade", exit_s=0.4, z=20)
    for t in times(s, "amour", a, b) + times(s, "call", a, b):
        s.ring(t, CX, Y(36), PINK, r=24, width=2, dur=0.6)
    s.twinkle(a, b, (PINK, WHITE), count=6, z=3)
    return a, b


OPENER = [((RED, (110, 0, 10)), WHITE, "top"), (((20, 200, 60), (0, 80, 20)), GOLD, "left"),
          ((PINK, (120, 0, 60)), WHITE, "right")]


def chorus_open(s, n, a, b):
    """'pretty baby (pretty baby) / is it crazy (is it crazy)': the words drop down the tree."""
    (col, shade), col2, side = OPENER[n]
    s.wash(a, b, (10, 0, 6), z=1, fade_in=0.2, fade_out=0.3)
    pr = times(s, "pretty", a, b) + times(s, "baby", a, b)
    tp = first(s, "pretty", a, b, a + 0.3)
    tc = first(s, "crazy", a, b, a + 4)
    tk = first(s, "known", a, b, tc + 3)
    s.show(s.word("PRETTY", col, font=6, shade=shade), tp, tc, CX, Y(20), enter=side, enter_s=0.3, exit="fade",
           exit_s=0.2, z=24) if s.W >= 32 else s.show(s.word("PRETTY", col, font=5), tp, tc, CX, Y(20), enter=side,
                                                       enter_s=0.3, exit="fade", exit_s=0.2, z=24)
    s.show(s.word("BABY", col2, font=6, shade=shade), tp + 0.5, tc, CX, Y(34), enter=side, enter_s=0.3, exit="fade",
           exit_s=0.2, z=24)
    for t in sorted(pr):
        if t < tc:
            s.ring(t, CX, Y(28), col, r=24, width=2, dur=0.5)
    s.show(s.word("CRAZY", WHITE, font=6, shade=col), tc, tk, CX, Y(30), enter="pop", enter_s=0.3, exit="fade",
           exit_s=0.2, hits=s.cues.beats_in(tc + 0.4, tk - 0.3), amp=2, z=24)
    s.show(s.word("?", col2, font=6, shade=shade), tc + 0.5, tk, CX, Y(44), enter="pop", enter_s=0.2, exit="fade",
           exit_s=0.2, z=24)
    for side_x, fl in ((3 * big(s), False), (s.W - 3 * big(s), True)):      # candy canes slide in on 'known'
        s.show(art(s, "cane", big(s), flip=fl), tk, b, side_x, Y(50), enter="bottom", enter_s=0.4, exit="fade",
               exit_s=0.3, z=20)
    s.twinkle(tk, b, (WHITE, col), count=8, z=3)
    return a, b


def face_scene(s, a, b):
    c = s.cues
    k = big(s)
    s.wash(a, b, (14, 6, 10), z=1, fade_in=0.4, fade_out=0.4)
    te = first(s, "light", a, b, a + 0.5)
    ts = first(s, "smile", a, b, te + 4)
    tf = first(s, "five", a, b, ts + 1)
    td = first(s, "dancing", a, b, tf + 2)
    loc = art(s, "locket", k)                    # her portrait in a gold heart locket
    s.show(loc, te, tf, CX, Y(28), enter="pop", enter_s=0.4, exit="fade", exit_s=0.3,
           hits=c.bars_in(te + 0.6, tf - 0.4), amp=1, z=20)
    for t in c.bars_in(te + 0.5, tf):
        s.ring(t, CX, Y(28), GOLD, r=14 * k, width=1, dur=0.5, z=18)
    s.twinkle(te, tf, (GOLD, CREAM), count=6, z=3)
    for n, dx in enumerate((-9, 9)):             # 'perfect smile': hearts pop either side
        s.show(art(s, "heart_p", k), ts + n * 0.2, tf, CX + dx * k / 2 * (1.4 if k == 1 else 1), Y(46),
               enter="pop", enter_s=0.2, exit="fade", exit_s=0.3, z=22)
    # 'five-foot you' : she pops up at the foot of the tree, a head shorter than him
    girl, al = art(s, "girl"), art(s, "alex")
    s.show(girl, tf, b, CX + 6, Y(64), enter="pop", enter_s=0.3, exit="fade", exit_s=0.3,
           hits=c.beats_in(td, b - 0.4)[1::2], amp=2, z=20)
    s.show(al, tf + 0.5, b, CX - 6, Y(62), enter="left", enter_s=0.5, exit="fade", exit_s=0.3,
           hits=c.beats_in(td, b - 0.4)[::2], amp=2, z=20)
    for t in c.beats_in(td, b - 0.3)[::2]:
        s.ring(t, CX, Y(58), (PINK, GOLD)[int(t) % 2], r=12, width=2, dur=0.4)
    return a, b


def heart_rain(s, a, b):
    k = big(s)
    s.wash(a, b, (20, 0, 12), z=1, fade_in=0.3, fade_out=0.3)
    for n, t in enumerate(t for _, t, _ in s.cues.words if a <= t < b):
        x = CX + ((n * 9) % 19 - 9) * k / 2
        s.glide(art(s, ("heart", "heart_p")[n % 2], k), [(t, x, -6), (t + 2.2, x + (1, -1)[n % 2], s.H + 6)], z=22)
    tw = first(s, "weak", a, b)
    if tw:
        s.show(s.word("WEAK", PINK, font=6, shade=(110, 0, 50)), tw, b, CX, Y(40), enter="pop", enter_s=0.2,
               exit="fade", exit_s=0.2, z=26)
    return a, b


def moon_scene(s, a, b):
    k = big(s)
    s.wash(a, b, NIGHT, z=1, fade_in=0.3, fade_out=0.4)
    moon = art(s, "moon", 2 * k)
    s.glide(moon, [(a, CX + 4 * k, Y(70)), (a + 4, CX + 4 * k, Y(14)), (b, CX + 4 * k, Y(12))], z=18)
    s.twinkle(a, b, (WHITE, SILVER, CREAM), count=14, z=3)
    s.show(art(s, "alex_s", k), a + 1, b, CX - 4 * k, Y(68), enter="bottom", enter_s=0.4, exit="fade", exit_s=0.3,
           z=22)
    s.show(art(s, "girl_s", k, flip=True), a + 1, b, CX + 2 * k, Y(68), enter="bottom", enter_s=0.4, exit="fade",
           exit_s=0.3, z=22)
    for t in times(s, "arms", a, b) + times(s, "pretty", a, b):
        s.show(art(s, "heart", k), t, t + 1.4, CX - k, Y(56), enter="pop", enter_s=0.2, exit="fade", exit_s=0.3,
               z=26)
    return a, b


def snow_tree(s, a, b):
    k = big(s)
    s.wash(a, b, NIGHT, z=1, fade_in=0.3, fade_out=0.4)
    s.snow(a, b, count=8, speed=8, z=3)
    tree = art(s, "tree", 2 * k)
    s.show(tree, a, b, CX, Y(50), enter="bottom", enter_s=0.6, exit="fade", exit_s=0.4, z=18)
    for n, t in enumerate(t for _, t, _ in s.cues.words if a + 0.6 <= t < b):    # its lights come on per word
        s.ring(t, CX + ((n * 5) % 9 - 4) * k, Y(50) + ((n * 3) % 7 - 3) * k * 2, (RED, GOLD, WHITE, PINK)[n % 4],
               r=4 * k, width=1, dur=0.4, z=20)
    s.show(art(s, "star", k), a + 1.0, b, CX, Y(50) - 10 * k - 2, enter="pop", enter_s=0.3, exit="fade", exit_s=0.4,
           z=22)
    return a, b


def outro_lips(s, a, b):
    k = big(s)
    s.wash(a, b, (24, 0, 10), z=1, fade_in=0.3, fade_out=0.3)
    tl = first(s, "lipstick", a, b, a + 0.3)
    s.show(art(s, "lips", k), tl, b, CX, Y(20), enter="pop", enter_s=0.3, exit="fade", exit_s=0.4,
           hits=s.cues.beats_in(tl + 0.5, b - 0.5)[::2], amp=2, z=24)
    for n, t in enumerate(t for w, t, _ in s.cues.words if a <= t < b and w in ("la", "pretty", "baby")):
        x = CX + (-6, 6)[n % 2] * k
        s.glide(art(s, "note", k), [(t, x, Y(72)), (t + 1.8, x, Y(30))], z=22)
    return a, b


def build(s):
    global CX, SH
    CX, SH = s.W // 2, s.H
    s.windows = [gift_intro(s, 0.4, 9.6), balance(s), heart_beat(s, 18.6, 31.6),
                 chorus_open(s, 0, 38.1, 47.8), stars_scene(s, 55.4, 68.4), face_scene(s, 68.7, 81.4),
                 lipstick(s, 81.6, 86.4), heart_rain(s, 86.6, 94.6), chorus_open(s, 1, 94.8, 104.5),
                 moon_scene(s, 116.5, 125.1), la_da(s, 129.2, 135.2), chorus_open(s, 2, 136.5, 146.2),
                 snow_tree(s, 158.3, 166.9), outro_lips(s, 167.1, 176.2), finale(s, 181.6)]
    for a, b in s.windows:
        print(f"  scene {a:6.2f} - {b:6.2f}")

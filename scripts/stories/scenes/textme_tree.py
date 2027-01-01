"""Straight No Chaser feat. Kristen Bell 'Text Me Merry Christmas' - storybook scenes on the mega trees (--overlay).

    python matrix_scenes.py stories/scenes/textme_tree.py SEQ --model "AAA Mega Super Tree" --size 32x75 --overlay --out SEQ
    python matrix_scenes.py stories/scenes/textme_tree.py SEQ --model "AA Mega Tree" --size 28x50 --overlay --out SEQ

1. intro: the candlelit wall; a phone stands on the mantel between two flickering candles, its battery fills a bar
   at a time ('charge your phone') and the screen wakes on the last bar
2. hook 1: the phone fills the tree, chat bubbles stack up its screen - a new one on each sung line - TEXT pops on
   'text', a heart floats up the tree on each 'merry'
3. the text-message break: messages fly - her blue bubbles rise from the base, his green bubbles drop from the top,
   one per spoken line, a heart where they meet on 'love'
4. last hook run: a Christmas tree is drawn up the mega tree, its ornaments light a beat at a time, mistletoe on
   'mistletoe', hearts on 'love' / 'kiss'
5. finale: night, a gold star on top, a big heart with the glowing phone in it, MERRY / XMAS on the hooks, twinkle
(hook 2, the verses and the bridge are left to the shaders + textme_tree_layers)
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from textme_common import (BLUE, DEEP, GOLD, GREEN, NIGHT, RED, ROOM_BOT, ROOM_TOP, WHITE, art, big_phone,  # noqa: E402
                           choruses, flicker, sky, times)

PREFIX = "textme_tree"
CX, SH = 16, 75


def Y(v):
    return round(v * SH / 75)


def big(s):
    return 2 if s.H >= 70 else 1


def battery(s, n, k):
    """Battery icon k-scaled with n of 4 cells filled."""
    w, h = 7 * k, 12 * k

    def draw(d, im):
        d.rectangle([2 * k, 0, 5 * k - 1, k - 1], fill=(200, 200, 210, 255))
        d.rectangle([0, k, w - 1, h - 1], outline=(200, 200, 210, 255), width=k)
        for i in range(n):
            y1 = h - 1 - k - i * (2 * k + k // 2) - k
            col = (40, 220, 60, 255) if n < 4 else (60, 255, 90, 255)
            d.rectangle([2 * k, y1 - 2 * k + 1, w - 1 - 2 * k, y1], fill=col)
    return s.drawn(f"tm_batt{k}_{n}", w, h, draw)


def intro(s, a, b):
    k = big(s)
    s.pic(sky(s, "tm_room", ROOM_TOP, ROOM_BOT), a, b, s.W / 2, s.H / 2, fade_in=1.5, fade_out=0.4, z=1)
    mantel = Y(52)
    s.pic(s.drawn(f"tm_mantel{s.W}", s.W, 2 * k, lambda d, im: d.rectangle([0, 0, s.W - 1, 2 * k - 1],
                                                                          fill=(110, 60, 30, 255))),
          a, b, s.W / 2, mantel + k, fade_in=1.5, fade_out=0.4, z=4)
    c1, c2 = art(s, "candle", k), art(s, "candle2", k)
    ch = s.size(c1)[1]
    for x in (4 * k, s.W - 4 * k):
        flicker(s, [c1, c2] if x < CX else [c2, c1], a + 0.5, b, x, mantel - ch / 2, z=10, every=0.3)
    bars = s.cues.bars_in(a + 1, b - 0.5) or [a + 2]
    step = max(1, len(bars) // 5)
    marks = bars[::step][:4]
    by = mantel - ch - 6 * k - 2
    prev = a + 0.8
    for n, t in enumerate(marks):
        s.pic(battery(s, n, k), prev, t, CX, by, z=12)
        prev = t
    s.pic(battery(s, 4, k), prev, b, CX, by, z=12)
    s.ring(prev, CX, by, (60, 255, 90), r=10 * k, width=k, dur=0.6)
    s.show(art(s, "phone_msg", k), b - 2.0, b, CX, Y(20), enter="bottom", enter_s=0.4, exit="fade", exit_s=0.3,
           z=14)
    return a, b


def hook_phone(s, h):
    k = big(s)
    a, b = h["a"], h["z"]
    s.wash(a, b, (10, 8, 30), z=0, fade_in=0.4, fade_out=0.4)
    pw, ph = s.W - 4, s.H - Y(10)
    lines = sorted({round(t, 2) for t in [w0 for w0 in h["words"]]})
    starts = [lines[0]] if lines else []
    for t in lines[1:]:
        if t - starts[-1] > 2.2:
            starts.append(t)
    # a live chat: typing dots before each line, the message pops in at the bottom, the chat scrolls up one slot
    big_kw = dict(fade_in=0, fade_out=0, z=5)

    def frame(n, t0, t1, **kw):
        if t1 - t0 > 0.02:
            s.pic(big_phone(s, pw, ph, **kw), t0, t1, CX, s.H / 2, **{**big_kw, **({"fade_in": 0.4} if t0 == a
                                                                                    else {}),
                                                                   **({"fade_out": 0.4} if t1 == b else {})})
    marks = starts + [b]
    prev, n = a, 0
    for i, t in enumerate(marks):
        tt = max(prev, t - 1.2)                         # typing dots in the last 1.2 s before the line
        frame(n, prev, tt, bubbles=n)
        k3 = 0
        while tt < t - 0.01 and t < b:
            frame(n, tt, min(t, tt + 0.2), bubbles=n, typing=k3 % 3)
            tt += 0.2
            k3 += 1
        if t >= b:
            break
        n += 1
        frame(n, t, t + 0.15, bubbles=n, shift=0.0)    # pops in at the bottom...
        for j, f in enumerate((0.25, 0.5, 0.75)):       # ...then scrolls up
            frame(n, t + 0.15 + j * 0.08, t + 0.23 + j * 0.08, bubbles=n, shift=f)
        prev = min(t + 0.39, marks[i + 1])
    for n, t in enumerate(h["text"]):
        s.show(s.word("TEXT", (WHITE, GOLD)[n % 2], font=6, shade=(BLUE, DEEP)[n % 2]), t, t + 1.0, CX, Y(66),
               enter="pop", enter_s=0.1, exit="fade", exit_s=0.2, z=30)
    for t in h["merry"]:
        s.glide(art(s, "heart", k), [(t, CX, Y(60)), (t + 2.0, CX, Y(8))], z=28)
    return a, b


def messages(s, a, b):
    k = big(s)
    s.pic(sky(s, "tm_night", NIGHT, (20, 30, 80)), a, b, s.W / 2, s.H / 2, fade_in=0.6, fade_out=0.4, z=1)
    hers, his = art(s, "bub_l", k), art(s, "bub_r", k)
    # the spoken lines alternate him / her: green drops from the top, blue rises from the base
    lines = []
    for w0, t, _ in s.cues.words:
        if a <= t < b and (not lines or t - lines[-1] > 0.9):
            lines.append(t)
    for n, t in enumerate(lines):
        down = n % 2 == 0
        key = his if down else hers
        x = CX + (3 * k if down else -3 * k)
        y0, y1 = (-6, s.H / 2 - 4) if down else (s.H + 6, s.H / 2 + 4)
        s.glide(key, [(t - 0.3, x, y0), (t + 0.6, x, y1), (t + 1.4, x, y1)], z=20)
    for t in times(s, "love", a, b):
        s.show(art(s, "heart", 2 * k if k == 2 else 1), t, t + 1.2, CX, s.H / 2, enter="pop", enter_s=0.15,
               exit="fade", exit_s=0.3, z=26)
    return a, b


def tree_pic(s, w, h):
    def draw(d, im):
        tiers = 4
        for i in range(tiers):
            top = int(i * h * 0.22)
            bot = int(top + h * 0.34)
            half = int((w / 2) * (0.35 + 0.65 * (i + 1) / tiers))
            d.polygon([(w // 2, top), (w // 2 - half, bot), (w // 2 + half, bot)], fill=(0, 120, 35, 255))
        d.rectangle([w // 2 - max(1, w // 12), int(h * 0.88), w // 2 + max(1, w // 12), h - 1],
                    fill=(110, 60, 25, 255))
    return s.drawn(f"tm_xtree{w}x{h}", w, h, draw)


def xmas_tree(s, h):
    k = big(s)
    a, b = h["a"], h["z"]
    s.wash(a, b, (8, 6, 24), z=0, fade_in=0.5, fade_out=0.4)
    tw, th = s.W - 2, s.H - Y(8)
    top = Y(6)
    s.show(tree_pic(s, tw, th), a, b, CX, top + th / 2, enter="bottom", enter_s=1.2, exit="fade", exit_s=0.4, z=5)
    import random
    rnd = random.Random(7)
    cols = (RED, GOLD, BLUE, WHITE, (255, 120, 170))
    dot = {c: s.drawn(f"tm_orn{c[0]}{c[1]}{c[2]}{k}", k, k,
                      lambda d, im, cc=c: d.rectangle([0, 0, k - 1, k - 1], fill=cc + (255,))) for c in cols}
    for n, t in enumerate(s.cues.beats_in(a + 1.5, b - 0.5)):
        f = rnd.uniform(0.15, 0.85)
        y = top + th * f
        half = (tw / 2) * (0.3 + 0.6 * f) - k
        x = CX + rnd.uniform(-half, half)
        s.pic(dot[cols[n % len(cols)]], t, b, x, y, fade_out=0.4, z=8)
    s.show(art(s, "star", k), a + 1.5, b, CX, top + 3 * k, enter="pop", exit="fade", exit_s=0.4, z=12)
    for t in times(s, "mistletoe", a, b):
        s.show(art(s, "mistletoe", k), t, t + 2.5, CX, Y(30), enter="top", enter_s=0.3, exit="fade", exit_s=0.3,
               z=20)
    for t in times(s, "love", a, b) + times(s, "kiss", a, b):
        s.glide(art(s, "heart", k), [(t, CX, Y(56)), (t + 1.8, CX, Y(14))], z=22)
    return a, b


def finale(s, h):
    k = big(s)
    c = s.cues
    a = h["a"]
    end = c.duration - 0.1
    s.wash(a, end, NIGHT, z=0, fade_in=0.5)
    s.show(art(s, "star", k), a, end, CX, Y(7), enter="pop", exit="fade", exit_s=1.2, z=26)
    hk = 3 if k == 2 else 2
    heart = art(s, "heart", hk)
    s.show(heart, a + 0.5, end, CX, Y(34), enter="pop", enter_s=0.3, exit="fade", exit_s=1.0,
           hits=c.bars_in(a + 1, end), amp=k, z=10)
    s.show(art(s, "phone_msg", k), a + 1.0, end, CX, Y(56), enter="bottom", enter_s=0.4, exit="fade", exit_s=1.0,
           z=12)
    merry = times(s, "merry", a, end + 1)
    for n, t in enumerate(merry):
        x = times(s, "christmas", t, t + 1.5)
        t2 = x[0] if x else t + 0.5
        s.show(s.word("MERRY", (RED, GOLD)[n % 2], font=6, shade=DEEP), t, t2, CX, Y(20), enter="pop",
               enter_s=0.1, exit=None, z=30)
        s.show(s.word("XMAS", (GREEN, WHITE)[n % 2], font=6, shade=DEEP), t2, t2 + 1.2, CX, Y(20), enter="pop",
               enter_s=0.1, exit="fade", exit_s=0.3, z=30)
    s.twinkle(a, end, (WHITE, GOLD, RED, GREEN), count=18, z=4)
    return a, end


def build(s):
    global CX, SH
    CX, SH = s.W // 2, s.H
    ch = choruses(s)
    w = [intro(s, 0.4, ch[0]["a"]), hook_phone(s, ch[0])]
    w.append(messages(s, 82.6, 99.7))
    w.append(xmas_tree(s, ch[2]))
    w.append(finale(s, ch[3]))
    s.windows = sorted(w)
    for a, b in s.windows:
        print(f"  scene {a:6.2f} - {b:6.2f}")

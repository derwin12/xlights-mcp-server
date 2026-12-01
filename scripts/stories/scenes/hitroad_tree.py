"""2WEI 'Hit The Road Jack' - storybook scenes on the mega trees (--overlay; 32x75 AAA Super, 28x50 AA Mega Tree).

    python matrix_scenes.py stories/scenes/hitroad_tree.py F:/ShowFolderQA/2WEI-Hit-The-Road-Jack.xsq \
        --model "AAA Mega Super Tree" --size 32x75 --overlay --out ...

1. intro 'don't you come back no more': a lit doorway (narrow door, 14x40 / 7x20 - user: half as wide); it SLAMS shut on 'back' (white flash, the door shakes),
   NO above it, MORE below
2. the first hook: the road up the tree - Jack walks up it with his suitcase, shrinking into the distance, HIT /
   ROAD / JACK pop at the top on the words, the suitcase bounces after him on each 'hit'
3. 'what'd you say?': a big red '?' (scale 4 / 3) bouncing on the beats, rings on the words (no bubble - user)
4. the double hook 'no more, no more...': the suitcase tumbles down the tree, NO MORE flashes on each 'more'
5. the end: Jack's taxi drives up the road into an ember sunset under the stars
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from hitroad_common import CREAM, DEEP, EMBER, GOLD, RED, WHITE, art, choruses, times  # noqa: E402

PREFIX = "hitroad_tree"
CX, L, R, SH = 16, 8, 24, 75


def Y(v):
    return round(v * SH / 75)


def vword(s, text, t0, t1, x, ytop, color, shade=None, stagger=0.08, z=30):
    step = max(7, round(9 * s.H / 75))
    ytop = max(0, min(ytop, s.H - len(text) * step))
    for i, ch in enumerate(text):
        key = s.word(ch, color, font=6, shade=shade)
        s.show(key, t0 + i * stagger, t1, x, ytop + i * step + s.size(key)[1] / 2, enter="top", enter_s=0.25, z=z)


def road(s):
    W, H = s.W, s.H

    def draw(d, im):
        d.line([(1, H - 1), (W // 2 - 2, 0)], fill=(150, 150, 170, 255))
        d.line([(W - 2, H - 1), (W // 2 + 1, 0)], fill=(150, 150, 170, 255))
    return s.drawn(f"road{W}x{H}", W, H, draw)


def door_slam(s):
    t = times(s, "back", 0, 25)[0]
    t0, t1 = t - 1.6, t + 4.0
    ds = 2 if s.H >= 70 else 1
    s.show(art(s, "door_open_n", ds), t0, t, CX, Y(40), enter="fade", enter_s=0.5, z=22)
    s.hold(art(s, "door_closed_n", ds), t, t1 - 0.5, CX, Y(40), hits=[t + 0.05, t + 0.35], amp=2, fade_out=0.5, z=22)
    s.wash(t, t + 0.25, WHITE, z=40, fade_out=0.2)
    s.ring(t, CX, Y(40), EMBER, r=26, width=3, dur=0.6)
    more = times(s, "more", t, t + 4)
    no = times(s, "no", t, t + 4)
    s.show(s.word("NO", WHITE, font=6, shade=RED), no[0] if no else t + 0.6, t1, CX, Y(11), enter="top", z=30)
    s.show(s.word("MORE", GOLD, font=6, shade=DEEP), more[0] if more else t + 1.0, t1, CX, Y(68), enter="bottom",
           z=30)
    return t0, t1


def walk_away(s, h):
    c = s.cues
    t0, t1 = h["a"], h["z"]
    s.pic(road(s), t0, t1, CX, s.H / 2, fade_in=0.4, fade_out=0.4, z=8)
    dash = s.drawn("dash_v", 1, 3, lambda d, im: d.line([(0, 0), (0, 2)], fill=(255, 210, 40, 255)))
    for b in c.beats_in(t0, t1 - 0.6)[::2]:
        s.glide(dash, [(b, CX, s.H + 2), (b + 1.2, CX, Y(12))], z=9)
    jack = art(s, "jack", 2)
    s.pic(jack, t0, t1 - 0.4, CX, Y(62), to=(CX, Y(18)), scale=(100, 30), fade_out=0.4, z=22)
    for k, t in enumerate(h["hits"]):                     # the suitcase is thrown after him on each 'hit'
        x = (L, R)[k % 2]
        s.glide(art(s, "suitcase_s", 2), [(t, x, s.H + 4), (t + 0.5, x + (2 if k % 2 == 0 else -2), Y(40)),
                                          (t + 1.0, CX, Y(30)), (t + 1.3, CX, Y(30))], z=24)
    words = [("HIT", times(s, "hit", t0, t1), WHITE, RED), ("ROAD", times(s, "road", t0, t1), GOLD, DEEP),
             ("JACK", times(s, "jack", t0, t1), EMBER, DEEP)]
    for text, ts, col, sh in words:
        for t in ts:
            key = s.word(text, col, font=6, shade=sh)
            s.show(key, t, t + 1.2, CX, Y(6), enter="pop", enter_s=0.2, exit="fade", exit_s=0.2, z=30)
    return t0, t1


def what_say(s):
    t = times(s, "what", 60, 75)[0]
    t0, t1 = t - 0.3, t + 3.5
    # user: the speech bubble read as a white blob - just a big red '?' bouncing on the beats
    q = s.word("?", RED, font=6, scale=4 if s.H >= 70 else 3, shade=DEEP, off=(1, 1))
    s.show(q, t0, t1, CX, Y(34), enter="pop", hits=c_beats(s, t, t1), amp=3, exit="fade", z=26)
    for k, tw in enumerate(times(s, "", t, t + 1.6)[:3]):
        s.ring(tw, CX, Y(34), (GOLD, EMBER, WHITE)[k], r=24, width=2, dur=0.5)
    return t0, t1


def c_beats(s, a, b):
    return s.cues.beats_in(a + 0.3, b - 0.4)


def no_more(s, h):
    mores = [t for t in h["mores"] if t > h["a"] + 2][:4]
    t0, t1 = mores[0] - 0.6, mores[-1] + 2.0
    s.glide(art(s, "suitcase", 2), [(t0, CX, -10), (t1 - 0.6, CX + 2, Y(64)), (t1, CX + 2, Y(64))], z=20)
    for k, t in enumerate(mores):
        no = s.word("NO", WHITE, font=6, shade=RED)
        more = s.word("MORE", (GOLD, EMBER)[k % 2], font=6, shade=DEEP)
        y = Y((14, 30, 46, 22)[k % 4])
        s.show(no, t - 0.25, t + 0.9, CX, y, enter="pop", enter_s=0.15, exit="fade", exit_s=0.2, z=30)
        s.show(more, t, t + 1.1, CX, y + 9, enter="pop", enter_s=0.15, exit="fade", exit_s=0.2, z=30)
        s.ring(t, CX, y + 4, RED, r=20, width=2, dur=0.5)
    return t0, t1


def finale(s):
    c = s.cues
    end = c.duration - 0.1
    t0 = times(s, "what", 190)[0] - 0.5 if times(s, "what", 190) else end - 10
    s.pic(road(s), t0, end, CX, s.H / 2, fade_in=0.5, z=8)
    s.show(art(s, "sun", 2), t0, end, CX, Y(10), enter="top", enter_s=1.0, exit="fade", exit_s=1.5, z=12)
    s.twinkle(t0, end, (WHITE, GOLD, CREAM), count=14, z=2)
    s.glide(art(s, "taxi", 2), [(t0 + 0.5, CX, s.H + 6), (end - 1.5, CX, Y(20)), (end, CX, Y(16))], z=22)
    for t in times(s, "hit", t0) + times(s, "road", t0):
        s.ring(t, CX, Y(12), EMBER, r=18, width=2, dur=0.6)
    return t0, end


def build(s):
    global CX, L, R, SH
    CX, L, R, SH = s.W // 2, s.W // 4, s.W - s.W // 4, s.H
    ch = choruses(s)
    s.windows = [door_slam(s), walk_away(s, ch[0]), what_say(s), no_more(s, ch[2]), finale(s)]
    for a, b in s.windows:
        print(f"  scene {a:6.2f} - {b:6.2f}")

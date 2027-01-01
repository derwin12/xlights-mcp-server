"""Justin Bieber 'Baby' - the three windows, each its own story, a picture per part of the song.

    python matrix_scenes.py stories/scenes/baby_windows.py SEQ --model "Window Frame-Upper-1 Matrix" --size 13x27 --out SEQ
    python matrix_scenes.py stories/scenes/baby_windows.py SEQ --model "Window Frame-Upper-3 Matrix" --size 17x27 --out SEQ
    python matrix_scenes.py stories/scenes/baby_windows.py SEQ --model "Matrix Seeds" --size 28x41 --out SEQ

  Upper-1 (tall, narrow)  intro: the neon guitar sign of the video's walk, flickering on the beats / verses: his dog
          tag swinging on its chain / pre: notes rising / chorus: hearts stacking up on each 'baby' / rap: the
          13 candles lit one per beat / outro: the moon and falling snow
  Upper-3  intro: a pin standing, knocked down on each 'oh' run / verses: the escalator rolling / pre: the alarm
          clock ringing (the bad dream) / chorus: the boy and girl, a heart floating up on 'mine' / rap: the calendar
          flipping to the weekend / outro: a present, its bow hopping
  Seeds    intro: the bowling lanes, a ball rolling down / verses: the grey diamond backdrop of the video, the
          ring on 'ring' / pre: the heart, cracking on 'broke' / 'pieces' / chorus: 'BABY' in neon over the
          diamonds / rap: the playground swing, then the star / outro: a Christmas tree with presents
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import baby_common as B  # noqa: E402
from baby_common import (GOLD, GREEN, ICE, LANE, LAV, NAVY, NIGHT, PINK, RED, SILVER, WHITE, art, calendar,  # noqa: E402
                         clock, diamonds, escalator, half_heart, lanes, sky, swing, times)


def model_arg():
    return sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else ""


MODEL = model_arg()
KIND = "u1" if "Upper-1" in MODEL else "u3" if "Upper-3" in MODEL else "seeds"
PREFIX = f"bb_win_{KIND}"
BACK = {"intro": (NIGHT, (10, 30, 90)), "verse": (NIGHT, (40, 20, 80)), "pre": ((20, 6, 40), (70, 20, 90)),
        "chorus": ((40, 0, 10), (10, 30, 20)), "rap": ((30, 20, 0), (60, 20, 60)), "outro": (NIGHT, NAVY)}


def runs():
    """[(kind, part name, a, b)]"""
    return [(B.KIND[n], n, a, b) for n, (a, b) in B.PARTS]


def frames(s, a, b, step, make, x, y, z=10):
    t, k = a, 0
    while t < b - 0.03:
        t1 = min(b, t + step)
        s.pic(make(k), t, t1, x, y, fade_in=0.25 if k == 0 else 0, fade_out=0.25 if t1 >= b else 0, z=z)
        t, k = t1, k + 1


def beat_frames(s, a, b, make, x, y, z=10):
    pts = [a] + list(s.cues.beats_in(a + 0.1, b))
    for k, (p, q) in enumerate(zip(pts, pts[1:] + [b])):
        if q - p > 0.05:
            s.pic(make(k), p, q, x, y, fade_in=0.25 if k == 0 else 0, fade_out=0.25 if q >= b else 0, z=z)


# ---------------------------------------------------------------- Upper-1 (13x27)

def u1(s, kind, name, a, b):
    W, H = s.W, s.H
    if kind == "intro":
        g = art(s, "bb_guitar", 1)
        beats = s.cues.beats_in(a + 0.5, b - 0.3)
        s.pic(g, a + 0.3, b - 0.2, W / 2, H / 2, fade_in=0.4, fade_out=0.3, z=10)
        for t in beats[::3]:                                # the neon flickers
            s.pic(art(s, "bb_guitar", 1, recolor={"F": "P", "Y": "C"}), t, t + 0.15, W / 2, H / 2, z=11)
    elif kind == "verse":
        tag = art(s, "bb_tag", 1)
        th = s.size(tag)[1]
        beats = s.cues.beats_in(a + 0.3, b - 0.3)
        pts = [(a + 0.3, W / 2, 2 + th / 2)] + [(t, W / 2 + (1.5 if k % 2 else -1.5), 2 + th / 2)
                                                for k, t in enumerate(beats)] + [(b - 0.3, W / 2, 2 + th / 2)]
        s.glide(tag, pts, z=10)
        s.twinkle(a, b, (SILVER, ICE), count=3, z=3)
    elif kind == "pre":
        nt = art(s, "bb_note", 1)
        for j, t in enumerate(s.cues.bars_in(a + 0.2, b - 2.0)):
            x = W / 2 + (j % 3 - 1) * 2
            s.glide(nt, [(t, x, H + 5), (t + 2.5, x, -6)], z=10)
    elif kind == "chorus":
        hs = art(s, "bb_heart", 1)
        bb = times(s, "baby", a, b)
        for j, t in enumerate(bb):
            slot = j % 3
            if slot == 0:
                grp_end = bb[j + 3] - 0.1 if j + 3 < len(bb) else b - 0.2
            s.show(hs, t - 0.05, grp_end, W / 2, H - 5 - slot * 9, enter="pop", exit="fade", exit_s=0.2, z=10 + slot)
    elif kind == "rap":
        st = art(s, "bb_star", 1)
        pd = (times(s, "pound", a, b) or [b - 13])[0]
        for j, t in enumerate(s.cues.bars_in(a + 0.2, pd - 2.6)):     # stars rising ('starstruck')
            s.glide(st, [(t, W / 2, H + 5), (t + 2.4, W / 2, -6)], z=10)
        s.show(art(s, "bb_heart", 1), pd - 0.3, b - 0.3, W / 2, H / 2, enter="pop", exit="fade",
               hits=s.cues.beats_in(pd, b - 0.6), amp=2, z=10)
        s.twinkle(a, b, (GOLD, WHITE), count=3, z=3)
    elif kind == "outro":
        s.show(art(s, "bb_moon", 1), a + 0.2, b - 0.2, W / 2, 6, enter="fade", exit="fade", z=10)
        s.snow(a, b, count=4, speed=8, z=4)


# ---------------------------------------------------------------- Upper-3 (17x27)

def u3(s, kind, name, a, b):
    W, H = s.W, s.H
    if kind == "intro":
        pin = art(s, "bb_pin", 2)
        ohs = times(s, "oh", a, b)
        hits = [ohs[0], ohs[-1]] if ohs else [a + 5, b - 2]
        t0 = a + 0.3
        for hit in hits:
            s.pic(pin, t0, hit, W / 2, H / 2 + 2, fade_in=0.3, z=10)
            s.pic(pin, hit, hit + 0.5, W / 2, H / 2 + 2, to=(W + 8, H / 2 - 4), z=10)
            s.ring(hit, W / 2, H / 2, WHITE, r=14, width=1, dur=0.5, z=12)
            t0 = hit + 0.8
    elif kind == "verse":
        frames(s, a, b, 0.2, lambda k: escalator(s, W, H, (k % 4) / 4), W / 2, H / 2, z=8)
    elif kind == "pre":
        def ringing(k):
            return clock(s, 13, (k % 60) / 60, 0.1 + k / 720, face=WHITE, rim=RED)
        beat_frames(s, a, b, ringing, W / 2 + (0 if True else 1), H / 2, z=10)
        for t in times(s, "dream", a, b) + times(s, "wake", a, b):
            for k in range(6):
                s.pic(ringing(k), t + k * 0.08, t + k * 0.08 + 0.08, W / 2 + (1 if k % 2 else -1), H / 2, z=11)
    elif kind == "chorus":
        lk = art(s, "bb_couple", 1)
        s.show(lk, a + 0.3, b - 0.3, W / 2, H / 2, enter="top", exit="fade", hits=times(s, "baby", a, b)[::3],
               amp=1, z=10)
        for t in times(s, "mine", a, b):
            s.ring(t, W / 2, H / 2, PINK, r=13, width=1, dur=0.6, z=12)
            s.pic(art(s, "bb_heart", 1), t, t + 1.4, W / 2, H / 2 + 1, to=(W / 2, -6), z=13)
    elif kind == "rap":
        wk = (times(s, "weekend", a, b) or [b - 3])[0]
        t, k = a + 0.3, 0
        while t < b - 0.3:                               # a day a bar, racing to the weekend on 'weekend'
            step = 0.3 if t >= wk - 0.4 else max(0.4, (wk - 0.4 - a) / 5)
            day = min(6, k) if t < wk - 0.4 else min(6, 4 + int((t - wk + 0.4) / 0.3))
            t1 = min(b - 0.3, t + step)
            s.pic(calendar(s, 15, 14, day), t, t1, W / 2, H / 2, fade_in=0.3 if k == 0 else 0, z=10)
            t, k = t1, k + 1
    elif kind == "outro":
        s.show(art(s, "bb_gift", 1), a + 0.2, b - 0.2, W / 2, H - 6, enter="bottom", exit="fade",
               hits=s.cues.beats_in(a + 0.6, b - 0.6), amp=1, z=10)
        s.twinkle(a, b, (RED, GREEN, WHITE), count=5, z=4)


# ---------------------------------------------------------------- Seeds (28x41)

def seeds(s, kind, name, a, b):
    W, H = s.W, s.H
    if kind == "intro":
        s.pic(lanes(s, W, H), a + 0.2, b - 0.2, W / 2, H / 2, fade_in=0.4, fade_out=0.4, z=4)
        pins = art(s, "bb_pin", 1)
        for x in (W / 2 - 4, W / 2, W / 2 + 4):
            s.pic(pins, a + 0.2, b - 0.2, x, 7, fade_in=0.4, fade_out=0.4, z=6)
        ball = art(s, "bb_ball", 1)
        for t in s.cues.bars_in(a + 0.3, b - 2.0)[::2]:
            s.pic(ball, t, t + 1.8, W / 2 + 6, H + 5, to=(W / 2, 12), z=8)
            s.ring(t + 1.8, W / 2, 7, WHITE, r=10, width=1, dur=0.4, z=9)
    elif kind == "verse":
        beat_frames(s, a, b, lambda k: diamonds(s, W, H, k / 4), W / 2, H / 2, z=4)
        for t in times(s, "ring", a, b + 2):
            s.show(art(s, "ring", 2), t - 0.1, min(b + 1.5, t + 2.2), W / 2, H / 2, enter="pop", exit="fade", z=10)
            s.twinkle(t, t + 2.2, (WHITE, GOLD), count=8, z=11)
        for t in times(s, "love", a, b) + times(s, "together", a, b):
            s.show(art(s, "bb_heart", 2), t - 0.05, t + 1.6, W / 2, H / 2, enter="pop", exit="fade", z=10)
    elif kind == "pre":
        brk = (times(s, "broke", a, b + 1) + times(s, "pieces", a, b))[:1]
        t = brk[0] if brk else b - 2
        Lh, Rh = half_heart(s, "l", 2), half_heart(s, "r", 2)
        lw = s.size(Lh)[0]
        s.pic(Lh, a + 0.3, t, W / 2 - lw / 2, H / 2, fade_in=0.4, z=10)
        s.pic(Rh, a + 0.3, t, W / 2 + lw / 2, H / 2, fade_in=0.4, z=10)
        s.pic(Lh, t, min(b, t + 2.5), W / 2 - lw / 2, H / 2, to=(W / 2 - lw / 2 - 3, H + 8), z=10)
        s.pic(Rh, t, min(b, t + 2.5), W / 2 + lw / 2, H / 2, to=(W / 2 + lw / 2 + 3, H + 10), z=10)
        for t in times(s, "dream", a, b):
            s.show(art(s, "bb_moon", 2), t - 0.4, t + 1.6, W / 2 - 4, H / 2 - 4, enter="fade", exit="fade", z=10)
            s.pic(art(s, "bb_zz", 1), t, t + 1.6, W / 2 + 5, H / 2 + 6, to=(W / 2 + 7, H / 2 - 6), fade_out=0.3, z=11)
        for k, d in enumerate(times(s, "down", a, b)):
            s.pic(art(s, "bb_down", 2), d, d + 0.6, W / 2, -8, to=(W / 2, H + 8), z=12)
    elif kind == "chorus":
        beat_frames(s, a, b, lambda k: diamonds(s, W, H, k / 4, key="diac"), W / 2, H / 2, z=4)
        bb = times(s, "baby", a, b)
        # BA over BY at double size (user 2026-12-17: one line of BABY was too small on the 28x41 Seeds)
        top = [s.word("BA", PINK, 2, shade=WHITE, off=(1, 1), font=6), s.word("BA", ICE, 2, shade=LANE, off=(1, 1), font=6)]
        bot = [s.word("BY", PINK, 2, shade=WHITE, off=(1, 1), font=6), s.word("BY", ICE, 2, shade=LANE, off=(1, 1), font=6)]
        if bb:
            hh = s.size(top[0])[1]
            for keys, y in ((top, H / 2 - hh / 2 - 1), (bot, H / 2 + hh / 2 + 1)):
                s.flash(keys, bb, W / 2, y, z=10, end=min(b - 0.2, bb[-1] + 0.8))
    elif kind == "rap":
        pg = (times(s, "playground", a, b) or [a + 18])[0]
        frames(s, a + 0.3, pg + 2.5, 0.3, lambda k: swing(s, W - 2, H - 6, [-.8, -.4, 0, .4, .8, .4, 0, -.4][k % 8]),
               W / 2, H / 2 + 2, z=10)
        s.show(art(s, "bb_star", 2), pg + 2.6, b - 0.2, W / 2, H / 2, enter="pop", exit="fade",
               hits=s.cues.beats_in(pg + 3.0, b - 0.5), amp=1, z=10)
        s.twinkle(pg + 2.6, b, (GOLD, WHITE, PINK), count=8, z=4)
    elif kind == "outro":
        s.show(art(s, "bb_tree", 2), a + 0.3, b - 0.2, W / 2, H / 2 + 2, enter="bottom", exit="fade", z=8)
        for j, x in enumerate((5, W - 5)):
            s.show(art(s, "bb_gift", 1), a + 0.6 + 0.3 * j, b - 0.2, x, H - 4, enter="bottom", exit="fade", z=10)
        s.snow(a, b, count=5, speed=8, z=4)


def build(s):
    fn = {"u1": u1, "u3": u3, "seeds": seeds}[KIND]
    end = s.cues.duration - 0.2
    for kind, name, a, b in runs():
        a, b = max(a, 0.3), min(b, end)
        if b - a < 0.6:
            continue
        top, bot = BACK[kind]
        s.pic(sky(s, f"bbw{kind}", top, bot), a, b, s.W / 2, s.H / 2, fade_in=0.4, fade_out=0.4, z=1)
        fn(s, kind, name, a, b)
    s.windows = [(0.0, s.cues.duration)]
    _ = (LAV,)

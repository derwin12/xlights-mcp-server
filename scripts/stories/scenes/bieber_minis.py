"""Justin Bieber 'Megamix' - Matrix-mini-left / Matrix-mini-right (25x24 each) as one stage: two windows that play
catch, a game per song of the megamix (things fly from one window into the other).

    python matrix_scenes.py stories/scenes/bieber_minis.py SEQ --model "Matrix-mini-left,Matrix-mini-right" --out SEQ

  intro  notes float across both windows on the beats
  wdym   a question mark bounces back and forth like a ball, jumping big on every 'mean'
  waun   a phone in each window, message bubbles flying from one to the other
  aatw   the plane looping through both windows past the clouds
  bab    beach-ball volley over the pool, one hit per beat
  bf     a heart passed from the rose (left) to the ring (right) on the bars
  hook   winged hearts flying across on 'alive', the rocket launching on 'fly', stars
  stl    hearts rising in both windows, cupid's arrow shot across into the right window's heart on 'love'
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bieber_common as BC  # noqa: E402
from bieber_common import (BLOND, CYAN, MINT, NIGHT, PINK, PLUM, STAGE, SUIT, WHITE, YELLOW, art,  # noqa: E402
                           beachball, rolling, sky, times)

PREFIX = "jb_minis"
L, R = "Matrix-mini-left", "Matrix-mini-right"
BACK = {"hook": (NIGHT, (40, 4, 70)), "wdym": ((0, 30, 40), SUIT), "waun": (NIGHT, PLUM),
        "aatw": ((20, 100, 200), (140, 210, 240)), "bab": ((255, 120, 140), (255, 200, 150)),
        "bf": ((50, 12, 30), (24, 6, 14)), "stl": ((70, 0, 40), (20, 0, 20)), "outro": (NIGHT, (30, 6, 50))}


def song_runs():
    out = []
    for name, (a, b) in BC.PARTS:
        sg = BC.SONG[name]
        if out and out[-1][0] == sg:
            out[-1] = (sg, out[-1][1], b)
        else:
            out.append((sg, a, b))
    return out


def build(s):
    c = s.cues
    end = c.duration - 0.2
    sl, sr = s.on(L), s.on(R)
    both = (sl, sr)
    W, H = sl.W, sl.H
    SW = s.W
    y0 = s.center(L)[1] - H / 2                    # top of the windows on the stage
    xl, xr = s.center(L)[0], s.center(R)[0]
    frame = None
    for sg, a, b in song_runs():
        a, b = max(a, 0.3), min(b, end)
        if b - a < 0.3:
            continue
        top, bot = BACK[sg]
        for st in both:
            st.pic(sky(st, f"m{sg}", top, bot), a, b, W / 2, H / 2, fade_in=0.4, fade_out=0.4, z=1)
            if frame is None:
                frame = st.drawn("jb_mframe", W, H, lambda d, im: d.rectangle([0, 0, W - 1, H - 1],
                                                                              outline=PINK + (255,)))
            st.pic(frame, a, b, W / 2, H / 2, fade_in=0.4, fade_out=0.4, z=30)

        if sg == "hook" and a < 5:
            nt = art(s, "note", 1)
            for j, t in enumerate(c.beats_in(a + 0.3, b - 2.0)):
                y = y0 + 6 + (j * 5) % (H - 10)
                s.pic(nt, t, t + 2.0, -3, y, to=(SW + 3, y - 3), z=10)
            for st in both:
                st.twinkle(a, b, (PINK, CYAN), count=3, z=2)
        elif sg == "hook":
            for st in both:
                st.twinkle(a, b, (WHITE, YELLOW), count=5, z=2)
            rk = art(sl, "rocket", 1)
            rw, rh = sl.size(rk)
            for t in times(s, "fly", a, b)[:1]:
                sl.pic(rk, a + 0.3, t, W / 2, H - rh / 2, fade_in=0.4, z=10)
                sl.pic(rk, t, t + 1.4, W / 2, H - rh / 2, to=(W / 2, -rh / 2), z=10)
                sr.show(art(sr, "star", 1), t + 1.0, t + 3.0, W / 2, H / 2, enter="pop", exit="fade", z=10)
            al = times(s, "alive", a, b)
            wh = art(s, "wingheart", 1)
            ww, whh = s.size(wh)
            for t in [x for j, x in enumerate(al) if j == 0 or x - al[j - 1] > 4]:
                s.pic(wh, t - 0.1, t + 2.6, -ww / 2, y0 + H / 2, to=(SW + ww / 2, y0 + H / 2 - 4), z=12)
        elif sg == "wdym":
            qm = art(s, "qmark", 1, recolor={"W": "B"})
            beats = c.beats_in(a + 0.1, b - 0.2)
            means = times(s, "mean", a, b + 0.3)
            for k, (p, q) in enumerate(zip(beats, beats[1:])):
                x0, x1 = (xl, xr) if k % 2 == 0 else (xr, xl)
                high = any(p - 0.3 <= m < q for m in means)
                peak = y0 + (2 if high else 9)
                s.glide(qm, [(p, x0, y0 + H - 6), ((p + q) / 2, (x0 + x1) / 2, peak), (q, x1, y0 + H - 6)], z=12)
            for m in means:
                for st in both:
                    st.ring(m, W / 2, H / 2, BLOND, r=14, width=1, dur=0.5, z=14)
        elif sg == "waun":
            for st in both:
                st.show(art(st, "phone", 1), a + 0.3, b - 0.3, W / 2, H / 2 + 2, enter="bottom", exit="fade", z=8)
            bub = s.drawn("jb_bubble", 7, 5, lambda d, im: (d.rectangle([0, 0, 6, 3], fill=(255, 255, 255, 255)),
                                                            d.point((1, 4), fill=(255, 255, 255, 255)),
                                                            [d.point((x, 2), fill=PINK + (255,)) for x in (1, 3, 5)]))
            for k, t in enumerate(c.beats_in(a + 0.8, b - 1.5)[::2]):
                x0, x1 = (xl, xr) if k % 2 == 0 else (xr, xl)
                s.glide(bub, [(t, x0, y0 + 9), (t + 0.6, (x0 + x1) / 2, y0 + 3), (t + 1.2, x1, y0 + 9)], z=12)
        elif sg == "aatw":
            cl = art(s, "cloud", 1)
            for j in range(2):
                y = y0 + 4 + j * 9
                s.pic(cl, a + j * 2, b, -6 + j * 20, y, to=(SW + 6, y), fade_out=0.4, z=4)
            pl = art(s, "plane", 1)
            pw, ph = s.size(pl)
            t, j = a + 0.3, 0
            while t < b - 2.5:
                y = y0 + 8 + (j % 3) * 5
                s.pic(pl, t, t + 2.4, -pw / 2, y, to=(SW + pw / 2, y), z=10)
                t, j = t + 3.0, j + 1
        elif sg == "bab":
            for st in both:
                rolling(st, a, b, W / 2, H - 3, W, 6, deep=(0, 110, 170), light=MINT, key="mpool", z=5)
            beats = c.beats_in(a + 0.2, b - 0.3)
            for k, (p, q) in enumerate(zip(beats, beats[1:])):
                x0, x1 = (xl, xr) if k % 2 == 0 else (xr, xl)
                bb = beachball(s, 7, (k % 8) / 8)
                s.glide(bb, [(p, x0, y0 + H - 10), ((p + q) / 2, (x0 + x1) / 2, y0 + 3), (q, x1, y0 + H - 10)],
                        z=12)
        elif sg == "bf":
            sl.show(art(sl, "rose", 1), a + 0.3, b - 0.3, W / 2, H / 2 + 4, enter="bottom", exit="fade", z=8)
            sr.show(art(sr, "ring", 1), a + 0.3, b - 0.3, W / 2, H / 2 + 4, enter="pop", exit="fade", z=8)
            hs = art(s, "heart", 1, recolor={"P": "R"})
            for t in c.bars_in(a + 0.6, b - 1.4):
                s.glide(hs, [(t, xl, y0 + 7), (t + 0.6, (xl + xr) / 2, y0 + 2), (t + 1.2, xr, y0 + 7)], z=12)
        elif sg == "stl":
            for st, col in ((sl, "P"), (sr, "R")):
                hs = art(st, "heart", 1, recolor={"P": col})
                for j, t in enumerate(c.beats_in(a + 0.3, b - 1.6)[::2]):
                    x = 6 + (j * 7) % (W - 10)
                    st.glide(hs, [(t, x, H + 4), (t + 1.6, x, -4)], z=10)
            for t in times(s, "love", a, b)[:1]:
                ar = art(s, "arrow", 1)
                aw, ah = s.size(ar)
                s.pic(ar, t - 0.4, t + 0.4, -aw / 2, y0 + H / 2, to=(xr - 3, y0 + H / 2), z=14)
                sr.show(art(sr, "heart", 2, recolor={"P": "R"}), t + 0.3, t + 3.0, W / 2, H / 2, enter="pop",
                        exit="fade", z=13)
        else:
            for st in both:
                st.twinkle(a, b, (STAGE, WHITE), count=3, z=2)
    s.windows = [(0.0, c.duration)]

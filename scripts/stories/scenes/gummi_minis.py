"""Gummibar 'Ring The Bells' - Matrix-mini-left / -right (25x24 each) as one stage: two gingerbread men next door
to each other doing what the song says.

    python matrix_scenes.py stories/scenes/gummi_minis.py SEQ --model "Matrix-mini-left,Matrix-mini-right" --out SEQ

  intro   a lollipop spinning in each window
  v1/pre  they jump on every 'jump' / 'up', arms out on 'down', dance on the beats in between
  hooks   they dance; a little gold bell hops over the wall between them on every 'ding', a flash on 'hey'
  v2      reach up on 'reach' / 'stretch' / 'touch' / 'sky', a star thrown over the wall on 'star', clap on 'shake',
          stomp, sway on 'dance', lean on 'turn'
  br      a snowball thrown across the wall per 2 bars, step left on 'left', right on 'right', clap on 'clap',
          touch toes on 'toes', wave on 'wiggle'
  outro   both wave, out
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gummi_common as C  # noqa: E402
from gummi_common import (GOLD, GREEN, ICE, LEMON, PINK, PURPLE, RAINBOW, SNOW, WHITE, bars, beats, bell, first,
                          frames, gingerbread, lollipop, part, star5, times)  # noqa: E402

PREFIX = "gummi_minis"
L, R = "Matrix-mini-left", "Matrix-mini-right"

POSE = {"jump": "up", "up": "up", "down": "down", "reach": "up", "stretch": "up", "touch": "up", "sky": "up",
        "high": "up", "shake": "clap", "clap": "clap", "stomp": "down", "toes": "toes", "wiggle": "wave",
        "wave": "wave", "left": "left", "right": "right", "turn": "left", "yell": "up"}


def build(s):
    c = s.cues
    end = c.duration - 0.2
    sl, sr = s.on(L), s.on(R)
    both = (sl, sr)
    W, H = sl.W, sl.H
    y0 = s.center(L)[1] - H / 2
    xl, xr = s.center(L)[0], s.center(R)[0]
    GH = 21

    # coloured frame per part
    for name, (a, b) in C.PARTS:
        a, b = max(a, 0.15), min(b, end)
        col = C.COLS[name][0]
        fr = sl.drawn(f"g_mf{col[0]}{col[1]}{col[2]}", W, H,
                      lambda d, im: d.rectangle([0, 0, W - 1, H - 1], outline=col + (255,)))
        for st in both:
            st.pic(fr, a, b, W / 2, H / 2, z=30, fade_in=0.3, fade_out=0.3)

    # intro: lollipops
    a, b = part("intro")
    frames(sl, lambda k: lollipop(s, 13, k / 12, (PINK, WHITE)), a + 0.4, b, W / 2, H / 2, step=0.1, z=20)
    frames(sr, lambda k: lollipop(s, 13, -k / 12, (GREEN, WHITE)), a + 0.4, b, W / 2, H / 2, step=0.1, z=20)

    # the men: a pose per cue word, dance on the beats otherwise
    a0 = part("v1")[0]
    cues = sorted((t, p) for w, p in POSE.items() for t in times(s, w, a0, end))
    bts = beats(s, a0, end)
    marks = sorted(set([a0, end] + [t for t, _ in cues] + [t + 0.35 for t, _ in cues] + bts))
    marks = [t for t in marks if a0 <= t <= end]
    for i, (p, q) in enumerate(zip(marks, marks[1:])):
        if q - p < 0.03:
            continue
        hit = [pz for t, pz in cues if t <= p + 0.01 < t + 0.35]
        nb = sum(1 for t in bts if t <= p + 0.01)
        for j, st in enumerate(both):
            if hit:
                pz = hit[-1]
            else:
                pz = ("left", "right")[(nb + j) % 2]
            dx = -1 if pz == "left" else 1 if pz == "right" else 0
            dy = -3 if hit and pz == "up" else 0
            st.pic(gingerbread(s, GH, pz), p, q, W / 2 + dx, H - GH / 2 - 1 + dy, z=20)

    # hooks: a bell hops over the wall on 'ding', flash on 'hey'
    for name in ("ch1", "ch2", "ch3"):
        a, b = part(name)
        bk = bell(s, 8)
        for k, t in enumerate(times(s, "ding", a, b) + times(s, "bells", a, b)):
            x0, x1 = (xl, xr) if k % 2 == 0 else (xr, xl)
            s.glide(bk, [(t, x0, y0 + 6), (t + 0.2, (x0 + x1) / 2, y0 + 2), (t + 0.4, x1, y0 + 6)], z=26)
        for t in times(s, "hey", a, b):
            for st in both:
                st.wash(t, t + 0.12, WHITE, z=34, fade_out=0.08)
        for st in both:
            st.twinkle(a, b, RAINBOW[:6], count=4, steps=12, z=2)

    # v2: a star thrown over the wall on 'star'
    a, b = part("v2")
    t = first(s, "star", a, b, 51.46)
    s.glide(star5(s, 7), [(t - 0.4, xl, y0 + 12), (t, (xl + xr) / 2, y0 + 1), (t + 0.4, xr, y0 + 4),
                          (t + 2.0, xr, y0 + 4)], z=26)
    for st in both:
        st.twinkle(a, b, (LEMON, WHITE), count=3, z=1)

    # bridge: snowballs across the wall, snow falling
    a, b = part("br")
    ball = sl.drawn("g_snowball", 4, 4, lambda d, im: d.ellipse([0, 0, 3, 3], fill=SNOW + (255,)))
    for k, t in enumerate(bars(s, a, b)[::2]):
        x0, x1 = (xl, xr) if k % 2 == 0 else (xr, xl)
        s.glide(ball, [(t, x0, y0 + 12), (t + 0.4, (x0 + x1) / 2, y0 + 3), (t + 0.8, x1, y0 + 12)], z=26)
    for st in both:
        st.snow(a, b, count=4, speed=8, z=1)

    # pre-choruses: rainbow bars rising behind them
    for name in ("pre1", "pre2"):
        a, b = part(name)
        for st in both:
            for k, t in enumerate(beats(s, a, b)):
                rc = RAINBOW[k % len(RAINBOW)]
                st.morph(t, t + 0.45, ((0, H - 1), (W - 1, H - 1)), ((0, 0), (W - 1, 0)), [rc, rc], head=2,
                         duration=70, z=3)

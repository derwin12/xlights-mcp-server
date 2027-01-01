"""Gene Autry 'Frosty The Snowman' - Matrix-mini-left / Matrix-mini-right (25x24 each), one snowy yard across both.

    python matrix_scenes.py stories/scenes/gaf_minis.py SEQ --model "Matrix-mini-left,Matrix-mini-right" --out SEQ

  verse 1     the kids on the left (hopping on the bars), the snowman being built on the right - plain snowballs,
              the face arrives on 'button'
  the magic   the hat drops on him on 'hat'; he dances on the beats; on 'play' a snowball flies across the gap
  break       a snowball fight: balls fly back and forth across the gap on the bars
  the sun     the sun rises over the right window on 'sun'
  running     on 'running' Frosty (with his broom) and the kids run from the left window into the right; the little
              car rolls in on 'traffic' and the STOP paddle pops up on 'stop'
  goodbye     the kids wave on the left, Frosty waves on the right; a heart on 'cry'
  finale      everyone dances on the beats; footprints march across both windows on the 'thump's; Frosty walks off
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from gaf_common import (BREAK, FINAL, GOODBYE, MAGIC, MUSTARD, VERSE2, art, frosty, sky, snowfield,  # noqa: E402
                        times)

PREFIX = "gaf_minis"
L, R = "Matrix-mini-left", "Matrix-mini-right"
DUSK = ((60, 100, 150), (170, 200, 230))


def first(s, word, a, b, default):
    return (times(s, word, a, b) or [default])[0]


def build(s):
    c = s.cues
    end = c.duration - 0.1
    sl, sr = s.on(L), s.on(R)
    W, H = sl.W, sl.H
    gy = H - 4                                           # ground line
    both = (sl, sr)
    for st in both:
        st.pic(sky(st, "gaf_minisky", *DUSK), 0.3, end, W / 2, H / 2, fade_in=1.0, fade_out=1.5, z=1)
        st.pic(snowfield(st, "gaf_minisnow", rows=4), 0.3, end, W / 2, H - 2, fade_in=1.0, fade_out=1.5, z=2)
        st.snow(0.5, end, count=2, speed=6, z=3)
    kids = [art(sl, f"kid{k}", 1) for k in (1, 2, 3)]
    kw, kh = sl.size(kids[0])
    ky = gy - kh / 2
    plain = frosty(sr, 0.9, hat=False, face=False, scarf=False)
    fw, fh = sr.size(plain)
    fy = gy - fh / 2 + 1
    nohat = frosty(sr, 0.9, hat=False)
    fr = frosty(sr, 0.9)
    frl = frosty(sl, 0.9)

    # verse 1: kids on the left, the snowman built on the right
    a, b = 1.0, MAGIC[0]
    for k, kid in enumerate(kids):
        sl.show(kid, a + k * 0.4, b, 5 + k * 7, ky, enter="bottom", hits=c.bars_in(a + 2, b)[k % 2::2], amp=2, z=8)
    button = first(s, "button", a, b, 13.0)
    sr.pic(plain, a + 1.0, button, W / 2, fy, fade_in=0.8, z=8)
    hat_t = first(s, "hat", MAGIC[0], MAGIC[1], 31.8)
    sr.pic(nohat, button, hat_t, W / 2, fy, z=8)
    sr.ring(button, W / 2, fy - fh * 0.25, (240, 130, 40), r=6, width=1, dur=0.4, z=10)

    # the magic: the hat drops, he dances; a snowball across the gap on 'play'
    a, b = MAGIC
    hat = art(sr, "hat", 1)
    hw, hh = sr.size(hat)
    sr.glide(hat, [(hat_t - 0.8, W / 2, -hh), (hat_t, W / 2, fy - fh / 2 + hh / 2 - 1)], z=10)
    sr.ring(hat_t, W / 2, fy, MUSTARD, r=14, width=2, dur=0.6, z=11)
    sr.show(fr, hat_t, b, W / 2, fy, enter=None, hits=c.beats_in(hat_t + 0.4, b - 0.3), amp=1, z=8)
    for k, kid in enumerate(kids):
        sl.show(kid, a, b, 5 + k * 7, ky, enter=None, hits=c.beats_in(a + 0.2, b)[k % 2::2], amp=2, z=8)
    ball = art(sl, "ball", 1)
    play = first(s, "play", a, b, 47.0)
    sl.glide(ball, [(play - 0.5, 12, ky - 3), (play, W + 4, 6)], z=12)
    sr.glide(ball, [(play, -4, 6), (play + 0.5, W / 2, fy - 3)], z=12)
    sr.ring(play + 0.5, W / 2, fy - 3, (246, 249, 255), r=5, width=1, dur=0.3, z=12)

    # the instrumental: a snowball fight across the gap
    a, b = BREAK
    for k, kid in enumerate(kids):
        sl.pic(kid, a, b, 5 + k * 7, ky, z=8)
    sr.show(fr, a, b, W / 2, fy, enter=None, hits=c.bars_in(a, b)[::2], amp=1, z=8)
    for k, t in enumerate(c.bars_in(a + 1.0, b - 1.5)[::2]):
        if k % 2 == 0:
            sl.glide(ball, [(t, 12, ky - 3), (t + 0.5, W + 4, 5)], z=12)
            sr.glide(ball, [(t + 0.5, -4, 5), (t + 1.0, W / 2 - 2, fy - 4)], z=12)
        else:
            sr.glide(ball, [(t, W / 2 - 3, fy - 4), (t + 0.5, -4, 5)], z=12)
            sl.glide(ball, [(t + 0.5, W + 4, 5), (t + 1.0, 12, ky - 3)], z=12)

    # the sun over the right window, then the run into the village
    a, b = VERSE2
    sun_t = first(s, "sun", a, b, 97.8)
    sun = art(sr, "sun", 1)
    run = first(s, "running", a, b, first(s, "run", a, b, 111.3))
    sr.glide(sun, [(sun_t - 0.5, W - 2, -8), (sun_t + 0.8, W - 2, 3), (run, W - 2, 3), (run + 1.0, W - 2, -8)], z=4)
    for k, kid in enumerate(kids):
        sl.pic(kid, a, run, 5 + k * 7, ky, z=8)
    sr.pic(fr, a, run, W / 2, fy, z=8)
    broom = art(sr, "broom", 1)
    sr.show(broom, first(s, "broom", a, b, 109.0), run, W / 2 + 8, gy - 6, enter="right", z=9)
    # the parade: Frosty leads from the left window into the right, the kids behind him
    dur = 3.2
    sl.glide(frl, [(run, -fw, fy), (run + dur, W + fw, fy)], z=9)
    sr.glide(fr, [(run + dur * 0.55, -fw, fy), (run + dur * 1.2, W / 2 - 3, fy)], z=9)
    for k, kid in enumerate(kids):
        t0 = run + 0.6 + k * 0.5
        sl.glide(kid, [(t0, -kw, ky), (t0 + dur, W + kw, ky)], z=8)
        sr.glide(kids[k], [(t0 + dur * 0.55, -kw, ky), (t0 + dur * 1.6, W + kw, ky)], z=10)
    park = run + dur * 1.2
    sr.pic(fr, park, b, W / 2 - 3, fy, z=8)
    traffic = first(s, "traffic", a, b, 120.9)
    car = art(sl, "car", 1)
    cw, chh = sl.size(car)
    sl.glide(car, [(traffic, -cw, gy - chh / 2), (traffic + 1.6, W / 2, gy - chh / 2), (b, W / 2, gy - chh / 2)], z=9)
    stop = first(s, "stop", a, b, 126.9)
    sr.show(art(sr, "stop", 1), stop - 0.1, b, W - 5, 6, enter="pop", exit="fade", z=12)

    # goodbye: waves on both sides, a heart on 'cry'
    a, b = GOODBYE[0], FINAL[0]
    for k, kid in enumerate(kids):
        sl.show(kid, a, b, 5 + k * 7, ky, enter="bottom", hits=c.beats_in(a + 0.5, b)[k % 3::3], amp=2, z=8)
    sr.show(fr, a, b, W / 2, fy, enter="fade", hits=c.bars_in(a + 0.5, b), amp=2, z=8)
    cry = first(s, "cry", a, b, 136.2)
    for st in both:
        st.show(art(st, "heart", 1), cry, cry + 3.0, W / 2, 5, enter="pop", exit="fade", z=12)

    # finale: dancing, footprints across both windows on the thumps, Frosty walks off
    a, b = FINAL[0], end
    thumps = times(s, "thump", a, b)
    leave = first(s, "hill", a, b, b - 3.0)
    for k, kid in enumerate(kids):
        sl.show(kid, a, b, 5 + k * 7, ky, enter=None, exit="fade", exit_s=1.0, hits=c.beats_in(a, b)[k % 2::2],
                amp=2, z=8)
    sr.show(fr, a, leave, W / 2, fy, enter=None, hits=c.beats_in(a, leave)[::2], amp=2, z=8)
    sr.glide(fr, [(leave, W / 2, fy), (leave + 2.5, W + fw, fy - 3)], z=8)
    foot = art(sl, "foot", 1)
    n = max(1, len(thumps))
    for k, t in enumerate(thumps):
        x = 2 + (2 * W) * k / n
        st, xx = (sl, x) if x < W else (sr, x - W)
        st.pic(foot, t, b, xx, gy + (1 if k % 2 else -1), fade_out=0.6, z=6)

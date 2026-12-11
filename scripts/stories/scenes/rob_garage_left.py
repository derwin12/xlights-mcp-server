"""Boney M. 'Rivers of Babylon' - the garage door without the video (since 2026-12-11 the video plays on
Garage Left, so this runs on Matrix Garage Right 66x44, sprites drawn 2x; 48x27 still works). This door is the river itself, flowing all song, its far bank changing with the song.

    python matrix_scenes.py stories/scenes/rob_garage_left.py SEQ --model "Matrix Garage Right" --size 66x44 --overlay --out SEQ

  intro    dawn on the river, the sun rising behind the far bank
  hooks    day: palms on the far bank; the stepped tower rises there on 'babylon'; the far city with a star on
           'zion'; rain from a cloud on 'wept'
  verse    night: the tower dark against the stars, the moon on the water
  break    the fishermen's boat crossing, fish jumping
  bridge   still night water, candle lanterns floating down the river one per bar
  outro    the sunset on the river
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rob_common as RC  # noqa: E402
from rob_common import NIGHT, SUN, WHITE, art, sky, stars_bg, sunset, times, water  # noqa: E402

PREFIX = "rob_garage_left"


def build(s):
    c = s.cues
    W, H = s.W, s.H
    end = c.duration - 0.2
    SC = 2 if W >= 60 else 1                              # sprite scale: 2x on the 66x44 door
    RIV = round(9 * H / 27)                               # river band height
    bank_y = H - RIV                                      # far bank sits on this line
    # the river, all song
    t, k = 0.3, 0
    while t < end - 0.05:
        q = min(end, t + 0.15)
        s.pic(water(s, W, RIV, (k % 12) / 12, key="gw"), t, q, W / 2, H - RIV / 2, fade_in=0.5 if k == 0 else 0,
              fade_out=0.6 if q >= end else 0, z=5)
        t, k = q, k + 1
    bank = s.drawn(f"rob_bank{W}", W, 3, lambda d, im: d.rectangle([0, 0, W - 1, 2], fill=(72, 152, 24, 255)))
    palm = art(s, "palm", SC)
    pw, ph = s.size(palm)
    for n, (a, b) in RC.PARTS:
        a, b = max(a, 0.3), min(b, end)
        if b - a < 0.5:
            continue
        night = n.startswith("v") or n.startswith("br")
        if n == "intro":
            s.pic(sunset(s, W, bank_y, key="gss"), a, b, W / 2, bank_y / 2, fade_in=0.8, fade_out=0.4, z=1)
            sun = art(s, "sun", SC)
            s.pic(sun, a, b, W / 2, bank_y, to=(W / 2, 7), z=2)
        elif n == "outro":
            s.pic(sunset(s, W, bank_y, key="gss"), a, b, W / 2, bank_y / 2, fade_in=0.8, fade_out=0.6, z=1)
            s.pic(art(s, "sun", SC), a, b, W / 2, 8 * SC, to=(W / 2, bank_y), z=2)
        elif night:
            s.pic(stars_bg(s, W, bank_y, seed=3), a, b, W / 2, bank_y / 2, fade_in=0.5, fade_out=0.4, z=1)
            s.pic(art(s, "moon", SC), a, b, W - 7 * SC, 6 * SC, fade_in=0.5, fade_out=0.4, z=2)
        else:
            s.pic(sky(s, "gday", (10, 60, 140), (80, 170, 210), h=bank_y), a, b, W / 2, bank_y / 2, fade_in=0.4,
                  fade_out=0.4, z=1)
        s.pic(bank, a, b, W / 2, bank_y - 1.5, fade_in=0.4, fade_out=0.4, z=3)
        if n.startswith("ch") or n.startswith("inst"):
            for x in (4, W - 5):
                s.pic(palm, a, b, x, bank_y - 3 - ph / 2 + 1, fade_in=0.4, fade_out=0.4, z=4)
        if n.startswith("v"):
            tw = art(s, "tower", SC, recolor={"D": "d"})
            tw_w, tw_h = s.size(tw)
            s.pic(tw, a, b, W / 2 - 6, bank_y - 3 - tw_h / 2 + 1, fade_in=0.5, fade_out=0.4, z=4)
        if n.startswith("inst"):
            bt = art(s, "boat", SC)
            bw, bh = s.size(bt)
            s.pic(bt, a, b, -bw / 2, H - RIV - bh / 2 + 2, to=(W + bw / 2, H - RIV - bh / 2 + 2), z=7)
            fish = art(s, "fish", SC)
            for j, t in enumerate(c.bars_in(a + 0.4, b - 0.8)):
                x = 8 + (j * 11) % (W - 16)
                s.glide(fish, [(t, x, H + 3), (t + 0.35, x + 4, H - RIV - 2), (t + 0.7, x + 8, H + 3)], z=6)
        if n.startswith("br"):
            cd = art(s, "candle", SC)
            cw, chh = s.size(cd)
            for t in c.bars_in(a + 0.2, b - 2.0):
                s.pic(cd, t, min(b, t + 6.0), -cw / 2, H - RIV / 2 - chh / 2 + 2,
                      to=(W + cw / 2, H - RIV / 2 - chh / 2 + 2), z=7)
            s.twinkle(a, b, (SUN,), count=4, z=2)
    # hook moments on the far bank
    tw = art(s, "tower", SC)
    tw_w, tw_h = s.size(tw)
    for t in times(s, "babylon"):
        if RC.part_of(t).startswith("ch"):
            y = bank_y - 3 - tw_h / 2 + 1
            s.pic(tw, t - 0.1, t + 0.5, W / 2, bank_y + tw_h / 2, to=(W / 2, y), z=4)
            s.pic(tw, t + 0.5, t + 2.4, W / 2, y, fade_out=0.4, z=4)
    ct = art(s, "city", SC)
    cw2, ch2 = s.size(ct)
    st = art(s, "star", 1)
    sx, sy = (W / 2 + 14, 6) if SC == 1 else (W / 2 + 5.5, bank_y - 3 - ch2 + 5)   # 2x: between dome and spire
    for t in times(s, "zion"):
        s.show(ct, t - 0.2, t + 2.6, W / 2, bank_y - 3 - ch2 / 2 + 1, enter="fade", exit="fade", z=4)
        s.show(st, t + 0.2, t + 2.6, sx, sy, enter="pop", exit="fade", z=9)
        s.ring(t + 0.2, sx, sy, SUN, r=16 * SC, width=1, dur=0.8, z=10)
    cl = art(s, "cloud", SC)
    dr = art(s, "drop", SC)
    for t in times(s, "wept"):
        s.show(cl, t - 0.1, t + 2.6, W / 2, 5 * SC, enter="left", exit="fade", z=8)
        for j in range(12):
            tj = t + 0.3 + 0.15 * j
            x = W / 2 - 5 + (j * 3) % 11
            s.glide(dr, [(tj, x, 8), (tj + 0.6, x, H - RIV)], z=8)
    s.windows = [(0.0, c.duration)]

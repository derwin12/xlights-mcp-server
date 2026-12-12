"""Boney M. 'Rivers of Babylon' - Matrix - 2R (48x32): the whole-song story of the video's shore; Matrix - 1L (48x32,
the singing face): scenes only in the gaps where nobody sings (>= 3 s; the face is set to the sung spans).

    python matrix_scenes.py stories/scenes/rob_matrices.py SEQ --model "Matrix - 2R" --size 48x32 --overlay --out SEQ
    python matrix_scenes.py stories/scenes/rob_matrices.py SEQ --model "Matrix - 1L" --size 48x32 --overlay --out SEQ

  2R  intro   the schooner sails in at dawn
      hooks   in turn: the stage (two steel drums hopping on the beats between palms, notes rising, a ring of light
              on every 'babylon'); the river (the schooner crossing, fish jumping); the far city with its star
              bursting on 'zion'
      verse   the night shore under the moon: the stepped tower; chains snap on 'captivity', the lyre on 'sing'
      break   the market: the fruit basket and the drums, hibiscus flowers popping on the bars
      bridge  candlelight: three candles, a heart on 'heart', stars on 'tonight'
      outro   the sunset; the schooner sails away
  1L  gaps    the sea with the schooner / the drums / the fruit basket / the sunset, in turn
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rob_common as RC  # noqa: E402
from rob_common import (HIB, NIGHT, SUN, WHITE, art, sky, stars_bg, sunset, times, water)  # noqa: E402

PREFIX = "rob_matrices"


def sung_gaps(c, min_gap=3.0):
    """[(a, b)] stretches of >= min_gap s with no sung word (intro and outro included)."""
    ts = sorted((t, max(e or 0, t + 0.2)) for _, t, e in c.words)
    out, last = [], 0.3
    for a, b in ts:
        if a - last >= min_gap:
            out.append((last + 0.2, a - 0.3))
        last = max(last, b)
    if c.duration - 0.2 - last >= min_gap:
        out.append((last + 0.3, c.duration - 0.2))
    return out


def sea_floor(s, a, b, h=6, key="mxw"):
    W, H = s.W, s.H
    t, k = a, 0
    while t < b - 0.05:
        q = min(b, t + 0.2)
        s.pic(water(s, W, h, (k % 12) / 12, key=key), t, q, W / 2, H - h / 2, fade_in=0.3 if k == 0 else 0,
              fade_out=0.3 if q >= b else 0, z=4)
        t, k = q, k + 1


def sc_sea(s, c, a, b):
    W, H = s.W, s.H
    s.pic(sky(s, "mxday", (10, 60, 140), (80, 170, 210)), a, b, W / 2, H / 2, fade_in=0.3, fade_out=0.3, z=1)
    sea_floor(s, a, b)
    bt = art(s, "boat", 1)
    bw, bh = s.size(bt)
    s.pic(bt, a, b, -bw / 2, H - 6 - bh / 2 + 1, to=(W + bw / 2, H - 6 - bh / 2 + 1), z=6)
    fish = art(s, "fish", 1)
    for j, t in enumerate(c.bars_in(a + 0.4, b - 0.8)):
        x = 8 + (j * 13) % (W - 16)
        s.glide(fish, [(t, x, H + 3), (t + 0.35, x + 4, H - 12), (t + 0.7, x + 8, H + 3)], z=5)
    s.pic(art(s, "sun", 1), a, b, W - 8, 7, fade_in=0.4, fade_out=0.3, z=2)


def sc_stage(s, c, a, b):
    W, H = s.W, s.H
    s.pic(sky(s, "mxstage", NIGHT, (30, 20, 70)), a, b, W / 2, H / 2, fade_in=0.3, fade_out=0.3, z=1)
    floor = s.drawn(f"rob_stagefl{W}", W, 3, lambda d, im: d.rectangle([0, 0, W - 1, 2], fill=(150, 92, 44, 255)))
    s.pic(floor, a, b, W / 2, H - 1.5, fade_in=0.3, fade_out=0.3, z=3)
    palm = art(s, "palm", 1)
    pw, ph = s.size(palm)
    s.pic(palm, a, b, pw / 2, H - 3 - ph / 2, fade_in=0.3, fade_out=0.3, z=4)
    s.pic(art(s, "palm", 1, flip=True), a, b, W - pw / 2, H - 3 - ph / 2, fade_in=0.3, fade_out=0.3, z=4)
    dr = art(s, "drum", 1)
    dw, dh = s.size(dr)
    beats = c.beats_in(a + 0.3, b - 0.4)
    for j, x in enumerate((W / 2 - 8, W / 2 + 8)):
        s.hold(dr, a, b, x, H - 3 - dh / 2, hits=beats[j::2], amp=2, fade_in=0.3, fade_out=0.3, z=6)
    nt = art(s, "note", 1)
    for j, t in enumerate(beats[::2]):
        x = W / 2 + (j % 3 - 1) * 6
        s.glide(nt, [(t, x, H - 14), (t + 1.4, x + (3 if j % 2 else -3), -4)], z=8)
    for t in times(s, "babylon", a, b):
        s.ring(t, W / 2, H - 10, SUN, r=22, width=2, dur=0.7, z=9)
        s.ring(t + 0.15, W / 2, H - 10, HIB, r=16, width=1, dur=0.6, z=9)


def sc_city(s, c, a, b):
    W, H = s.W, s.H
    s.pic(stars_bg(s, W, H, seed=11), a, b, W / 2, H / 2, fade_in=0.3, fade_out=0.3, z=1)
    hill = s.drawn(f"rob_mhill{W}", W, 10, lambda d, im: d.ellipse([-8, 0, W + 7, 19], fill=(36, 90, 12, 255)))
    s.pic(hill, a, b, W / 2, H - 5, fade_in=0.3, fade_out=0.3, z=3)
    ct = art(s, "city", 1)
    cw, chh = s.size(ct)
    s.show(ct, a, b, W / 2, H - 9 - chh / 2, enter="bottom", exit="fade", z=4)
    st = art(s, "star", 1)
    zs = times(s, "zion", a, b) or [a + (b - a) / 2]
    for t in zs:
        s.show(st, t - 0.05, min(b, t + 2.5), W / 2, 6, enter="pop", exit="fade", z=10)
        s.ring(t, W / 2, 6, SUN, r=18, width=1, dur=0.8, z=11)
    s.twinkle(a, b, (SUN, WHITE), count=4, z=2)


def sc_night(s, c, a, b):
    W, H = s.W, s.H
    s.pic(stars_bg(s, W, H, seed=5), a, b, W / 2, H / 2, fade_in=0.3, fade_out=0.3, z=1)
    sea_floor(s, a, b, key="mxn")
    tw = art(s, "tower", 1)
    tw_w, tw_h = s.size(tw)
    s.pic(tw, a, b, W / 2 + 6, H - 6 - tw_h / 2, fade_in=0.5, fade_out=0.3, z=3)
    s.pic(art(s, "moon", 1), a, b, 8, 7, fade_in=0.5, fade_out=0.3, z=2)
    ch = art(s, "chain", 1)
    for t in times(s, "captiv", a, b) + times(s, "wicked", a, b):
        s.pic(ch, t, t + 0.6, W / 2, 10, z=8)
        hw = art(s, "chainL", 1)
        s.pic(hw, t + 0.6, t + 1.4, W / 2 - 4, 10, to=(W / 2 - 20, 18), z=8)
        s.pic(hw, t + 0.6, t + 1.4, W / 2 + 4, 10, to=(W / 2 + 20, 18), z=8)
        s.ring(t + 0.6, W / 2, 10, WHITE, r=12, width=1, dur=0.5, z=9)
    ly = art(s, "lyre", 1)
    for t in times(s, "sing", a, b) + times(s, "song", a, b):
        s.show(ly, t - 0.05, min(b, t + 1.8), 12, 12, enter="pop", exit="fade", z=7)


def sc_market(s, c, a, b):
    W, H = s.W, s.H
    s.pic(sky(s, "mxmkt", (20, 90, 170), (120, 190, 220)), a, b, W / 2, H / 2, fade_in=0.3, fade_out=0.3, z=1)
    ground = s.drawn(f"rob_sand{W}", W, 4, lambda d, im: d.rectangle([0, 0, W - 1, 3], fill=(232, 196, 120, 255)))
    s.pic(ground, a, b, W / 2, H - 2, fade_in=0.3, fade_out=0.3, z=3)
    bk = art(s, "basket", 1)
    bw, bh = s.size(bk)
    beats = c.beats_in(a + 0.3, b - 0.4)
    s.hold(bk, a, b, 9, H - 4 - bh / 2, hits=beats[1::4], amp=1, fade_in=0.3, fade_out=0.3, z=5)
    dr = art(s, "drum", 1)
    dw, dh = s.size(dr)
    s.hold(dr, a, b, W - 10, H - 4 - dh / 2, hits=beats[::2], amp=2, fade_in=0.3, fade_out=0.3, z=5)
    hb = art(s, "hibiscus", 1)
    for j, t in enumerate(c.bars_in(a + 0.3, b - 1.0)):
        x = W / 2 + ((j * 7) % 15 - 7)
        s.show(hb, t, min(b, t + 1.2), x, 8 + (j % 3) * 3, enter="pop", exit="fade", z=7)
    s.pic(art(s, "sun", 1), a, b, W / 2, 6, fade_in=0.4, fade_out=0.3, z=2)


def sc_candles(s, c, a, b):
    W, H = s.W, s.H
    s.pic(sky(s, "mxcand", NIGHT, (40, 14, 40)), a, b, W / 2, H / 2, fade_in=0.4, fade_out=0.4, z=1)
    cd = art(s, "candle", 1)
    cw, chh = s.size(cd)
    for x in (W / 2 - 14, W / 2, W / 2 + 14):
        s.pic(cd, a, b, x, H - 1 - chh / 2, fade_in=0.6, fade_out=0.4, z=4)
    s.twinkle(a, b, (SUN,), count=4, z=2)
    hr = art(s, "heart", 1)
    for t in times(s, "heart", a, b):
        s.show(hr, t - 0.05, min(b, t + 2.0), W / 2, 9, enter="pop", exit="fade", hits=c.beats_in(t + 0.4, t + 1.6),
               amp=1, z=8)
        s.ring(t, W / 2, 9, HIB, r=14, width=1, dur=0.7, z=9)
    for t in times(s, "tonight", a, b):
        s.twinkle(t, min(b, t + 2.0), (WHITE, SUN), count=10, z=3)


def sc_sunset(s, c, a, b):
    W, H = s.W, s.H
    s.pic(sunset(s, W, H, key="mxss"), a, b, W / 2, H / 2, fade_in=0.6, fade_out=0.6, z=1)
    sea_floor(s, a, b, key="mxs")
    bt = art(s, "boat", 1, flip=True)
    bw, bh = s.size(bt)
    s.pic(bt, a, b, W + bw / 2, H - 6 - bh / 2 + 1, to=(-bw / 2, H - 6 - bh / 2 + 1), z=6)
    s.pic(art(s, "palm", 1), a, b, 6, H - 6 - 6, fade_in=0.6, fade_out=0.6, z=5)


def build(s):
    c = s.cues
    end = c.duration - 0.2
    wins = []
    if s.model == "Matrix - 1L":
        kinds = [sc_sea, sc_stage, sc_market, sc_sunset]
        for k, (a, b) in enumerate(sung_gaps(c)):
            fn = sc_sunset if b >= end - 0.5 else kinds[k % len(kinds)]
            fn(s, c, a, b)
            wins.append((a, b))
        s.windows = wins
        return
    hook_scenes = [sc_stage, sc_sea, sc_city]
    nh = 0
    for n, (a, b) in RC.PARTS:
        a, b = max(a, 0.3), min(b, end)
        if b - a < 0.5:
            continue
        if n == "intro":
            sc_sea(s, c, a, b)
        elif n.startswith("ch"):
            if b - a > 25:                                # a long hook: two scenes, cut on a bar
                mid = min(c.bars_in(a + (b - a) / 2 - 1, b) or [(a + b) / 2])
                hook_scenes[nh % len(hook_scenes)](s, c, a, mid)
                hook_scenes[(nh + 1) % len(hook_scenes)](s, c, mid, b)
            else:
                hook_scenes[nh % len(hook_scenes)](s, c, a, b)
            nh += 1
        elif n.startswith("v"):
            sc_night(s, c, a, b)
        elif n.startswith("inst"):
            sc_market(s, c, a, b)
        elif n.startswith("br"):
            sc_candles(s, c, a, b)
        else:
            sc_sunset(s, c, a, b)
        wins.append((a, b))
    s.windows = wins

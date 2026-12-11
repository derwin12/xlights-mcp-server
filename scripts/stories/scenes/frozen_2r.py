"""'Do You Want to Build a Snowman?' - Matrix - 2R (48x32): Arendelle from the outside, a place per part of the film.

    python matrix_scenes.py stories/scenes/frozen_2r.py SEQ --model "Matrix - 2R" --size 48x32 --out SEQ

  playing   the castle on the fjord on a snowy day (sage roofs); the snowman appears in front on 'snowman', snow
  alone     the castle gates swing shut; snow keeps falling
  verse 2   the portrait gallery: three gold frames pop onto the damask wall one per bar, the armour on 'walls', the
            clock rings on 'tick'
  growing   the harbour at sunset (crocus / magenta sky): the ship sails out and away
  storm     a giant wave rises out of the dark sea and breaks, lightning
  funeral   the standing stones in the rain
  the end   the castle at night under northern lights (Morph ribbons), one window glowing ice blue - Elsa's room;
            an ice ring bursts from it on the last 'snowman', snow until the end
"""

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from frozen_common import (ALONE, CROCUS, DOOR, ELSA, FUNERAL, GROWING, HALLS, MAGENTA, MINT, MOURN, NAVY,  # noqa: E402
                           PLAY, SAGE, STORM, WHITE, art, hall, sky, snowfall, times)

PREFIX = "frozen_2r"


def castle(s, w, h, night=False, glow=False):
    """Castle silhouette: walls and three towers with pointed sage roofs; windows lit at night."""
    wall = (70, 80, 110) if night else (215, 200, 185)
    roof = (40, 80, 60) if night else SAGE
    win_c = (255, 220, 140) if night else (60, 70, 100)

    def draw(d, im):
        base = h - 1
        d.rectangle([2, base - 9, w - 3, base], fill=wall + (255,))
        for cx, tw, th in ((w // 2, 8, 20), (6, 6, 15), (w - 7, 6, 15)):
            d.rectangle([cx - tw // 2, base - th, cx + tw // 2 - 1, base], fill=wall + (255,))
            d.polygon([(cx - tw // 2 - 1, base - th), (cx, base - th - 7), (cx + tw // 2, base - th)],
                      fill=roof + (255,))
            d.point((cx, base - th + 3), fill=win_c + (255,))
        for x in range(6, w - 6, 4):
            d.point((x, base - 5), fill=win_c + (255,))
        if glow:
            d.rectangle([w // 2 - 1, base - 15, w // 2, base - 14], fill=ELSA + (255,))
    return s.drawn(f"fz_castle{w}x{h}{'n' if night else 'd'}{'g' if glow else ''}", w, h, draw)


def fjord(s, w, h, dusk=False):
    def draw(d, im):
        d.rectangle([0, 0, w - 1, h - 1], fill=((60, 40, 100) if dusk else (40, 90, 150)) + (255,))
        for y in range(0, h, 2):
            d.line([(y % 4, y), (w - 1, y)], fill=((120, 60, 140) if dusk else (90, 150, 200)) + (255,))
    return s.drawn(f"fz_fjord{w}x{h}{'d' if dusk else ''}", w, h, draw)


def gate(s, w, h):
    def draw(d, im):
        d.rectangle([0, 0, w - 1, h - 1], fill=(110, 65, 30, 255))
        for x in range(1, w, 3):
            d.line([(x, 0), (x, h - 1)], fill=(80, 45, 20, 255))
        d.line([(0, h // 3), (w - 1, h // 3)], fill=(40, 40, 50, 255))
        d.line([(0, 2 * h // 3), (w - 1, 2 * h // 3)], fill=(40, 40, 50, 255))
    return s.drawn(f"fz_gate{w}x{h}", w, h, draw)


def big_wave(s, n, w, h):
    """The storm wave at stage n (0..5): rising, curling, breaking."""
    def draw(d, im):
        crest = int(h * (0.85 - 0.12 * min(n, 4)))
        for x in range(w):
            top = crest + int(math.sin(x / 4.0 + n) * 2) + (0 if x > w * 0.3 else int((w * 0.3 - x) * 0.5))
            for y in range(max(0, top), h):
                f = (y - top) / max(1, h - top)
                d.point((x, y), fill=(int(20 + 30 * (1 - f)), int(40 + 80 * (1 - f)), int(94 + 80 * (1 - f)), 255))
            d.point((x, max(0, top)), fill=(220, 240, 255, 255))
        if n >= 4:                                   # foam as it breaks
            for x in range(0, w, 3):
                d.point((x, max(0, crest - 1)), fill=(255, 255, 255, 255))
    return s.drawn(f"fz_bigwave{w}x{h}_{n}", w, h, draw)


def build(s):
    c = s.cues
    end = c.duration - 0.2
    W, H = s.W, s.H
    cw, chh = 40, 30
    # playing: the castle on a snowy day
    a, b = PLAY
    s.pic(sky(s, "fz_2rday", (60, 110, 180), (200, 230, 255)), a, ALONE[1], W / 2, H / 2, fade_in=1.5,
          fade_out=0.6, z=1)
    s.pic(fjord(s, W, 6), a, ALONE[1], W / 2, H - 3, fade_in=1.5, fade_out=0.6, z=2)
    s.pic(castle(s, cw, chh), a, ALONE[1], W / 2, H - 6 - chh / 2 + 1, fade_in=1.5, fade_out=0.6, z=4)
    snowfall(s, a + 0.5, ALONE[1], 0, W, n=10, seed=41)
    for n, t in enumerate(times(s, "snowman", a, b)):
        s.show(art(s, "olaf"), t, t + 2.2, (10, W - 10)[n % 2], H - 9, enter="bottom", enter_s=0.3, exit="fade",
               exit_s=0.4, z=12)
    # alone: the gates swing shut
    a, b = ALONE
    gw, gh = 10, 12
    gy = H - 6 - gh / 2
    t1 = a + 4.0
    s.glide(gate(s, gw, gh), [(a + 1, W / 2 - 14, gy), (t1, W / 2 - gw / 2, gy), (b, W / 2 - gw / 2, gy)], z=8)
    s.glide(gate(s, gw, gh), [(a + 1, W / 2 + 14, gy), (t1, W / 2 + gw / 2, gy), (b, W / 2 + gw / 2, gy)], z=8)
    s.ring(t1, W / 2, gy, WHITE, r=8, width=1, dur=0.4)
    # verse 2: the portrait gallery
    a, b = HALLS
    s.pic(hall(s, key="fz_2rhall"), a, b, W / 2, H / 2, fade_in=0.6, fade_out=0.6, z=1)
    bars = c.bars_in(a + 0.3, b - 2)
    for n, x in enumerate((9, 24, 39)):
        t = bars[n] if n < len(bars) else a + n
        s.show(art(s, "portrait"), t, b, x, 8, enter="pop", exit="fade", exit_s=0.5, z=6)
    wl = times(s, "walls", a, b) or [a + 10]
    s.show(art(s, "armor"), wl[0], b, 16, H - 7, enter="bottom", enter_s=0.3, exit="fade", exit_s=0.4, z=8)
    s.show(art(s, "armor", flip=True), wl[0] + 0.3, b, 32, H - 7, enter="bottom", enter_s=0.3, exit="fade",
           exit_s=0.4, z=8)
    tk = times(s, "tick", a, b)
    if tk:
        s.show(art(s, "clock"), tk[0] - 0.4, b, W / 2, H - 9, enter="pop", exit="fade", exit_s=0.4, z=9)
        s.ring(tk[0], W / 2, H - 13, WHITE, r=8, width=1, dur=0.5)
    # growing: the harbour at sunset, the ship sails away
    a, b = GROWING
    s.pic(sky(s, "fz_sunset", CROCUS, MAGENTA), a, b, W / 2, H / 2, fade_in=1.0, fade_out=0.6, z=1)
    sun = s.drawn("fz_sun", 7, 4, lambda d, im: d.pieslice([0, 0, 6, 7], 180, 360, fill=(255, 200, 150, 255)))
    s.pic(sun, a, b, W - 12, H - 9, fade_in=1.5, fade_out=0.6, z=2)
    s.pic(fjord(s, W, 8, dusk=True), a, b, W / 2, H - 4, fade_in=1.0, fade_out=0.6, z=3)
    sail = b - 9.0
    ship = art(s, "ship")
    s.glide(ship, [(a + 1, 10, H - 10), (sail, 10, H - 10), (b, W + 10, H - 11)], z=6)
    # storm: the giant wave
    a, b = STORM
    s.pic(sky(s, "fz_2rstorm", (2, 4, 12), NAVY), a, b, W / 2, H / 2, fade_in=0.4, fade_out=0.6, z=1)
    span = (b - a) / 6
    for n in range(6):
        s.pic(big_wave(s, n, W, H), a + n * span, a + (n + 1) * span, W / 2, H / 2, z=5)
    for t in c.beats_in(a, b)[1::4]:
        s.wash(t, t + 0.1, WHITE, z=30)
        s.morph(t, t + 0.3, ((30, 0), (30, 0)), ((22, 14), (22, 14)), WHITE, head=1, duration=40, z=20)
    # funeral: standing stones in the rain
    a, b = FUNERAL
    s.pic(sky(s, "fz_2rmist", (30, 30, 45), (80, 90, 100)), a, b, W / 2, H / 2, fade_in=1.0, fade_out=0.8, z=1)
    grass = s.drawn(f"fz_grass{W}", W, 4, lambda d, im: d.rectangle([0, 0, W - 1, 3], fill=(40, 70, 50, 255)))
    s.pic(grass, a, b, W / 2, H - 2, fade_in=1.0, fade_out=0.8, z=2)
    for x in (16, 32):
        s.pic(art(s, "stone", 2), a, b, x, H - 8, fade_in=1.5, fade_out=0.8, z=4)
    s.pic(art(s, "anna_cloak"), a + 2, b, W / 2, H - 8.5, fade_in=1.5, fade_out=0.8, z=6)
    snowfall(s, a, b, 0, W, n=20, seed=42, key="raindrop", z=10)
    # the end: night, northern lights, Elsa's window glowing
    a, b = DOOR[0], end
    s.pic(sky(s, "fz_2rnight", (4, 6, 20), (20, 30, 70)), a, b, W / 2, H / 2, fade_in=1.0, fade_out=1.5, z=1)
    s.pic(fjord(s, W, 6), a, b, W / 2, H - 3, fade_in=1.0, fade_out=1.5, z=2)
    s.pic(castle(s, cw, chh, night=True, glow=True), a, b, W / 2, H - 6 - chh / 2 + 1, fade_in=1.0, fade_out=1.5,
          z=4)
    for k, t in enumerate(c.bars_in(a + 1, b - 1)[::2]):     # aurora ribbons drifting across the sky
        col = (MINT, CROCUS, ELSA)[k % 3]
        y0 = 3 + (k % 3)
        s.morph(t, t + 3.5, ((0, y0), (14, y0 + 3)), ((W - 14, y0 + 2), (W - 1, y0)), col, head=8,
                duration=30, z=3)
    snowfall(s, a + 1, b, 0, W, n=8, seed=43, z=14)
    last = times(s, "snowman", a, b)
    if last:
        s.ring(last[-1], W / 2, H - 6 - chh + 15, ELSA, r=24, width=2, dur=1.0)
    s.windows = [(0.0, end)]

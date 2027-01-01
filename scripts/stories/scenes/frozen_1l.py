"""'Do You Want to Build a Snowman?' - Matrix - 1L (48x32) while nobody sings (user 2026-12-04: "remove the singing face
on matrix 1l for non singing portions .. replace with some other images/effects").

    python matrix_scenes.py stories/scenes/frozen_1l.py SEQ --model "Matrix - 1L" --size 48x32 --overlay --out SEQ

--overlay clears the face / its background inside each window, so the face only shows while someone sings.
Anna's side of the house (2R is Arendelle from the outside):
  intro     the hall at night: little Anna skips up to Elsa's door, a ring on each knock
  alone     Elsa's gloves float down in her dark room, frost creeps over the glass a bar at a time; the door again
            for the second set of knocks
  growing   the clock in the hall swings on the beats; then Anna strolls past the portraits, alone
  storm     the ship rocks on a black sea in the rain, lightning flashes
  funeral   the stones in the rain; cloaked Anna walks to the door and knocks
  gap       a big snowflake blooms (the 6 s before the last hook)
  the end   Olaf in the snow, fading out with the song
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from frozen_common import (CROCUS, ELSA, MINT, MOURN, NAVY, WHITE, art, art_big, door_big,  # noqa: E402
                           hall, knocks, sky, snowfall)

PREFIX = "frozen_1l"
# the non-singing spans (Lyrics phrases, gaps >= 3 s), ending a little before the next sung word
G_INTRO = (0.4, 8.9)
G_ALONE = (40.7, 57.0)
G_LONG = (76.3, 145.7)
G_SHORT = (173.6, 176.8)
G_END = 179.4


def door_scene(s, a, b, who, key):
    W, H = s.W, s.H
    s.pic(hall(s, key="fz_1lhall"), a, b, W / 2, H / 2, fade_in=0.5, fade_out=0.5, z=1)
    dw, dh = 13, H - 4
    dx = W - 12
    s.show(door_big(s, dw, dh, key=key), a, b, dx, H - 1 - dh / 2, enter="fade", enter_s=0.5,
           exit="fade", exit_s=0.5, z=6)
    if key != "fz_1ldoor":                              # Elsa's frost on the door: a few clean crystals
        for ox, oy in ((-3, 6), (3, 10), (-2, H - 10)):
            s.show(art(s, "flake_s"), a + 0.8, b, dx + ox, oy, enter="fade", enter_s=0.6, exit="fade", exit_s=0.5,
                   z=7)
    sp = art(s, who)
    sw, sh = s.size(sp)
    y = H - 1 - sh / 2
    arrive = min(b - 0.5, a + 2.5)
    s.glide(sp, [(a, 4, y), (arrive, dx - dw / 2 - sw / 2 - 1, y), (b, dx - dw / 2 - sw / 2 - 1, y)], z=10)
    for t in knocks(a, b + 0.5):
        s.ring(t, dx, H / 2, WHITE, r=9, width=1, dur=0.35)


def edge_ice(s, w, h, n):
    """Clean ice creeping in from the edges: a border n px deep with pointed fingers (no per-pixel noise)."""
    def draw(d, im):
        for i in range(n):
            col = (int(120 + 100 * i / max(1, n)), int(200 + 40 * i / max(1, n)), 255, 255) if i < n - 1 else ELSA + (255,)
            d.rectangle([i, i, w - 1 - i, h - 1 - i], outline=(90, 170, 220, 255) if i < n - 1 else col)
        for k, x in enumerate(range(3, w - 3, 6)):          # icicle fingers from the top and bottom edges
            ln = n + 2 + (k % 3)
            d.line([(x, n), (x, ln)], fill=(220, 245, 255, 255))
            d.line([(x + 3, h - 1 - n), (x + 3, h - 1 - ln)], fill=(220, 245, 255, 255))
    return s.drawn(f"fz_1ledge{w}x{h}_{n}", w, h, draw)


def clock(s, a, b, cx, cy):
    s.pic(art(s, "clock", 2), a, b, cx, cy, fade_in=0.5, fade_out=0.5, z=10)
    marks = [a] + s.cues.beats_in(a, b) + [b]
    pl, pr = art(s, "pend_l", 2), art(s, "pend_r", 2)
    for i, (t0, t1) in enumerate(zip(marks, marks[1:])):
        s.pic((pl, pr)[i % 2], t0, t1, cx, cy + 6, z=12)


def build(s):
    c = s.cues
    W, H = s.W, s.H
    end = c.duration - 0.2
    # intro: little Anna skips to Elsa's door and knocks
    a, b = G_INTRO
    door_scene(s, a, b, "anna", "fz_1ldoor")
    # alone: the gloves fall in Elsa's dark room, frost creeps over the glass; the door for the second knocks
    a, b = G_ALONE
    k2 = knocks(a, b)[0] - 2.0
    s.pic(sky(s, "fz_1lnight", (6, 8, 30), NAVY), a, k2, W / 2, H / 2, fade_in=0.8, fade_out=0.5, z=1)
    s.glide(art(s, "glove", 3), [(a + 0.5, W / 2 - 8, -6), (a + 5.0, W / 2 - 8, H / 2), (k2, W / 2 - 8, H / 2)], z=8)
    s.glide(art(s, "glove", 3, flip=True), [(a + 2.0, W / 2 + 8, -6), (a + 6.5, W / 2 + 8, H / 2),
                                            (k2, W / 2 + 8, H / 2)], z=8)
    bars = [t for t in c.bars_in(a + 1, k2)]
    marks = bars + [k2]
    for n, (t0, t1) in enumerate(zip(marks, marks[1:])):
        s.pic(edge_ice(s, W, H, min(4, 1 + n // 2)), t0, t1, W / 2, H / 2, z=14)
    snowfall(s, a + 0.5, k2, 0, W, n=8, seed=61)
    door_scene(s, k2, b, "anna", "fz_1ldoor2")
    # growing: the clock swings, then Anna past the portraits alone
    a, b = G_LONG[0], 92.5
    s.pic(hall(s, key="fz_1lhall"), a, b, W / 2, H / 2, fade_in=0.8, fade_out=0.5, z=1)
    clock(s, a + 0.3, b, W / 2, H / 2 - 2)
    a, b = 92.5, 108.5
    s.pic(hall(s, key="fz_1lhall"), a, b, W / 2, H / 2, fade_in=0.5, fade_out=0.5, z=1)
    for n, x in enumerate((10, 24, 38)):
        s.show(art(s, "portrait"), a + 0.5 + n * 0.6, b, x, 8, enter="pop", exit="fade", exit_s=0.5, z=6)
    an = art(s, "anna")
    ah = s.size(an)[1]
    s.glide(an, [(a + 2, -5, H - 1 - ah / 2), (b - 1, W + 5, H - 1 - ah / 2)], z=10)
    # storm: the ship on a black sea, rain, lightning
    a, b = 108.5, 121.5
    s.pic(sky(s, "fz_1lstorm", (2, 3, 10), NAVY), a, b, W / 2, H / 2, fade_in=0.4, fade_out=0.6, z=1)
    sea = s.drawn(f"fz_1lsea{W}", W, 7, lambda d, im: [d.line([(0, y), (W - 1, y)], fill=(
        (20, 40, 90, 255) if y % 2 else (40, 70, 130, 255))) for y in range(7)])
    s.pic(sea, a, b, W / 2, H - 3.5, fade_in=0.4, fade_out=0.6, z=3)
    ship = art(s, "ship")
    sh = s.size(ship)[1]
    beats = c.beats_in(a, b)
    pts = [(a, W / 2, H - 6 - sh / 2)] + [(t, W / 2 + (2 if i % 2 else -2), H - 6 - sh / 2 + (1 if i % 2 else -1))
                                          for i, t in enumerate(beats)] + [(b, W / 2, H - 4)]
    s.glide(ship, pts, z=2)
    for t in beats[1::4]:
        s.wash(t, t + 0.1, WHITE, z=30)
    snowfall(s, a, b, 0, W, n=16, seed=62, key="raindrop", z=20)
    # funeral: the stones in the rain, cloaked Anna walks to the door and knocks
    a, b = 121.5, 140.5
    s.pic(sky(s, "fz_1lmist", (20, 18, 34), MOURN), a, b, W / 2, H / 2, fade_in=1.0, fade_out=0.8, z=1)
    for x in (16, 32):
        s.pic(art(s, "stone", 2), a, b, x, H - 7, fade_in=1.5, fade_out=0.8, z=4)
    snowfall(s, a, b, 0, W, n=14, seed=63, key="raindrop", z=20)
    door_scene(s, 140.5, G_LONG[1], "anna_cloak", "fz_1ldoor3")
    # the gap before the last hook: a snowflake blooms
    a, b = G_SHORT
    s.pic(sky(s, "fz_1lice", (4, 10, 40), (30, 70, 120)), a, b, W / 2, H / 2, fade_in=0.5, fade_out=0.5, z=1)
    s.show(art(s, "flake", 2), a + 0.4, b, W / 2, H / 2, enter="pop", exit="fade", exit_s=0.5, z=10)
    for t in c.bars_in(a + 0.4, b):
        s.ring(t, W / 2, H / 2, ELSA, r=16, width=1, dur=0.8)
    s.twinkle(a, b, (WHITE, ELSA, MINT, CROCUS), count=8, z=3)
    # the end: Olaf in the snow
    a, b = G_END, end
    s.pic(sky(s, "fz_1lend", (4, 6, 22), (24, 46, 96)), a, b, W / 2, H / 2, fade_in=1.0, fade_out=2.0, z=1)
    ol = art_big(s, "olaf_up", 1.5)
    s.show(ol, a + 0.5, b, W / 2, H - 1 - s.size(ol)[1] / 2, enter="bottom", enter_s=0.6, exit="fade", exit_s=2.0,
           hits=c.beats_in(a + 1.5, b - 3), amp=1, z=10)
    snowfall(s, a, b, 0, W, n=12, seed=64)
    s.windows = [G_INTRO, G_ALONE, G_LONG, G_SHORT, (G_END, c.duration)]

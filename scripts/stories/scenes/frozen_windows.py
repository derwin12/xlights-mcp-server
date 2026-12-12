"""'Do You Want to Build a Snowman?' - the two upper windows and Matrix Seeds, each its own story.

    python matrix_scenes.py stories/scenes/frozen_windows.py SEQ --model "Window Frame-Upper-1 Matrix" --size 13x27 --out SEQ
    python matrix_scenes.py stories/scenes/frozen_windows.py SEQ --model "Window Frame-Upper-3 Matrix" --size 17x27 --out SEQ
    python matrix_scenes.py stories/scenes/frozen_windows.py SEQ --model "Matrix Seeds" --size 28x27 --out SEQ  (28x41 prod)

Upper-1 (13x27) - Elsa's door, all song: it shakes on each of Anna's knocks (a ring on the wood), a snowflake on each
  'snowman'; frost creeps over it a little more each part of the film; while Elsa is alone and while her ice grows
  the window shows her gloves instead (frosty glass, the gloves drop in, an ice ring every 2 bars).
Upper-3 (17x27) - Elsa's window: a snowy day, little Elsa looks out while she is alone; the grandfather clock with a
  swinging pendulum through verse 2 (a ring on 'tick'); frost spreads over the glass as her ice grows; the storm at
  night with lightning; rain at the funeral; at the end the frozen room with snow falling inside.
Seeds (28x27; 28x41 prod) - the castle hall (red damask over green wainscot): the two little sisters run across
  together, Elsa stops at the door and is gone on 'bye'; Anna alone; Anna's bike down the hall, the knight's portrait
  and the suit of armour on 'walls'; years pass (snow at the window, candles); the hall goes dark for the storm and
  the funeral; adult Anna in her black cloak walks to the door and sits.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from frozen_common import (candle, ALONE, CROCUS, DOOR, ELSA, FROST_BOT, FROST_TOP, FUNERAL, GROWING, HALLS, MAGENTA,  # noqa: E402
                           MINT, MOURN, NAVY, PLAY, STORM, WHITE, WIN_BOT, WIN_TOP, art, choruses, door_big,
                           flicker, frost_glass, hall, knocks, sky, snowfall, times)


def model_arg():
    return sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else ""


PREFIX = "frozen_win_" + "".join(ch for ch in model_arg().lower() if ch.isalnum())


def frosty_glass(s, a, b, key, frost=0.6):
    s.pic(sky(s, key, (120, 180, 230), (200, 235, 255)), a, b, s.W / 2, s.H / 2, fade_in=0.6, fade_out=0.6, z=1)
    s.pic(frost_glass(s, s.W, s.H, frost, key=key + "f"), a, b, s.W / 2, s.H / 2, fade_in=0.6, fade_out=0.6,
          z=3)


def door_window(s):
    """Upper-1: Elsa's door, with the gloves while she is alone / her ice grows."""
    c = s.cues
    end = c.duration - 0.2
    W, H = s.W, s.H
    dw, dh = W - 2, H - 2
    stages = [(0.4, 40.0, 0.0), (ALONE[1], GROWING[0], 0.25), (STORM[0], FUNERAL[1], 0.55), (DOOR[0], end, 0.85)]
    for a, b, frost in stages:
        hits = knocks(a, b)
        s.hold(door_big(s, dw, dh, frost=frost), a, b, W / 2, H / 2, hits=hits, amp=1, fade_in=0.8, fade_out=0.6,
               z=5)
        for t in hits:
            s.ring(t, W / 2, H / 2 + 2, WHITE, r=6, width=1, dur=0.3)
        for t in times(s, "snowman", a, b):
            s.show(art(s, "flake"), t, t + 1.2, W / 2, 5, enter="pop", exit="fade", exit_s=0.3, z=20)
    # the door shuts hard on 'bye' (end of the first stage): a white flash
    for t in times(s, "bye"):
        s.wash(t, t + 0.12, WHITE, z=30)
    # the gloves: Elsa alone, then her ice growing
    for a, b in (ALONE, GROWING):
        frosty_glass(s, a, b, f"fz_glass{round(a)}", frost=0.3 if a < 60 else 0.7)
        g = art(s, "glove")
        bars = c.bars_in(a + 0.5, b - 0.5)
        t0 = bars[0] if bars else a + 1
        s.show(g, t0, b, W / 2 - 3, H - 5, enter="top", enter_s=0.5, exit="fade", exit_s=0.5, z=10)
        s.show(art(s, "glove", flip=True), t0 + 0.6, b, W / 2 + 3, H - 5, enter="top", enter_s=0.5,
               exit="fade", exit_s=0.5, z=10)
        for t in bars[1::2]:
            s.ring(t, W / 2, H / 2, ELSA, r=10, width=1, dur=0.6)
        snowfall(s, a + 0.5, b, 1, W - 1, n=5, seed=round(a), bottom=H - 8, z=8)
    s.windows = [(0.0, end)]


def clock(s, a, b, cx, cy):
    s.pic(art(s, "clock"), a, b, cx, cy, fade_in=0.5, fade_out=0.5, z=10)
    beats = s.cues.beats_in(a, b)
    marks = [a] + beats + [b]
    pl, pr = art(s, "pend_l"), art(s, "pend_r")
    for i, (t0, t1) in enumerate(zip(marks, marks[1:])):
        s.pic((pl, pr)[i % 2], t0, t1, cx, cy + 3, z=12)
    for t in times(s, "tick", a, b):
        s.ring(t, cx, cy - 3, WHITE, r=6, width=1, dur=0.4)


def elsa_window(s):
    """Upper-3: Elsa's window across the years."""
    c = s.cues
    end = c.duration - 0.2
    W, H = s.W, s.H
    # playing: a bright snowy day, snow drifting
    a, b = PLAY
    s.pic(sky(s, "fz_day", WIN_TOP, WIN_BOT), a, b, W / 2, H / 2, fade_in=1.5, fade_out=0.6, z=1)
    snowfall(s, a + 0.5, b, 0, W, n=6, seed=11)
    sill = s.drawn(f"fz_sill{W}", W, 2, lambda d, im: d.rectangle([0, 0, W - 1, 1], fill=(240, 245, 255, 255)))
    s.pic(sill, a, b, W / 2, H - 1, fade_in=1.5, fade_out=0.6, z=6)
    for t in c.bars_in(a + 2, b)[::4]:             # a snow drift builds up on the sill
        s.ring(t, W / 2, H - 2, WHITE, r=5, width=1, dur=0.4)
    for t in times(s, "snowman", a, b):
        s.show(art(s, "olaf"), t, t + 1.6, W / 2, H - 9, enter="bottom", enter_s=0.3, exit="fade", exit_s=0.3,
               z=14)
    # alone: little Elsa at the window, snow outside, frost starting
    a, b = ALONE
    s.pic(sky(s, "fz_day2", WIN_TOP, WIN_BOT), a, b, W / 2, H / 2, fade_in=0.6, fade_out=0.6, z=1)
    snowfall(s, a, b, 0, W, n=6, seed=12, bottom=H - 10)
    s.show(art(s, "elsa"), a + 0.6, b, W / 2, H - 6.5, enter="fade", exit="fade", exit_s=0.5, z=14)
    s.pic(frost_glass(s, W, H, 0.25, key="fz_win3f"), a + 4, b, W / 2, H / 2, fade_in=2.0, fade_out=0.5, z=16)
    # verse 2: the clock watching the hours tick by
    a, b = HALLS
    s.pic(hall(s, key="fz_hall3"), a, b, W / 2, H / 2, fade_in=0.6, fade_out=0.6, z=1)
    clock(s, a + 0.3, b, W / 2, H / 2 + 1)
    # the ice grows over the glass
    a, b = GROWING
    for n, f in enumerate((0.3, 0.5, 0.7, 0.9)):
        t0 = a + (b - a) * n / 4
        t1 = a + (b - a) * (n + 1) / 4
        s.pic(sky(s, "fz_frostbg", FROST_TOP, FROST_BOT), t0, t1, W / 2, H / 2, z=0)
        s.pic(frost_glass(s, W, H, f, key="fz_win3g"), t0, t1, W / 2, H / 2, fade_in=0.4 if n == 0 else 0,
              z=2)
    s.ring(b - 1.0, W / 2, H / 2, ELSA, r=14, width=2, dur=0.8)
    # the storm: night, lightning
    a, b = STORM
    s.pic(sky(s, "fz_night3", (2, 4, 12), NAVY), a, b, W / 2, H / 2, fade_in=0.4, fade_out=0.4, z=1)
    for t in c.beats_in(a, b)[2::5]:
        s.wash(t, t + 0.1, WHITE, z=20)
    # funeral: rain
    a, b = FUNERAL
    s.pic(sky(s, "fz_rain", (10, 10, 20), MOURN), a, b, W / 2, H / 2, fade_in=0.8, fade_out=0.6, z=1)
    snowfall(s, a, b, 0, W, n=14, seed=13, key="raindrop", z=10)
    # the end: the frozen room, snow falling inside
    a, b = DOOR[0], end
    s.pic(sky(s, "fz_frozen3", FROST_TOP, FROST_BOT), a, b, W / 2, H / 2, fade_in=1.0, fade_out=1.2, z=1)
    snowfall(s, a + 0.5, b, 0, W, n=7, seed=14)
    s.twinkle(a, b, (WHITE, ELSA, CROCUS), count=5, z=3)
    s.windows = [(0.0, end)]


def castle_hall(s):
    """Seeds: the hall outside Elsa's door, through the years."""
    c = s.cues
    end = c.duration - 0.2
    W = s.W
    H0 = 27
    oy = (s.H - H0) / 2                                  # a taller window (prod 28x41): centre the 27-row stage
    floor = oy + H0 - 1
    s.pic(hall(s, W, H0, key="fz_seedhall"), 0.4, STORM[0], W / 2, oy + H0 / 2, fade_in=1.5, fade_out=0.6, z=1)
    anna, elsa = art(s, "anna"), art(s, "elsa")
    ah = s.size(anna)[1]
    y = floor - ah / 2
    # the door at the right side of the hall
    s.pic(door_big(s, 9, 17, key="fz_seeddoor"), 0.4, STORM[0], W - 5, floor - 8.5, fade_in=1.5, fade_out=0.6,
          z=4)
    # playing: the sisters run across together, back and forth; Elsa goes in on 'bye'
    a, b = PLAY
    bye = times(s, "bye")
    shut = bye[0] if bye else 39.0
    beats = c.beats_in(a + 1, shut)
    legs = [(a + 1, 4.0)] + [(t, 4.0 + 12 * ((i // 8) % 2 == 0)) for i, t in enumerate(beats[::8])]
    for (t0, x0), (t1, x1) in zip(legs, legs[1:] + [(shut - 1.0, W - 8)]):
        s.pic(anna, t0, t1, x0, y, to=(x1, y), z=12)
        s.pic(elsa, t0, t1, x0 + 5, y, to=(x1 + 5, y), z=11)
    s.pic(anna, shut - 1.0, b, W - 12, y, z=12)
    s.pic(elsa, shut - 1.0, shut, W - 7, y, to=(W - 5, y), z=11)
    s.ring(shut, W - 5, floor - 8.5, WHITE, r=8, width=1, dur=0.3)
    for t in times(s, "snowman", a, shut):
        s.show(art(s, "olaf"), t, t + 1.3, 7, oy + 8, enter="pop", exit="fade", exit_s=0.3, z=16)
    # alone: Anna sits by the door, snow outside a small window
    a, b = ALONE
    s.pic(anna, a, b, W - 12, y, fade_out=0.4, z=12)
    s.pic(sky(s, "fz_seedwin", WIN_TOP, WIN_BOT, 7, 7), a, b, 6, oy + 7, fade_in=0.6, fade_out=0.4, z=3)
    # verse 2: the bike down the hall, the knight's portrait, the armour on 'walls'
    a, b = HALLS
    bike = art(s, "bike")
    bk = times(s, "bike", a, b)
    t0 = bk[0] - 0.5 if bk else a + 3
    s.glide(anna, [(a, W - 12, y), (t0, W - 12, y)], z=12)
    s.glide(bike, [(t0, -6, floor - 3.5), (t0 + 2.5, W + 6, floor - 3.5)], z=13)
    s.glide(anna, [(t0, -6, floor - 10), (t0 + 2.5, W + 6, floor - 10)], z=14)
    pt = times(s, "pictures", a, b) or [a + 9]
    s.show(art(s, "portrait"), pt[0], b, 7, oy + 7, enter="pop", exit="fade", exit_s=0.4, z=6)
    wl = times(s, "walls", a, b) or [pt[0] + 0.7]
    s.show(art(s, "armor"), wl[0], b, 15, floor - 4.5, enter="bottom", enter_s=0.3, exit="fade", exit_s=0.4, z=8)
    s.pic(anna, wl[0] + 0.5, b, 15 + 5, y, fade_in=0.3, fade_out=0.4, z=12)
    # years pass: snow outside the window, candles in the hall, Anna older (waiting by the door)
    a, b = GROWING
    s.pic(sky(s, "fz_seedwin2", WIN_TOP, WIN_BOT, 7, 7), a, b, 6, oy + 7, fade_in=0.6, fade_out=0.4, z=3)
    snowfall(s, a, b, 3, 9, n=4, seed=21, top=oy + 4, bottom=oy + 10, z=4)
    s.pic(anna, a + 1, b - 3, W - 12, y, fade_in=0.5, fade_out=0.5, z=12)
    # storm + funeral: the hall in the dark, one ring of white per lightning, a dim candle at the funeral
    a, b = STORM[0], FUNERAL[1]
    s.pic(sky(s, "fz_darkhall", (6, 6, 14), (30, 16, 40), W, H0), a, b, W / 2, oy + H0 / 2, fade_in=0.6,
          fade_out=0.6, z=1)
    for t in c.beats_in(*STORM)[2::5]:
        s.wash(t, t + 0.1, WHITE, z=20)
    cand = candle(s)
    s.pic(cand, FUNERAL[0] + 1, b, W / 2, floor - 6, fade_in=1.0, fade_out=0.6, z=10)
    # the door again: the dark hall, adult Anna walks to the door and sits
    a, b = DOOR[0] - 2.5, end
    s.pic(sky(s, "fz_nighthall", (20, 8, 20), (40, 50, 60), W, H0), a, b, W / 2, oy + H0 / 2, fade_in=0.8,
          fade_out=1.2, z=1)
    s.pic(door_big(s, 9, 17, frost=0.6, key="fz_seeddoor2"), a, b, W - 5, floor - 8.5, fade_in=0.8, fade_out=1.2,
          z=4)
    cloak = art(s, "anna_cloak")
    ch_ = s.size(cloak)[1]
    for t in knocks(a - 2, a + 4):
        s.ring(t, W - 5, floor - 8.5, WHITE, r=6, width=1, dur=0.3)
    s.glide(cloak, [(a, -5, floor - ch_ / 2), (a + 4.0, W - 13, floor - ch_ / 2)], z=12)
    s.pic(cloak, a + 4.0, b, W - 13, floor - ch_ / 2, fade_out=1.2, z=12)
    snowfall(s, a + 4, b, 3, 9, n=4, seed=22, top=oy + 4, bottom=oy + 10, z=4)
    s.pic(sky(s, "fz_seedwin3", (20, 30, 70), (80, 120, 170), 7, 7), a, b, 6, oy + 7, fade_in=0.8,
          fade_out=1.2, z=3)
    for t in times(s, "snowman", a, b):
        s.ring(t, W - 5, floor - 8.5, ELSA, r=10, width=1, dur=0.8)
    s.windows = [(0.0, end)]


def build(s):
    m = model_arg()
    if s.W == 13 or "Upper-1" in m:
        door_window(s)
    elif s.W == 17 or "Upper-3" in m:
        elsa_window(s)
    else:
        castle_hall(s)

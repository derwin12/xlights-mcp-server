"""'Do You Want to Build a Snowman?' - Matrix-mini-left + Matrix-mini-right (one stage): the two sides of Elsa's door.

    python matrix_scenes.py stories/scenes/frozen_minis.py SEQ --model "Matrix-mini-left,Matrix-mini-right" --out SEQ

Left window = Anna's side (the red-and-green hall), right window = Elsa's room (blue, a frosty window). The wall
between the two minis is the door. A new scene per part of the film:
  intro      Anna knocks at the wall on each knock (a ring on the door side); Elsa sits at her window
  hook 1     on each 'snowman' / 'build' Anna throws a snowball across the wall - it freezes into a flake on Elsa's side
  verse 1    Anna presses up to the keyhole; Elsa's magic swirls around her (ice twinkle)
  hook 2     Anna knocks on the beats; on 'bye' Elsa's room flashes with ice and Anna walks away
  alone      an empty hall; Elsa in her gloves at the window, snow falling outside
  verse 2    Anna rides her bike back and forth down the hall; frost creeps over Elsa's room
  growing    Anna sits by the wall waiting; Elsa's room is frozen, an ice ring every 4 bars
  storm      both rooms dark, lightning in both
  funeral    dark plum, one candle on each side
  the end    the two sisters sit back to back against the wall, Anna in her cloak, Elsa in the frozen room with
             snow falling; rings on the last 'snowman'
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from frozen_common import (candle, ALONE, CROCUS, DOOR, ELSA, FROST_BOT, FROST_TOP, FUNERAL, GROWING, HALLS, MOURN,  # noqa: E402
                           NAVY, PLAY, STORM, WHITE, WIN_BOT, WIN_TOP, art, choruses, frost_glass, hall, knocks,
                           sky, snowfall, times, walker)

PREFIX = "frozen_minis"
L, R = "Matrix-mini-left", "Matrix-mini-right"


def build(s):
    c = s.cues
    end = c.duration - 0.2
    sl, sr = s.on(L), s.on(R)
    lx, ly = s.center(L)
    rx, ry = s.center(R)
    ch = choruses(s)
    anna, anna_k, elsa, elsa_g = art(s, "anna"), art(s, "anna_k"), art(s, "elsa"), art(s, "elsa_g")
    ah = s.size(anna)[1]
    lf = sl.H - ah / 2 - 1                         # feet on the floor, per window
    rf = sr.H - ah / 2 - 1
    bye = (times(s, "bye") or [39.0])[0]

    def bg(a, b, left_key, right_key, fl=(0.6, 0.4), fr=(0.6, 0.4)):
        if left_key == "hall":
            sl.pic(hall(sl, key="fz_minihall"), a, b, sl.W / 2, sl.H / 2, fade_in=fl[0], fade_out=fl[1], z=1)
        elif left_key:
            sl.pic(sky(sl, left_key[0], *left_key[1:]), a, b, sl.W / 2, sl.H / 2, fade_in=fl[0], fade_out=fl[1],
                   z=1)
        if right_key:
            sr.pic(sky(sr, right_key[0], *right_key[1:]), a, b, sr.W / 2, sr.H / 2, fade_in=fr[0],
                   fade_out=fr[1], z=1)

    def elsa_window(a, b, frost=0.0):
        win = sr.drawn("fz_miniwin", 9, 9, lambda d, im: (d.rectangle([0, 0, 8, 8], fill=(240, 245, 255, 255)),
                                                          d.rectangle([1, 1, 7, 7], fill=WIN_BOT + (255,)),
                                                          d.line([(4, 1), (4, 7)], fill=(240, 245, 255, 255)),
                                                          d.line([(1, 4), (7, 4)], fill=(240, 245, 255, 255))))
        sr.pic(win, a, b, sr.W - 7, 7, fade_in=0.5, fade_out=0.4, z=4)
        if frost:
            sr.pic(frost_glass(sr, sr.W, sr.H, frost, key="fz_minifrost"), a, b, sr.W / 2, sr.H / 2, fade_in=1.0,
                   fade_out=0.4, z=6)

    room = ("fz_elsaroom", FROST_TOP, FROST_BOT)

    # intro: knocks at the wall; Elsa at her window
    a, b = 0.4, ch[0]["a"]
    bg(a, b, "hall", room, fl=(1.5, 0.3), fr=(1.5, 0.3))
    elsa_window(a, b)
    sl.pic(anna, a + 1, b, sl.W - 6, lf, fade_in=0.8, z=12)
    sr.pic(elsa, a + 1, b, sr.W - 7, rf, fade_in=0.8, z=12)
    for t in knocks(a, b):
        sl.pic(anna_k, t, t + 0.18, sl.W - 6, lf, z=13)
        s.ring(t, lx + sl.W / 2, ly, WHITE, r=5, width=1, dur=0.3)

    # hook 1: snowballs over the wall freeze into flakes
    h = ch[0]
    a, b = h["a"], h["z"]
    bg(a, b, "hall", room)
    elsa_window(a, b)
    sl.pic(anna, a, b, sl.W - 8, lf, z=12)
    sr.pic(elsa, a, b, 8, rf, z=12)
    ball, flake = art(s, "ball_s"), art(s, "flake")
    for t in sorted(h["snow"] + h["text"]):
        x0, x1 = lx + sl.W / 2 - 8, rx - sr.W / 2 + 6
        s.glide(ball, [(t, x0, ly), (t + 0.4, (x0 + x1) / 2, ly - 8), (t + 0.8, x1, ly - 2)], z=25)
        sr.show(flake, t + 0.8, t + 1.6, 7, ry - ry + 6, enter="pop", exit="fade", exit_s=0.3, z=26)

    # verse 1: at the keyhole; Elsa's magic swirls
    a, b = h["z"], ch[1]["a"]
    bg(a, b, "hall", room)
    elsa_window(a, b)
    sl.pic(anna, a, b, sl.W - 4, lf, z=12)
    sr.pic(elsa, a, b, sr.W / 2, rf, z=12)
    sr.twinkle(a, b, (ELSA, WHITE, CROCUS), count=8, z=8)

    # hook 2: knocking on the beats; 'bye' - ice flash, Anna walks away
    h = ch[1]
    a, b = h["a"], h["z"]
    bg(a, b, "hall", room)
    elsa_window(a, b, frost=0.0)
    sr.pic(elsa, a, b, sr.W / 2, rf, z=12)
    beats = c.beats_in(a + 0.2, bye)
    prev = a
    for t in beats:
        sl.pic(anna, prev, t, sl.W - 6, lf, z=12)
        sl.pic(anna_k, t, t + 0.2, sl.W - 6, lf, z=12)
        prev = t + 0.2
    sl.pic(anna, prev, bye + 0.6, sl.W - 6, lf, z=12)
    sr.wash(bye, bye + 0.15, ELSA, z=30)
    sr.pic(frost_glass(sr, sr.W, sr.H, 0.5, key="fz_minibye"), bye, b, sr.W / 2, sr.H / 2, fade_out=0.4, z=20)
    walker(sl, [anna, anna_k], bye + 0.6, b, (sl.W - 6, lf), (-6, lf), z=12)

    # alone: the empty hall; Elsa in her gloves at the window, snow outside
    a, b = ALONE
    bg(a, b, "hall", room)
    elsa_window(a, b, frost=0.2)
    snowfall(sr, a, b, sr.W - 11, sr.W - 3, n=4, seed=31, top=2, bottom=12, z=5)
    sr.pic(elsa_g, a + 0.5, b, sr.W - 7, rf, fade_in=0.5, z=12)

    # verse 2: the bike down the hall; frost creeps over Elsa's room
    a, b = HALLS
    bg(a, b, "hall", room)
    elsa_window(a, b, frost=0.4)
    sr.pic(elsa_g, a, b, sr.W / 2, rf, z=12)
    bike = art(s, "bike")
    bars = [a] + c.bars_in(a + 0.5, b)[1::2] + [b]
    for k, (p, q) in enumerate(zip(bars, bars[1:])):
        x0, x1 = (-5, sl.W + 5) if k % 2 == 0 else (sl.W + 5, -5)
        sl.pic(art(s, "bike", flip=k % 2 == 1), p, q, x0, sl.H - 4.5, to=(x1, sl.H - 4.5), z=12)
        sl.pic(art(s, "anna", flip=k % 2 == 1), p, q, x0, sl.H - 11, to=(x1, sl.H - 11), z=13)

    # growing up: Anna waits by the wall; the frozen room
    a, b = GROWING
    bg(a, b, "hall", room)
    elsa_window(a, b, frost=0.85)
    sl.pic(anna, a + 0.5, b, sl.W - 6, lf, fade_in=0.5, z=12)
    sr.pic(elsa_g, a, b, sr.W / 2, rf, z=12)
    for t in c.bars_in(a, b)[::4]:
        sr.ring(t, sr.W / 2, sr.H / 2, ELSA, r=14, width=1, dur=0.8)

    # storm: both dark, lightning
    a, b = STORM
    bg(a, b, ("fz_ministorm", (2, 4, 12), NAVY), ("fz_ministorm", (2, 4, 12), NAVY))
    for t in c.beats_in(a, b)[1::4]:
        s.wash(t, t + 0.1, WHITE, z=30)

    # funeral: dark plum, a candle each side
    a, b = FUNERAL
    bg(a, b, ("fz_minimourn", (6, 4, 10), MOURN), ("fz_minimourn", (6, 4, 10), MOURN), fl=(1.0, 0.6),
       fr=(1.0, 0.6))
    cand = candle(s)
    sl.pic(cand, a + 2, b, sl.W / 2, sl.H - 7, fade_in=1.0, fade_out=0.6, z=10)
    sr.pic(cand, a + 3, b, sr.W / 2, sr.H - 7, fade_in=1.0, fade_out=0.6, z=10)

    # the end: back to back against the wall, snow falling in Elsa's room
    a, b = DOOR[0], end
    bg(a, b, ("fz_mininight", (20, 8, 20), (60, 40, 50)), room, fl=(1.0, 1.2), fr=(1.0, 1.2))
    elsa_window(a, b, frost=0.3)
    cloak, sit = art(s, "anna_cloak"), art(s, "elsa_sit")
    sl.show(cloak, a + 1, b, sl.W - 5, sl.H - s.size(cloak)[1] / 2 - 1, enter="fade", enter_s=1.0, exit="fade",
            exit_s=1.2, z=12)
    sr.show(sit, a + 1.5, b, 5, sr.H - s.size(sit)[1] / 2 - 1, enter="fade", enter_s=1.0, exit="fade", exit_s=1.2,
            z=12)
    snowfall(sr, a + 2, b, 1, sr.W - 1, n=6, seed=33, z=14)
    for t in times(s, "snowman", a, b):
        sl.ring(t, sl.W - 5, sl.H - 6, MOURN, r=10, width=1, dur=0.8)
        sr.ring(t, 5, sr.H - 6, ELSA, r=10, width=1, dur=0.8)
    s.windows = [(0.0, end)]

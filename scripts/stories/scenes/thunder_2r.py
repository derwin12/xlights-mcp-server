"""'The Thunder Rolls' - Matrix - 2R (48x32): the drive home through the storm, all song.

    python matrix_scenes.py stories/scenes/thunder_2r.py SEQ --model "Matrix - 2R" --size 48x32 --out SEQ

  intro     the motel at night: its neon VACANCY sign flickers red / yellow in the rain (the video's first shot)
  verse 1   3:30 am: the car drives through the empty town, dark skyline, no moon; rain streaks; the storm moves in
  hook 1    lightning over the road, the town flashes white
  verse 2   across town the house with every window lit; the phone rings in the window
  chorus 1  the storm over the house: bolts on 'thunder' / 'lightnin', rain, the windows flicker
  break     the car on the wet road again, headlights in the rain, the wipers
  verse 3   the car pulls into the drive beside the lit house; the porch light; lightning flashes
  chorus 2  the storm at its worst - bolts across the whole sky, the house lights flicker
  outro     the rain eases, the house goes dark window by window; the porch light last
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from thunder_common import (AMBER, AFTER, DOOR, DRIVE, INTRO, NEON, NEONY, STEEL, STORM1, STORM2, VIOLET, WAIT,  # noqa: E402
                            WHITE, art, bolt_path, choruses, rainfall, sky, skyline, times)

PREFIX = "thunder_2r"


def neon_sign(s, a, b, x, y, on=True):
    """The motel's neon sign: VACANCY in red over MOTEL in yellow, flickering."""
    vac = s.word("VACANCY", WHITE, font=6, shade=NEON)      # user: "the shadow version of the text"
    mot = s.word("MOTEL", NEONY, font=6)
    vw, vh = s.size(vac)
    mw, mh = s.size(mot)
    t = a
    k = 0
    while t < b - 0.05:                      # VACANCY buzzes: on most of the time, a short blink now and then
        dur = (1.7, 0.15, 0.9, 0.12, 2.3, 0.2)[k % 6]
        if k % 2 == 0:
            s.pic(vac, t, min(b, t + dur), x, y - mh / 2 - 1, z=12)
        t += dur
        k += 1
    s.pic(mot, a, b, x, y + vh / 2 + 1, fade_in=0.3, fade_out=0.3, z=12)


def car_drive(s, a, b, y, left_to_right=True, z=14):
    car = art(s, "car", 1, flip=not left_to_right)
    w = s.size(car)[0]
    x0, x1 = (-w / 2, s.W + w / 2) if left_to_right else (s.W + w / 2, -w / 2)
    s.glide(car, [(a, x0, y), (b, x1, y)], z=z)


def flash(s, t, z=30):
    s.wash(t, t + 0.1, (190, 190, 255), z=z, fade_out=0.08)


def bolt(s, t, x, seed, h=None, z=28):
    h = h or s.H - 8
    k = bolt_path(s, 9, h, seed=seed)
    s.pic(k, t, t + 0.12, x, h / 2, z=z)
    s.pic(k, t + 0.18, t + 0.4, x, h / 2, fade_out=0.2, z=z)


def house_scene(s, a, b, x, z=10):
    """The house with every window lit."""
    house = art(s, "house", 2)
    hw, hh = s.size(house)
    s.pic(house, a, b, x, s.H - hh / 2, fade_in=0.5, fade_out=0.5, z=z)
    return hw, hh


def build(s):
    c = s.cues
    end = c.duration - 0.1
    W, H = s.W, s.H
    ch = choruses(s)
    ground = (16, 18, 30)
    road = s.drawn("tr_road", W, 4, lambda d, im: (d.rectangle([0, 0, W - 1, 3], fill=ground + (255,)),
                                                   [d.line([(x, 2), (x + 2, 2)], fill=(200, 180, 80, 255))
                                                    for x in range(1, W, 7)]))
    # intro: the motel's neon sign in the rain
    a, b = INTRO
    s.pic(sky(s, "tr_2rnight", (4, 4, 16), (24, 20, 50)), a, b + 1.2, W / 2, H / 2, fade_in=1.5, z=1)
    neon_sign(s, a + 1.0, b + 1.0, W / 2, H / 2 - 2)
    rainfall(s, a + 0.5, b + 1.0, n=10)
    import json
    cr = Path(__file__).with_name("thunder_cracks.json")
    for k, t in enumerate([t for t in (json.loads(cr.read_text()) if cr.exists() else []) if a <= t < b]):
        flash(s, t)
    # verse 1: the drive through the empty town
    a, b = b + 1.0, ch[0]["a"]
    s.pic(sky(s, "tr_2rstorm"), a, b, W / 2, H / 2, fade_in=0.6, z=1)
    s.pic(skyline(s, W, 16, lit=0.08, key="tr_2rcity"), a, b, W / 2, H - 4 - 8, fade_in=0.8, z=3)
    s.pic(road, a, b, W / 2, H - 2, z=4)
    bars = c.bars_in(a, b)
    for k, t in enumerate(bars[::4]):
        car_drive(s, t, min(b, t + 6.0), H - 6, left_to_right=k % 2 == 0)
    three = (times(s, "three", a, b) or [a + 1])[0]
    clk = art(s, "clock")
    s.show(clk, three - 0.2, three + 4.0, W - 8, 8, enter="pop", exit="fade", z=16)
    rainfall(s, (times(s, "raindrop", a, b) or [a + 10])[0], b, n=14)
    # hook 1: lightning over the road
    h = ch[0]
    a, b = h["a"], h["z"]
    s.pic(sky(s, "tr_2rstorm"), a, b, W / 2, H / 2, z=1)
    s.pic(skyline(s, W, 16, lit=0.0, key="tr_2rcity0"), a, b, W / 2, H - 4 - 8, z=3)
    s.pic(road, a, b, W / 2, H - 2, z=4)
    for k, t in enumerate(h["thunder"] + c.bars_in(h["a"] + 2, b)[::2]):
        bolt(s, t, (10, 38, 24, 16)[k % 4], seed=k)
        flash(s, t)
    car_drive(s, a + 1, b, H - 6)
    rainfall(s, a, b, n=18)
    # verse 2: the house across town, every window lit, the phone rings
    a, b = b, ch[1]["a"]
    s.pic(sky(s, "tr_2rhouse", (6, 6, 22), (30, 26, 60)), a, b, W / 2, H / 2, fade_in=0.6, z=1)
    house_scene(s, a, b, W / 2)
    ph = (times(s, "telephone", a, b) or [a + 7])[0]
    p = art(s, "phone")
    s.show(p, ph - 0.2, ph + 4.0, 8, 8, enter="pop", exit="fade", hits=c.beats_in(ph, ph + 3.6), amp=1, z=16)
    rainfall(s, a, b, n=8)
    # chorus 1: the storm over the house
    h = ch[1]
    a, b = h["a"], h["z"]
    s.pic(sky(s, "tr_2rstorm"), a, b, W / 2, H / 2, z=1)
    house_scene(s, a, b, W / 2)
    for k, t in enumerate(h["thunder"] + h["strike"]):
        bolt(s, t, (8, 40, 14, 34)[k % 4], seed=10 + k)
        flash(s, t)
    for t in c.bars_in(a, b)[1::2]:
        bolt(s, t, 24 + (t * 7 % 16) - 8, seed=int(t), h=12, z=27)
    rainfall(s, a, b, n=20)
    cold = times(s, "cold", a, b)
    for t in cold:
        s.ring(t, W / 2, H - 10, STEEL, r=26, width=2, dur=0.8)
    # break: the car in the rain, headlights
    a, b = b, ch[2]["a"]
    win = (times(s, "window", a, b) or [a + 10])[0]
    drive_t = (times(s, "drive", a, b) or [win + 2.6])[0]
    s.pic(sky(s, "tr_2rstorm"), a, win, W / 2, H / 2, z=1)
    s.pic(road, a, win, W / 2, H - 2, z=4)
    car = art(s, "car", 2)
    cw, chh = s.size(car)
    s.glide(car, [(a, -cw / 2, H - 4 - chh / 2), (a + 3.0, W / 2, H - 4 - chh / 2), (win - 0.5, W / 2, H - 4 - chh / 2),
                  (win, W + cw / 2, H - 4 - chh / 2)], z=14)
    for t in c.beats_in(a + 3.0, win - 0.5)[::2]:           # wipers: a sweep over the glass on every other beat
        s.sweep(t, t + 0.4, (150, 160, 190), "left", band=(8, 20), z=15)
    rainfall(s, a, win, n=22)
    # verse 3: the car pulls into the drive beside the lit house
    s.pic(sky(s, "tr_2rhouse", (6, 6, 22), (30, 26, 60)), win, b, W / 2, H / 2, fade_in=0.4, z=1)
    house_scene(s, win, b, W - 16)
    c1 = art(s, "car")
    s.glide(c1, [(drive_t - 1.0, -10, H - 4), (drive_t + 1.5, 14, H - 4), (b, 14, H - 4)], z=14)
    s.show(art(s, "porch"), drive_t + 1.5, b, W - 25, H - 10, enter="fade", exit="fade", z=15)
    for t in times(s, "lightnin", a, b) + times(s, "flashes", a, b):
        flash(s, t)
        bolt(s, t, 10, seed=40)
    rainfall(s, win, b, n=12)
    # chorus 2: the storm at its worst
    h = ch[2]
    a, b = h["a"], h["z"]
    s.pic(sky(s, "tr_2rstorm"), a, b, W / 2, H / 2, z=1)
    house_scene(s, a, b, W - 16)
    s.pic(c1, a, b, 14, H - 4, z=14)
    beats = c.beats_in(a, b)
    for k, t in enumerate(h["thunder"] + h["strike"] + beats[3::8]):
        bolt(s, t, (6, 42, 20, 32, 12)[k % 5], seed=60 + k)
        if k < len(h["thunder"]) + len(h["strike"]):
            flash(s, t)
    rainfall(s, a, b, n=26)
    # outro: the rain eases, windows go dark one by one, the porch light last
    a, b = b, end
    s.pic(sky(s, "tr_2rend", (4, 4, 16), (22, 22, 48)), a, b, W / 2, H / 2, fade_out=2.0, z=1)
    house = art(s, "house", 2)
    hw, hh = s.size(house)
    s.pic(house, a, b - 12, W - 16, H - hh / 2, z=10)
    dark = art(s, "house_dark", 2)
    s.pic(dark, b - 12, b, W - 16, H - hh / 2, fade_out=2.0, z=10)
    s.pic(c1, a, b, 14, H - 4, fade_out=2.0, z=14)
    s.show(art(s, "porch"), a, b, W - 25, H - 10, enter=None, exit="fade", exit_s=2.0, z=15)
    rainfall(s, a, b - 15, n=12)
    rainfall(s, b - 15, b - 4, n=4)
    for k, t in enumerate([t for t in (json.loads(cr.read_text()) if cr.exists() else []) if a <= t < b]):
        flash(s, t)
    s.windows = [(0.0, end)]

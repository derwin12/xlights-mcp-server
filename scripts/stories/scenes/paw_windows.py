"""PAW Patrol Theme - the upper windows and Matrix Seeds, each its own story (original rescue-team art).

    python matrix_scenes.py stories/scenes/paw_windows.py SEQ --model "Window Frame-Upper-1 Matrix" --size 13x27 --out SEQ
    python matrix_scenes.py stories/scenes/paw_windows.py SEQ --model "Window Frame-Upper-3 Matrix" --size 17x27 --out SEQ
    python matrix_scenes.py stories/scenes/paw_windows.py SEQ --model "Matrix Seeds" --size 28x27 --out SEQ

  Upper-1 (13x27)  the lookout tower all song under a sky that turns night -> day -> sunset; its beacon flashes on
                   every 'patrol', its window lights per hook beat; a white flash on the last 'patrol'
  Upper-3 (17x27)  the emblem stack: a job emblem drops in on each roll-call name and stacks up, the hooks light the
                   stack in turn on the beats; paw prints walk up the window in the other parts
  Seeds  (28x27)   the bay: waves rolling under the sun, the hovercraft crosses on 'bay', the helicopter flies over
                   in hook 2, bones bob on the water on 'double', the fire truck races along the shore in the peak
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from paw_common import (BLUE, CHORUS2, CHORUS3, FINAL, MINT, PEAK, PUP_COLOURS, PUPS, ROLL, SKY, VERSE1,  # noqa: E402
                        WHITE, YELLOW, art, choruses, fit, sky, times)


def model_arg():
    return sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else "Matrix Seeds"


MODEL = model_arg()
PREFIX = "paw_win_" + "".join(ch for ch in MODEL.lower() if ch.isalnum())
DAY = ((40, 120, 220), (150, 210, 240))
NIGHT = ((4, 10, 50), (20, 40, 110))
DUSK = ((60, 20, 90), (240, 110, 60))


def tower(s):
    c = s.cues
    W, H = s.W, s.H
    end = c.duration - 0.2
    marks = [0.2, 5.3, 27.0, end]
    for (a, b), cols, nm in zip(zip(marks, marks[1:]), (NIGHT, DAY, DUSK), ("night", "day", "dusk")):
        s.pic(sky(s, "paw_wsky" + nm, *cols), a, b, W / 2, H / 2, fade_in=0.4, fade_out=0.4, z=1)
    tw = fit(s, "lookout", W - 1)
    _, th = s.size(tw)
    ty = H - th / 2
    s.show(tw, 0.3, end, W / 2, ty, enter="bottom", exit="fade", exit_s=0.8, z=5)
    beacon = s.drawn("paw_wbeacon", 3, 2, lambda d, im: d.rectangle([0, 0, 2, 1], fill=YELLOW + (255,)))
    for t in times(s, "patrol"):
        s.pic(beacon, t, t + 0.35, W / 2, ty - th / 2, z=6)
        s.ring(t, W / 2, ty - th / 2, YELLOW, r=W * 0.9, width=1, dur=0.5, z=7)
    lit = s.drawn("paw_wlit", 2, 2, lambda d, im: d.rectangle([0, 0, 1, 1], fill=YELLOW + (255,)))
    for h in choruses(s):
        for j, t in enumerate(c.beats_in(h["a"], h["z"])):
            if j % 2 == 0:
                s.pic(lit, t, t + 0.25, W / 2, ty + th * 0.05, z=6)
    last = times(s, "patrol")[-1:]
    for t in last:
        s.wash(t, t + 0.25, WHITE, z=30, fade_out=0.2)
    s.twinkle(0.3, 5.3, (WHITE, MINT), count=4, steps=30, z=2)


def stack(s):
    c = s.cues
    W, H = s.W, s.H
    end = c.duration - 0.2
    s.pic(sky(s, "paw_wstack", (0, 20, 60), (0, 60, 120)), 0.2, end, W / 2, H / 2, fade_in=0.4, fade_out=0.6, z=1)
    calls = sorted((t, name) for name in PUPS for t in times(s, name, ROLL[0] - 0.5, ROLL[1] + 0.5))
    top, bot = H * 0.27, H * 0.73
    order = [name for _, name in calls]
    # roll call: each emblem drops into the bottom slot, the one before moves up, the older one fades
    for j, (t, name) in enumerate(calls):
        t1 = calls[j + 1][0] if j + 1 < len(calls) else CHORUS2[0]
        t2 = calls[j + 2][0] if j + 2 < len(calls) else CHORUS2[0]
        em = art(s, PUPS[name], 1)
        _, eh = s.size(em)
        s.glide(em, [(t - 0.25, W / 2, -eh / 2), (t, W / 2, bot)], z=10 + j % 2)
        s.pic(em, t, t1, W / 2, bot, z=10 + j % 2)
        s.glide(em, [(t1, W / 2, bot), (t1 + 0.2, W / 2, top)], z=10 + j % 2)
        if t2 > t1 + 0.2:
            s.pic(em, t1 + 0.2, t2, W / 2, top, fade_out=0.15, z=10 + j % 2)
        s.ring(t, W / 2, bot, PUP_COLOURS[name], r=W, width=1, dur=0.5, z=20)
    # the hooks after the roll call: the emblems take turns, two at a time, one pair per bar
    if order:
        bars = c.beats_in(CHORUS2[0], end - 0.3)[::4] + [end]
        for j, (p, q) in enumerate(zip(bars, bars[1:])):
            n1, n2 = order[(2 * j) % len(order)], order[(2 * j + 1) % len(order)]
            for nm, y, dz in ((n1, top, 0), (n2, bot, 1)):
                s.show(art(s, PUPS[nm], 1), p, q, W / 2, y, enter="pop", enter_s=0.12,
                       exit="fade" if q >= end else None, z=12 + dz)
            s.ring(p, W / 2, H / 2, PUP_COLOURS[n1], r=W, width=1, dur=0.5, z=20)
    # paw prints walk up the window before the roll call
    pw = art(s, "paw", 1, recolor={"W": "S"})
    for j, t in enumerate(c.beats_in(0.4, ROLL[0] - 0.4)):
        x = W / 2 + (-3 if j % 2 else 3)
        y = H - 4 - (j % 5) * 5
        s.pic(pw, t, t + 0.9, x, y, fade_out=0.4, z=5)
def bay(s):
    c = s.cues
    W, H = s.W, s.H
    end = c.duration - 0.2
    s.pic(sky(s, "paw_wbay", *DAY), 0.2, end, W / 2, H / 2, fade_in=0.4, fade_out=0.6, z=1)
    sun = art(s, "sun", 1)
    s.show(sun, 0.3, end, W - 6, 6, enter="fade", exit="fade", z=2)
    wv = art(s, "wave", 1)
    ww, wh = s.size(wv)
    # waves roll left -> right, two copies so the strip is always filled
    t, k = 0.2, 0
    while t < end - 0.1:
        t1 = min(end, t + 2.0)
        for off in (0, ww):
            s.glide(wv, [(t, -ww / 2 + off - ww, H - wh / 2), (t1, -ww / 2 + off, H - wh / 2)], z=4)
            s.glide(wv, [(t, -ww / 2 + off + ww, H - wh / 2), (t1, -ww / 2 + off + 2 * ww, H - wh / 2)], z=4)
        t, k = t1, k + 1
    by = (times(s, "bay", *VERSE1) or [VERSE1[0] + 3])[0]
    hc = art(s, "hovercraft", 1)
    hw, hh = s.size(hc)
    s.glide(hc, [(by - 1.0, -hw / 2, H - wh - hh / 2 + 1), (by + 2.0, W + hw / 2, H - wh - hh / 2 + 1)], z=6)
    cp = art(s, "copter", 1)
    cw, ch_ = s.size(cp)
    a, b = CHORUS2
    s.glide(cp, [(a + 0.5, W + cw / 2, 7), (a + 3.0, W / 2, 6), (b - 0.2, -cw / 2, 8)], z=7)
    dbl = (times(s, "double", *CHORUS3) or [CHORUS3[0] + 2])[0]
    bone = art(s, "bone", 1)
    for j, x in enumerate((5, 14, 23)):
        s.show(bone, dbl + 0.1 * j, CHORUS3[1], x, H - wh - 1, enter="bottom", exit="fade", hits=c.beats_in(dbl, CHORUS3[1]),
               amp=1, z=6)
    ft = art(s, "firetruck", 1)
    fw, fh = s.size(ft)
    a, b = PEAK
    s.glide(ft, [(a + 0.2, -fw / 2, H - wh - fh / 2), (b - 0.2, W + fw / 2, H - wh - fh / 2)], z=6)
    pc = art(s, "policecar", 1, flip=True)
    pw_, ph_ = s.size(pc)
    s.glide(pc, [(10.0, W + pw_ / 2, H - wh - ph_ / 2), (13.4, -pw_ / 2, H - wh - ph_ / 2)], z=6)
    for j, (t, name) in enumerate(sorted((t, n) for n in PUPS for t in times(s, n, ROLL[0] - 0.5, ROLL[1] + 0.5))):
        pp = art(s, "paw", 1, recolor={"W": {"marshall": "R", "rubble": "Y", "chase": "B", "rocky": "G",
                                              "zuma": "O", "skye": "P"}[name]})
        x = 4 + (j % 3) * 7
        s.show(pp, t - 0.05, ROLL[1] + 0.3, x, 5 + (j // 3) * 8, enter="pop", enter_s=0.12, exit="fade", z=8)
    dz = art(s, "dozer", 1)
    dw, dh = s.size(dz)
    s.glide(dz, [(FINAL[0], -dw / 2, H - wh - dh / 2), (end - 0.2, W + dw / 2, H - wh - dh / 2)], z=6)
    for t in times(s, "patrol", *FINAL):
        s.ring(t, W / 2, H / 2, (BLUE, SKY)[int(t) % 2], r=W, width=2, dur=0.6, z=20)


def build(s):
    if "Upper-1" in MODEL:
        tower(s)
    elif "Upper-3" in MODEL:
        stack(s)
    else:
        bay(s)

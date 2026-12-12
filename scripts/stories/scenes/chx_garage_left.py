"""Jonas Brothers 'Coming Home This Christmas' - the station's departures board on Matrix Garage Left (48x27,
--overlay: the native background layers show between the board's moments; the music video plays on Garage Right).

    python matrix_scenes.py stories/scenes/chx_garage_left.py SEQ --model "Matrix Garage Left" --size 48x27 --overlay --out SEQ

  intro / verse  the departures board: PARIS / ROME / LONDON rows flip to new cities every 2 bars; HOME stuck on LATE
                 (blinking red); snow falls past
  pre            'wait' ... 'ready': HOME flips to BOARDING (pine), the platform number lights
  choruses       on every 'home' the board flashes HOME big in brass over a train-blue panel, ON TIME under it
  sax solo       night: the blue train runs across the door with its windows lit, again and again, gold notes drift
  last chorus    the board: HOME - DEPARTED, then gold sparks rise as the train lifts off ('home')
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from chx_common import (BRASS, CH3, NAVY, PINE, PRE, SOLO, SRED, TRAIN, WARM, WHITE, art, board, sky,  # noqa: E402
                        times, train)

PREFIX = "chx_garage_left"
CITIES = [("PARIS", "1205"), ("ROME", "1230"), ("LONDON", "1240"), ("OSLO", "1300"), ("MADRID", "1315"),
          ("VIENNA", "1320"), ("PRAGUE", "1345"), ("DUBLIN", "1400")]


def build(s):
    c = s.cues
    W, H = s.W, s.H
    wins = []
    end = c.duration - 0.2

    def row(city, t):
        return city

    # intro -> pre: the board, rows flipping every 2 bars, HOME late (blinking) until it boards
    a = 0.4
    boarding = (times(s, "ready", *PRE) or [PRE[1] - 1.5])[0]
    b = PRE[1] - 0.1
    marks = sorted({a, b, boarding - 0.1} | set(c.bars_in(a + 0.5, b - 0.3)[1::2]))
    marks = [m for i, m in enumerate(marks) if i == 0 or m - marks[i - 1] > 0.4]
    for k, (p, q) in enumerate(zip(marks, marks[1:])):
        r1 = CITIES[k % len(CITIES)]
        r2 = CITIES[(k + 3) % len(CITIES)]
        if p >= boarding - 0.15:
            home = ("HOME GO", PINE)
        else:
            home = ("HOME LATE", SRED)
        for half, (h0, h1) in enumerate(((p, (p + q) / 2), ((p + q) / 2, q))):
            hcol = home[1] if (half == 0 or p >= boarding - 0.15) else (90, 20, 14)
            bd = board(s, W - 2, [(row(*r1), BRASS), (row(*r2), BRASS), (home[0], hcol)],
                       f"g{k}{half}{hcol[0]}")
            s.pic(bd, h0, h1, W / 2, H / 2, fade_in=0.5 if (k == 0 and half == 0) else 0,
                  fade_out=0.3 if (q == b and half == 1) else 0, z=10)
    s.snow(a, b, count=4, speed=5, z=12)
    wins.append((a, b))

    # choruses: HOME flashes on every 'home' (not in the solo / the last chorus's train)
    last_home = (times(s, "home", *CH3) or [1e9])[-1]
    for t in times(s, "home", PRE[1], last_home - 0.5):
        t0, t1 = t - 0.1, t + 1.4
        if any(not (t1 <= p or t0 >= q) for p, q in wins) or SOLO[0] - 0.5 < t < SOLO[1] + 0.5:
            continue
        panel = s.drawn("chx_gpanel", W, H, lambda d, im: d.rectangle([0, 4, W - 1, H - 5], fill=TRAIN + (255,)))
        s.pic(panel, t0, t1, W / 2, H / 2, fade_out=0.3, z=10)
        s.show(s.word("HOME", BRASS, font=6, shade=WHITE), t0, t1, W / 2, H / 2 - 4, enter="pop", exit="fade", z=14)
        s.show(s.word("ON TIME", WHITE), t0 + 0.3, t1, W / 2, H / 2 + 6, enter="fade", exit="fade", z=14)
        wins.append((t0, t1))

    # sax solo: the night train passes, windows lit, notes drifting
    a, b = SOLO[0], SOLO[1] + 1.0
    s.pic(sky(s, "chx_gnight", (0, 4, 30), (6, 30, 90)), a, b, W / 2, H / 2, fade_in=0.4, fade_out=0.4, z=2)
    tr = train(s, cars=2)
    tw, th = s.size(tr)
    bars = c.bars_in(a, b - 1.0)
    for k, t in enumerate(bars[::2]):
        flip = k % 2 == 1
        trk = train(s, cars=2, flip=flip)
        x0, x1 = (-tw / 2, W + tw / 2) if not flip else (W + tw / 2, -tw / 2)
        s.glide(trk, [(t, x0, H - 7), (min(b, t + 3.6), x1, H - 7)], z=8)
    rail = s.drawn("chx_grail", W, 1, lambda d, im: d.line([(0, 0), (W - 1, 0)], fill=(90, 90, 110, 255)))
    s.pic(rail, a, b, W / 2, H - 2, fade_in=0.4, fade_out=0.4, z=6)
    for k, t in enumerate(c.beats_in(a + 0.3, b - 1.5)[::2]):
        nt = art(s, ("note", "note2")[k % 2])
        x = 6 + (k * 11) % (W - 12)
        s.glide(nt, [(t, x, 12), (t + 1.6, x + 2, -4)], z=9)
    s.twinkle(a, b, (WHITE, WARM), count=5, z=3)
    wins.append((a, b))

    # last chorus: HOME - DEPARTED, then sparks rising as the train lifts off
    hm = times(s, "home", *CH3)
    if hm:
        t = hm[-1]
        a, b = t - 2.0, min(end, t + 2.5)
        bd = board(s, W - 2, [("HOME", BRASS), ("DEPARTED", PINE), ("BYE PARIS", WHITE)], "dep")
        s.show(bd, a, t + 0.2, W / 2, H / 2, enter="fade", exit=None, z=10)
        dot = s.drawn("chx_gspark", 1, 1, lambda d, im: d.point((0, 0), fill=BRASS + (255,)))
        for j in range(24):
            tj = t + 0.05 * j
            x = 4 + (j * 7) % (W - 8)
            s.glide(dot, [(tj, x, H), (tj + 1.2, x + (j % 3 - 1) * 3, -1)], z=12)
        for k, col in enumerate((BRASS, WHITE, BRASS)):
            s.ring(t + 0.25 * k, W / 2, H / 2, col, r=W * 0.7, width=2, dur=0.8, z=14)
        wins.append((a, b))
    s.windows = wins

"""Pitbull 'Fireball' - Matrix - 2R (48x32): a tour of the video's places, one per part of the song.

    python matrix_scenes.py stories/scenes/fireball_2r.py F:/ShowFolderQA/Pitbull-Fireball.xsq \
        --model "Matrix - 2R" --size 48x32 --out ...

intro      the alley: brick wall with the FIREBALL poster, the dancer poses beside it (hops on the bars); the car's
           headlights sweep in on 'mr worldwide'; 'roof on fire' - flames along the top
hook 1     'I'm a fireball': the fireball rolls in across the floor and bursts, FIREBALL in big letters, the drop:
           the speakeasy dance floor, three dancers kick on the beats under a chandelier, FIRE rings
verse 2    the band: Pit with the guitar players (guitars bob on the beats), gold notes
hook 2     the club goes red/gold (the video's second half): Pit and the dancer, flames on the floor, FLAME / NAME,
           ON FIRE on each 'fire'; the drop: dancers + fireball bouncing across
verse 3    'bottom of the map': M I A / U S A letters pop one per word
hook 3     as hook 2, with green / red Christmas lights strung along the top
bridge     'taking it down / bringing it back': the chandelier lowers per 'down', rises per 'back'
outro      the car in the rain under the CALIENTE wall, a Christmas wreath; fades out
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fireball_common import (CREAM, DEEP, EMBER, GOLD, GREEN, NIGHT, RED, WHITE, art, choruses,  # noqa: E402
                             drops, fire_words, times, verses)

PREFIX = "fb_2r"
W, H, CX = 48, 32, 24
G = 29          # floor row


def wall(s, a, b, hot=False):
    def draw(d, im):
        dk, ln = ((80, 14, 6, 255), (150, 40, 10, 255)) if hot else ((22, 20, 26, 255), (44, 40, 50, 255))
        d.rectangle([0, 0, W - 1, H - 1], fill=dk)
        for y in range(0, H, 3):
            d.line([(0, y), (W - 1, y)], fill=ln)
            for x in range(0 if (y // 3) % 2 else 2, W, 4):
                d.line([(x, y), (x, y + 2)], fill=ln)
    s.pic(s.drawn(f"wall48{'h' if hot else ''}", W, H, draw), a, b, CX, H / 2, fade_in=0.4, fade_out=0.4, z=2)


def floor(s, a, b, hot=False):
    col = (90, 30, 10, 255) if hot else (40, 36, 48, 255)
    s.pic(s.drawn(f"floor48{'h' if hot else ''}", W, 3, lambda d, im: d.rectangle([0, 0, W - 1, 2], fill=col)),
          a, b, CX, G + 1.5, fade_in=0.3, fade_out=0.3, z=6)


def lights(s, a, b):
    """A string of Christmas lights along the top, blinking per beat."""
    beats = [a] + s.cues.beats_in(a + 0.1, b - 0.1) + [b]
    for i, (p, q) in enumerate(zip(beats, beats[1:])):
        def draw(d, im, i=i):
            d.line([(0, 1), (W - 1, 1)], fill=(20, 60, 20, 255))
            for k, x in enumerate(range(2, W, 4)):
                d.point((x, 2), fill=((RED, GREEN, GOLD, WHITE)[(k + i) % 4]) + (255,))
        s.pic(s.drawn(f"lights{i % 4}", W, 3, draw), p, q, CX, 1.5, z=28)


def dancers(s, a, b, xs=(10, 24, 38)):
    key = art(s, "dancer")
    for k, x in enumerate(xs):
        s.show(key, a, b, x, G - 9, enter="fade", enter_s=0.3, exit="fade", exit_s=0.3,
               hits=s.cues.beats_in(a, b)[k % 2::2], amp=2, z=20)


def build(s):
    c = s.cues
    end = c.duration - 0.2
    ch = choruses(s)
    vs = verses(s)
    dr = drops(s)
    s.wash(0, end, NIGHT, z=0)
    # intro: the alley
    a, b = vs[0]
    wall(s, a, b)
    floor(s, a, b)
    s.show(art(s, "poster", 2), a, b, 16, 12, enter="fade", enter_s=1.0, exit="fade", exit_s=0.4, z=10)
    s.show(art(s, "dancer"), a, b, 38, G - 9, enter="fade", enter_s=0.8, exit="fade", exit_s=0.3,
           hits=c.bars_in(a + 1, b), amp=1, z=20)
    t = times(s, "worldwide", a, b)
    if t:
        s.sweep(t[0], t[0] + 0.8, CREAM, "left", z=12)
    fl = [art(s, "flame"), art(s, "flame2")]
    for n, t in enumerate(fire_words(s, a, b)):
        for j, x in enumerate(range(3, W, 6)):
            s.show(fl[(n + j) % 2], t + j * 0.03, t + 1.0, x, 3, enter="top", enter_s=0.15, exit="fade",
                   exit_s=0.3, z=24)
    # hooks
    for i, h in enumerate(ch):
        a, b = h["a"], h["z"]
        inside = [(p, q) for p, q in dr if a <= p < b]
        sung_end = inside[0][0] if inside else b
        hot = i > 0
        wall(s, a, b, hot=hot)
        floor(s, a, b, hot=hot)
        if i >= 2:
            lights(s, a, b)
        if i == 0:      # the fireball rolls in and bursts
            tb = h["balls"][0] if h["balls"] else a + 0.5
            s.glide(art(s, "fireball", 2), [(a, -12, G - 10), (tb + 0.4, CX, G - 10)], z=24)
            s.wash(tb + 0.4, tb + 0.7, WHITE, z=40, fade_out=0.3)
            for k, col in enumerate((WHITE, GOLD, EMBER, RED)):
                s.ring(tb + 0.4 + k * 0.12, CX, G - 10, col, r=40, width=4, dur=0.8)
            s.show(s.word("FIREBALL", GOLD, font=6, shade=DEEP), tb + 0.5, sung_end + 1.0, CX, 8, enter="pop", z=30)
        elif i == 3:    # 'bringing it back': the chandelier rises per 'back'
            backs = times(s, "back", a, sung_end)
            pts = [(a, CX, 18)]
            for k, t in enumerate(backs):
                pts += [(t - 0.05, CX, pts[-1][2]), (t + 0.2, CX, 18 - (k + 1) * 14 / max(1, len(backs)))]
            pts.append((sung_end, CX, pts[-1][2]))
            pts = [p for j, p in enumerate(pts) if j == 0 or p[0] > pts[j - 1][0]]
            s.glide(art(s, "chandelier", 2), pts, z=18)
            for t in backs:
                s.show(s.word("BACK", (GREEN, WHITE)[int(t) % 2], font=6, shade=(0, 70, 20)), t, t + 0.8, CX, G - 4,
                       enter="bottom", enter_s=0.15, exit="fade", exit_s=0.2, z=30)
        else:           # the red room: Pit and the dancer, flames on the floor
            s.show(art(s, "pit"), a, sung_end, 14, G - 9, enter="fade", enter_s=0.3, exit="fade", exit_s=0.3,
                   hits=c.beats_in(a, sung_end)[::2], amp=1, z=20)
            s.show(art(s, "dancer"), a, sung_end, 34, G - 9, enter="fade", enter_s=0.3, exit="fade", exit_s=0.3,
                   hits=c.beats_in(a, sung_end)[1::2], amp=2, z=20)
            beats = [a] + c.beats_in(a + 0.1, sung_end - 0.1) + [sung_end]
            for k, (p, q) in enumerate(zip(beats, beats[1:])):
                for j, x in enumerate(range(2, W, 7)):
                    s.pic(fl[(k + j) % 2], p, q, x + 0.5, G - 2, z=22)
            for t in times(s, "flame", a, b):
                s.show(s.word("FLAME", GOLD, font=6, shade=DEEP), t, t + 2.0, CX, 6, enter="top", z=30)
            for t in times(s, "name", a, b):
                s.show(s.word("MY NAME", WHITE, font=6, shade=RED), t, t + 2.0, CX, 6, enter="pop", z=30)
            for n, t in enumerate(times(s, "fire", a, b)):
                if any(abs(t - u) < 0.3 for u in h["balls"]):
                    continue
                s.show(s.word("ON FIRE", (RED, GOLD)[n % 2], font=6, shade=DEEP), t, t + 1.4, CX, 6, enter="pop",
                       enter_s=0.15, exit="fade", exit_s=0.3, z=30)
        for p, q in inside:     # the drops: the dance floor
            s.show(art(s, "chandelier", 2), p, q, CX, 6, enter="top", enter_s=0.4, exit="fade", exit_s=0.3,
                   hits=c.bars_in(p, q), amp=1, z=14)
            dancers(s, p, q)
            if i:
                bt = c.beats_in(p, q - 0.4)
                pts = [(t, 4 + (W - 8) * k / max(1, len(bt) - 1), (G - 12, G - 20)[k % 2]) for k, t in enumerate(bt)]
                if len(pts) > 1:
                    s.glide(art(s, "fireball"), pts, z=26)
            for k, t in enumerate(c.bars_in(p, q)):
                s.ring(t, CX, G - 8, (RED, GOLD, GREEN, WHITE)[k % 4], r=30, width=2, dur=0.6)
    # verse 2: the band
    a, b = vs[1]
    wall(s, a, b)
    floor(s, a, b)
    s.show(art(s, "pit"), a, b, CX, G - 9, enter="fade", enter_s=0.4, exit="fade", exit_s=0.3,
           hits=[t for _, t, _ in c.words if a <= t < b][::2], amp=1, z=20)
    for k, x in enumerate((8, 40)):
        s.show(art(s, "guitar"), a, b, x, G - 8, enter="fade", enter_s=0.4, exit="fade", exit_s=0.3,
               hits=c.beats_in(a, b)[k::2], amp=1, z=20)
    for k, t in enumerate(c.beats_in(a, b - 1.6)[::2]):
        x = (8, 40, 14, 34)[k % 4]
        s.glide(art(s, "note"), [(t, x, 14), (t + 1.6, x + 2, -4)], z=24)
    # verse 3: M I A / U S A
    a, b = vs[2]
    wall(s, a, b, hot=True)
    floor(s, a, b, hot=True)
    s.show(art(s, "pit"), a, b, 8, G - 9, enter="fade", enter_s=0.4, exit="fade", exit_s=0.3,
           hits=[t for _, t, _ in c.words if a <= t < b][::2], amp=1, z=20)
    letters = [(w, t) for w, t, _ in c.words if 118.8 <= t < 120.6 and len(w) == 1]
    for k, (w, t) in enumerate(letters[:6]):
        x = 20 + (k % 3) * 9
        y = 7 if k < 3 else 18
        col = (WHITE, RED, GREEN)[k % 3] if k < 3 else (RED, WHITE, (60, 90, 255))[k % 3]
        s.show(s.word(w.upper(), col, font=6, shade=DEEP), t, t + 3.0, x, y, enter="pop", enter_s=0.15, exit="fade",
               exit_s=0.4, z=30)
    # bridge: the chandelier lowers per 'down'
    a, b = vs[3]
    wall(s, a, b)
    floor(s, a, b)
    dancers(s, a, b, xs=(8, 40))
    downs = times(s, "down", a, b)
    pts = [(a, CX, 4)]
    for k, t in enumerate(downs):
        pts += [(t - 0.05, CX, pts[-1][2]), (t + 0.2, CX, 4 + (k + 1) * 14 / max(1, len(downs)))]
    pts.append((b, CX, pts[-1][2]))
    pts = [p for j, p in enumerate(pts) if j == 0 or p[0] > pts[j - 1][0]]
    s.glide(art(s, "chandelier", 2), pts, z=18)
    for t in downs:
        s.show(s.word("DOWN", (GOLD, EMBER)[int(t) % 2], font=6, shade=DEEP), t, t + 0.8, CX, G - 4, enter="top",
               enter_s=0.15, exit="fade", exit_s=0.2, z=30)
    # outro: the car in the rain under the CALIENTE wall
    a, b = vs[4]
    wall(s, a, end)
    floor(s, a, end)
    s.show(s.word("CALIENTE", (255, 230, 200), font=6, shade=(90, 40, 20)), a, end, CX, 6, enter="fade",
           enter_s=1.0, exit="fade", exit_s=1.5, z=10)
    s.glide(art(s, "car"), [(a, -12, G - 4), (a + 3, CX, G - 4), (end, CX, G - 4)], z=14)
    s.show(art(s, "santa"), a + 3, end, CX - 4, G - 10, enter="top", enter_s=0.5, exit="fade", exit_s=1.5, z=15)
    drop = s.drawn("rain", 1, 2, lambda d, im: d.line([(0, 0), (0, 1)], fill=(120, 140, 200, 255)))
    for k in range(int((end - a) / 0.05)):
        t = a + k * 0.05
        x = (k * 11) % W
        s.glide(drop, [(t, x, -2), (t + 0.8, x - 1, G)], z=24)
    tb = times(s, "fireball", a)
    if tb:
        s.wash(tb[-1], tb[-1] + 0.4, EMBER, z=8, fade_out=0.4)
    s.windows = [(0.0, end)]

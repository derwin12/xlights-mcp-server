"""Boney M. 'Rivers of Babylon' - lyric moments on the mega trees (--overlay, over the native layers from
replace_shaders.py). Objects at most ~half the tree wide (a 360 tree shows ~16 of 32 strings to the street); only
backgrounds (the river at the foot of the tree) and moving things (the schooner) go all the way round.

    python matrix_scenes.py stories/scenes/rob_tree.py SEQ --model "AA Mega Super Tree" --size 32x75 --overlay --out SEQ
    python matrix_scenes.py stories/scenes/rob_tree.py SEQ --model "AA Mega Tree" --size 28x50 --overlay --out SEQ

  intro      the sun climbs out of the sea, the river rolling round the foot of the tree
  'river'    the river rises round the foot of the tree and rolls (a few bars)
  'babylon'  the stepped tower rises out of the ground; 'zion' - the far city with a star bursting over it
  'wept' / 'down'  a cloud drifts in and rains into the river
  verse      chains on 'captivity' that snap apart on the beat; the lyre (the song asked for) on 'sing' / 'song',
             notes rising; the tower under the moon on 'strange' (land)
  break      the schooner sails up round the cone, three laps
  bridge     a heart on 'heart', a candle on 'meditation', notes on 'words', the moon and stars on 'tonight'
  late hooks the steel drum hops on the beats, a palm sways; outro: the sunset, the schooner sailing away
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rob_common as RC  # noqa: E402
from rob_common import HIB, RIVER, SEA, SUN, WHITE, art, fit, times, water  # noqa: E402

PREFIX = "rob_tree"


def build(s):
    c = s.cues
    W, H = s.W, s.H
    X = W / 2
    Y = lambda f: H * f                                   # noqa: E731
    FW = 17 if W >= 30 else 15                            # the strings seen from the street (~half round the cone)
    FY = round(0.7 * H / W, 2)                            # rows sit closer than strings: draw pictures taller
    big = lambda name, k=1.0, **kw: fit(s, name, FW * k, fmax=3.0, fy=FY, **kw)   # noqa: E731
    G = round(Y(0.78))                                    # ground line (the river below it)
    end = c.duration - 0.25
    wins = []

    # stretches kept clear of scenes: the Kaleidoscope Jewels shader plays there (put_shader.py in build_prod.sh)
    reserved = [(141.3, 158.5), (195.0, 214.0)]

    def free(a, b):
        return all(b <= p or a >= q for p, q in wins + reserved)

    def win(a, b):
        wins.append((a, b))

    def burst(t, y, cols=(WHITE, SUN)):
        for k, col in enumerate(cols):
            s.ring(t + 0.2 * k, X, y, col, r=W * (0.8 - 0.2 * k), width=2, dur=0.7)

    def river(a, b, deep=RIVER, light=SEA):
        """The river round the foot of the tree, rolling (a new phase every 0.15 s)."""
        h = H - G
        t, k = a, 0
        while t < b - 0.05:
            q = min(b, t + 0.15)
            s.pic(water(s, W, h, (k % 12) / 12, deep, light, key="tw"), t, q, X, G + h / 2,
                  fade_in=0.4 if k == 0 else 0, fade_out=0.4 if q >= b else 0, z=14)
            t, k = q, k + 1

    def notes(a, b, x0):
        nt = big("note", 0.4)
        for j, t in enumerate(c.beats_in(a + 0.2, b - 0.8)):
            x = x0 + (j % 3 - 1) * 3
            s.glide(nt, [(t, x, Y(0.5)), (t + 1.2, x + (2 if j % 2 else -2), Y(0.15))], z=22)

    def scene(a, b, fn):
        b = min(b, end)
        if b - a < 0.6 or not free(a, b):
            return False
        fn(a, b)
        win(a, b)
        return True

    # intro: the sun rises out of the sea
    a, b = 0.4, (RC.PARTS[0][1][1] if RC.PARTS else 18.0) - 0.2
    sun = big("sun", 1.0)
    sw, sh = s.size(sun)
    s.pic(sun, a, b, X, G + sh / 2, to=(X, Y(0.3)), fade_in=1.0, z=12)
    river(a, b)
    win(a, b)

    # 'river': the river rises and rolls for two bars
    for t in times(s, "river"):
        bars = c.bars_in(t + 0.5, t + 6)
        q = bars[1] if len(bars) > 1 else t + 4
        scene(t - 0.1, q, lambda p, q: river(p, q))

    # 'babylon': the tower rises out of the ground; 'zion': the city with a star bursting over it
    for k, t in enumerate(times(s, "babylon")):
        def tower(p, q):
            tw = big("tower", 0.95)
            ww, hh = s.size(tw)
            s.pic(tw, p, p + 0.6, X, G + hh / 2, to=(X, G - hh / 2), z=18)
            s.hold(tw, p + 0.6, q, X, G - hh / 2, fade_out=0.3, z=18)
            s.twinkle(p, q, (SUN, WHITE), count=4, z=13)
        scene(t - 0.1, t + 2.4, tower)
    for t in times(s, "zion"):
        def city(p, q, t=t):
            ct = big("city", 0.95)
            ww, hh = s.size(ct)
            s.show(ct, p, q, X, G - hh / 2, enter="bottom", exit="fade", z=18)
            st = big("star", 0.7)
            sy = G - hh - s.size(st)[1] / 2 + 2
            s.show(st, t + 0.3, q, X, sy, enter="pop", exit="fade", z=24)
            burst(t + 0.3, sy)
        scene(t - 0.2, t + 2.6, city)

    # 'wept' / 'down' (we sat down and wept): a cloud rains into the river
    for t in times(s, "wept") + times(s, "down"):
        def rain(p, q):
            cl = big("cloud", 1.0)
            cw, chh = s.size(cl)
            s.show(cl, p, q, X, Y(0.05) + chh / 2, enter="left", exit="fade", z=20)
            dr = big("drop", 0.25)
            for j in range(14):
                tj = p + 0.4 + (q - p - 1.2) * j / 14
                x = X + (j * 5 % 11 - 5)
                s.glide(dr, [(tj, x, Y(0.05) + chh), (tj + 0.7, x, G)], z=19)
            river(p, q)
        scene(t - 0.1, t + 2.8, rain)

    # verse: chains snap on 'captiv'; the lyre on 'sing' / 'song'; the tower under the moon on 'strange'
    for t in times(s, "captiv") + times(s, "wicked"):
        def chains(p, q):
            ch = big("chainL", 0.5)
            cw, chh = s.size(ch)
            snap_t = c.beat_after(p + 0.8)
            s.pic(ch, p, snap_t, X - cw / 2 + 1, Y(0.45), fade_in=0.2, z=20)
            s.pic(ch, p, snap_t, X + cw / 2 - 1, Y(0.45), fade_in=0.2, z=20)
            s.pic(ch, snap_t, q, X - cw / 2 + 1, Y(0.45), to=(X - W * 0.4, Y(0.6)), z=20)
            s.pic(ch, snap_t, q, X + cw / 2 - 1, Y(0.45), to=(X + W * 0.4, Y(0.6)), z=20)
            burst(snap_t, Y(0.45), (WHITE,))
        scene(t - 0.1, t + 2.2, chains)
    for t in times(s, "sing") + times(s, "song"):
        def lyre(p, q):
            ly = big("lyre", 0.95)
            s.show(ly, p, q, X, Y(0.45), enter="pop", exit="fade", hits=c.beats_in(p + 0.4, q - 0.3), amp=2, z=20)
            notes(p, q, X)
        scene(t - 0.1, t + 2.4, lyre)
    for t in times(s, "strange"):
        def land(p, q):
            tw = big("tower", 0.95)
            ww, hh = s.size(tw)
            s.show(tw, p, q, X, G - hh / 2, enter="fade", exit="fade", z=18)
            mn = big("moon", 0.5)
            s.show(mn, p + 0.3, q, X + 3, G - hh - s.size(mn)[1] / 2 - 2, enter="fade", exit="fade", z=19)
            s.twinkle(p, q, (WHITE,), count=6, z=13)
        scene(t - 0.1, t + 2.6, land)

    # the instrumental break(s): the schooner sails up round the cone, three laps
    for name, (a, b) in RC.PARTS:
        if name.startswith("inst") and b - a > 4:
            def sail(p, q):
                bt = big("boat", 1.0)
                bw, bh = s.size(bt)
                laps = 3
                y_lo, y_hi = G - bh / 2 - 1, Y(0.2)
                for j in range(laps):                     # each lap: once round the cone, climbing
                    t0, t1 = p + (q - p) * j / laps, p + (q - p) * (j + 1) / laps
                    y0 = y_lo + (y_hi - y_lo) * j / laps
                    y1 = y_lo + (y_hi - y_lo) * (j + 1) / laps
                    s.pic(bt, t0, t1, -bw / 2, y0, to=(W + bw / 2, y1), z=20)
                river(p, q)
            a2 = max([a + 0.2] + [q for p, q in wins if p < a + 1.0 and q > a])   # after a scene running into it
            scene(a2 + 0.1, b - 0.2, sail)

    # bridge: heart, candle, notes, moon and stars
    for t in times(s, "heart"):
        scene(t - 0.1, t + 2.0, lambda p, q: (s.show(big("heart", (18 if W >= 30 else 14) / FW), p, q, X, Y(0.42), enter="pop", exit="fade",
                                                     hits=c.beats_in(p + 0.4, q - 0.3), amp=2, z=20),
                                              burst(p + 0.1, Y(0.42), (HIB, WHITE))))
    for t in times(s, "meditat"):
        scene(t - 0.1, t + 2.6, lambda p, q: (s.show(big("candle", 0.6), p, q, X, Y(0.45), enter="fade",
                                                     exit="fade", z=20),
                                              s.twinkle(p, q, (SUN,), count=5, z=13)))
    for t in times(s, "word"):
        scene(t - 0.1, t + 2.0, lambda p, q: notes(p, q, X))
    for t in times(s, "tonight"):
        scene(t - 0.1, t + 2.4, lambda p, q: (s.show(big("moon", 0.6), p, q, X, Y(0.3), enter="fade", exit="fade",
                                                     z=20),
                                              s.twinkle(p, q, (WHITE, SUN), count=10, z=13)))

    # the hooks after the bridge: the steel drum hops on the beats, a palm in the free bars
    late = [ab for n, ab in RC.PARTS if n.startswith("ch")][1:]
    for k, (a, b) in enumerate(late):
        bars = [a] + c.bars_in(a + 0.5, b - 0.5) + [b]
        for j, (p, q) in enumerate(zip(bars, bars[1:])):
            if not free(p, q):
                continue
            name = "drum" if (j + k) % 2 == 0 else "palm"
            spr = big(name, 0.95, flip=bool(j % 4 == 3))
            ww, hh = s.size(spr)
            s.hold(spr, p, q, X, G - hh / 2, hits=c.beats_in(p + 0.1, q - 0.2) if name == "drum" else (),
                   amp=2, fade_in=0.2, fade_out=0.2, z=17)
            win(p, q)

    # outro: the sunset; the schooner sails away round the cone
    if RC.PARTS:
        a = RC.PARTS[-1][1][0]
        b = end
        if b - a > 2 and free(a, b):
            ss = RC.sunset(s, W, G, key="tss")
            s.pic(ss, a, b, X, G / 2, fade_in=1.0, fade_out=1.5, z=10)
            bt = big("boat", 1.0, flip=True)
            bw, bh = s.size(bt)
            s.pic(bt, a, b, W + bw / 2, G - bh / 2, to=(-bw / 2, G - bh / 2), z=20)
            river(a, b)
            win(a, b)
    s.windows = wins

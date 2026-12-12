"""Bob Rivers 'Decorations' - Matrix-mini-left / -right (25x24 each, one stage): two houses side by side - ours on
the left, the neighbour's on the right - and things cross the wall between them.

    python matrix_scenes.py stories/scenes/decor_minis.py SEQ --model "Matrix-mini-left,Matrix-mini-right" --out SEQ

  lights     our roofline fills in bar by bar; the neighbour's house stays dark - his face appears at the window on
             'stare'
  roof       Santa lands on our roof; the neighbour shakes his head on the beats
  hook 1     an extension cord runs from his house to ours, sparks travel along it on the beats; on 'power' both
             houses stutter
  hook 2     the fire truck drives across both on 'fire'; green radiation rings round our house
  3 a.m.     he leans out shouting, a red '!'; our man waves back from the left
  winter     snow on both roofs, then a spring lawn - eggs in both yards
  amen       three nuns dance across from one house to the other
  manger     the star travels across, the wise men follow it from his side to ours
  fa la      a summer beach over both: Santas run across
  last hook  he gave in - BOTH houses blaze, his face smiling at the window, colours cycling per beat
  the end    both houses glowing, fading out
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from decor_common import (AMEN, C9, CHORUS1, CHORUS2, FALA, FINAL, FIRE, LIGHTS, MANGER, NEIGHBOUR, OUTRO, ROOF,  # noqa: E402
                          SURF, TINSEL, WHITE, WINTER, art, blink_pics, house, sky, snowfall, sun, times, walker)

PREFIX = "decor_minis"
L, R = "Matrix-mini-left", "Matrix-mini-right"
HW, HH = 21, 16


def build(s):
    c = s.cues
    end = c.duration - 0.2
    sl, sr = s.on(L), s.on(R)
    lx, ly = s.center(L)
    rx, ry = s.center(R)
    ltop, rtop = ly - sl.H / 2, ry - sr.H / 2
    lbot, rbot = ly + sl.H / 2, ry + sr.H / 2

    def bg(a, b, key, top, bot, fi=0.5, fo=0.5):
        for st in (sl, sr):
            st.pic(sky(st, key, top, bot), a, b, st.W / 2, st.H / 2, fade_in=fi, fade_out=fo, z=1)

    night = ((2, 2, 14), (16, 14, 50))

    def ours(a, b, lit=1.0, seed=0, fi=0.0, fo=0.0):
        sl.pic(house(sl, HW, HH, lit, seed=seed, key="dc_mh"), a, b, sl.W / 2, sl.H - HH / 2, fade_in=fi,
               fade_out=fo, z=5)

    def theirs(a, b, lit=0.0, seed=7, fi=0.0, fo=0.0):
        sr.pic(house(sr, HW, HH, lit, seed=seed, key="dc_mh"), a, b, sr.W / 2, sr.H - HH / 2, fade_in=fi,
               fade_out=fo, z=5)

    win_y = sr.H - HH + HH * 2 // 5 + 2 + 1          # his left window (house() places windows at w//5)
    win_x = HW // 5 + 1 + (sr.W - HW) / 2
    face = s.drawn("dc_minface", 4, 3, lambda d, im: (d.rectangle([0, 0, 3, 2], fill=(250, 208, 180, 255)),
                                                      d.point((1, 1), fill=(16, 16, 22, 255)),
                                                      d.point((2, 1), fill=(16, 16, 22, 255)),
                                                      d.line([(0, 0), (3, 0)], fill=(64, 64, 216, 255))))
    smile = s.drawn("dc_minsmile", 4, 3, lambda d, im: (d.rectangle([0, 0, 3, 2], fill=(250, 208, 180, 255)),
                                                        d.point((0, 2), fill=(160, 60, 60, 255)),
                                                        d.point((3, 2), fill=(160, 60, 60, 255)),
                                                        d.line([(1, 2), (2, 2)], fill=(160, 60, 60, 255)),
                                                        d.line([(0, 0), (3, 0)], fill=(64, 64, 216, 255))))

    # lights: ours fills in, his stays dark, his face at the window on 'stare'
    a, b = 0.4, ROOF[0]
    bg(a, b + 0.3, "dc_mnight", *night, fo=0.0)
    marks = [a] + c.bars_in(LIGHTS[0], b) + [b]
    for k, (t0, t1) in enumerate(zip(marks, marks[1:])):
        ours(t0, t1, min(1.0, k / max(1, len(marks) - 2)), fi=0.8 if k == 0 else 0)
    theirs(a, b, fi=0.8)
    stare = (times(s, "stare", a, b) or [16.2])[0]
    sr.show(face, stare, b, win_x, win_y, enter="pop", exit=None, z=7)

    # roof: Santa on our roof, he shakes his head
    a, b = ROOF
    bg(a + 0.3, b, "dc_mnight", *night, fi=0.0, fo=0.0)
    ours(a, b, 1.0, seed=1)
    theirs(a, b)
    santa = (times(s, "santa", a, b) or [a + 0.6])[0]
    roof_y = sl.H - HH
    sl.glide(art(s, "santa"), [(santa, sl.W / 2 + 4, -7), (santa + 0.6, sl.W / 2 + 4, roof_y + 1),
                               (b, sl.W / 2 + 4, roof_y + 1)], z=10)
    beats = [a] + c.beats_in(a + 0.2, b) + [b]
    for k, (t0, t1) in enumerate(zip(beats, beats[1:])):
        sr.pic(face, t0, t1, win_x + (1 if k % 2 else -1) * 0.6, win_y, z=7)

    # hook 1: the extension cord from his house to ours, sparks along it
    a, b = CHORUS1
    bg(a, b, "dc_mnight", *night, fi=0.0, fo=0.0)
    stations = times(s, "station", a, b)
    st = stations[0] if stations else a + 5
    on_l, off_l = house(sl, HW, HH, 1.0, seed=2, key="dc_mh"), house(sl, HW, HH, 0.0, seed=2, key="dc_mh")
    sl.pic(on_l, a, st, sl.W / 2, sl.H - HH / 2, z=5)
    blink_pics(sl, on_l, off_l, st, st + 2.2, sl.W / 2, sl.H - HH / 2, z=5, seed=3)
    sl.pic(on_l, st + 2.2, b, sl.W / 2, sl.H - HH / 2, z=5)
    theirs(a, b)
    cy = lbot - 3
    cord_w = round(rx - lx)
    cord = s.drawn(f"dc_cord{cord_w}", cord_w, 1, lambda d, im: d.line([(0, 0), (cord_w - 1, 0)],
                                                                         fill=(40, 120, 40, 255)))
    s.pic(cord, a + 0.5, b, (lx + rx) / 2, cy, z=8)
    spark = art(s, "spark")
    for t in c.beats_in(a + 0.6, b - 0.6):
        s.glide(spark, [(t, rx - 4, cy), (t + 0.5, lx + 4, cy)], z=9)
    for t in times(s, "power", a, b):
        s.wash(t, t + 0.08, WHITE, z=30)

    # hook 2: the fire truck crosses both, radiation rings
    a, b = CHORUS2
    bg(a, b, "dc_mnight", *night, fi=0.0, fo=0.0)
    ours(a, b, 1.0, seed=3)
    theirs(a, b)
    fire = (times(s, "fire", a, b) or [a + 4])[0]
    truck = art(s, "firetruck")
    s.glide(truck, [(fire - 1.0, rx + sr.W / 2 + 9, lbot - 4), (fire + 2.5, lx - sl.W / 2 - 9, lbot - 4)], z=12)
    for t in times(s, "radiat", a, b):
        for k in range(3):
            sl.ring(t + k * 0.4, sl.W / 2, sl.H - HH / 2, (120, 255, 80), r=14, width=1, dur=0.6)
    nbr = (times(s, "neighbor", a + 5, b) or [b - 3])[0]
    sr.show(face, nbr, b, win_x, win_y, enter="pop", exit=None, z=7)

    # 3 a.m.: he shouts, our man waves
    a, b = NEIGHBOUR
    bg(a, b, "dc_mnight", *night, fi=0.0, fo=0.0)
    ours(a, b, 1.0, seed=4)
    theirs(a, b, 0.0)
    hey = (times(s, "hey", a, b) or [a + 3])[0]
    sr.show(art(s, "neighbour"), hey, b, sr.W - 6, sr.H - 7, enter="bottom", enter_s=0.3, exit="fade", exit_s=0.3,
            hits=c.beats_in(hey + 0.4, b - 0.4), amp=1, z=10)
    sr.show(s.word("!", FIRE, font=6), hey + 0.2, b, sr.W - 3, 4, enter="pop", exit="fade", exit_s=0.3, z=11)
    sl.show(art(s, "guy"), a + 0.4, b, 5, sl.H - 7, enter="bottom", enter_s=0.4, exit="fade", exit_s=0.3,
            hits=c.beats_in(a + 1, b - 0.4), amp=1, z=10)

    # winter -> spring
    a, b = WINTER
    egg = (times(s, "easter", a, b) or [b - 2.5])[0]
    spring = egg - 6.0
    bg(a, spring, "dc_mwint", (6, 8, 30), (40, 60, 110), fi=0.3, fo=0.6)
    bg(spring - 0.6, b, "dc_mspring", (90, 160, 225), (180, 225, 245), fi=0.6, fo=0.3)
    ours(a, b, 1.0, seed=5)
    theirs(a, b)
    snowfall(s, a, spring - 2.0, lx - sl.W / 2, rx + sr.W / 2, n=10, seed=41, key="flake_s", top=ltop - 3,
             bottom=lbot + 3, z=20)
    for st, eggs in ((sl, ("egg_p", "egg_y")), (sr, ("egg_t", "egg_p"))):
        for k, e in enumerate(eggs):
            st.show(art(s, e), egg + k * 0.3, b, 3 + k * (st.W - 6), st.H - 2, enter="pop", exit="fade",
                    exit_s=0.3, z=8)

    # amen: nuns dance across
    a, b = AMEN
    bg(a, b, "dc_mday", (110, 170, 230), (230, 220, 190), fi=0.3, fo=0.3)
    nun, nun_up = art(s, "nun"), art(s, "nun_up")
    for k in range(3):
        walker(s, [nun, nun_up] if k % 2 else [nun_up, nun], a + k * 0.5, b, (lx - sl.W / 2 - 5 - k * 9, lbot - 6),
               (rx + sr.W / 2 + 5 - k * 9, lbot - 6), z=10)

    # manger: the star crosses, the wise men follow it from his side to ours
    a, b = MANGER
    bg(a, b, "dc_mbeth", (2, 2, 20), (24, 16, 50), fi=0.4, fo=0.4)
    s.glide(art(s, "star"), [(a, rx + 6, ltop + 5), (b, lx - 2, ltop + 5)], z=6)
    wise = (times(s, "wise", a, b) or [a + 3.5])[0]
    for k, key in enumerate(("wiseman", "wiseman2", "wiseman")):
        walker(s, [art(s, key), art(s, key, flip=True)], wise + k * 0.9, b, (rx + sr.W / 2 + 6, lbot - 6.5),
               (lx - sl.W / 2 + 4 + k * 10, lbot - 6.5), z=10)
    s.twinkle(a, b, (WHITE, TINSEL), count=4, z=2) if hasattr(s, "twinkle") else None

    # fa la: the beach over both, Santas run across
    a, b = FALA
    for st in (sl, sr):
        sand_y = st.H - 6
        st.pic(sky(st, "dc_mbeach", (90, 170, 230), (200, 230, 250)), a, b, st.W / 2, st.H / 2, fade_in=0.5,
               fade_out=0.5, z=1)
        sea = st.drawn(f"dc_msea{st.W}", st.W, 3, lambda d, im, w=st.W: (d.rectangle([0, 0, w - 1, 2],
                                                                                       fill=(30, 140, 170, 255)),
                                                                          d.line([(0, 0), (w - 1, 0)],
                                                                                 fill=(72, 200, 200, 255))))
        sand = st.drawn(f"dc_msand{st.W}", st.W, 6, lambda d, im, w=st.W: d.rectangle([0, 0, w - 1, 5],
                                                                                       fill=(230, 200, 140, 255)))
        st.pic(sea, a, b, st.W / 2, sand_y - 1.5, fade_in=0.5, fade_out=0.5, z=2)
        st.pic(sand, a, b, st.W / 2, st.H - 3, fade_in=0.5, fade_out=0.5, z=2)
    sr.show(sun(sr, 3), a, b, sr.W - 5, 5, enter="top", enter_s=0.6, exit="fade", exit_s=0.5, z=3)
    k1, k2 = art(s, "santa_beach"), art(s, "santa_beach2")
    fa = times(s, "fa", a, b)[::2] or c.bars_in(a, b)[::2]
    for k, t in enumerate(fa):
        go = k % 2 == 0
        x0, x1 = (lx - sl.W / 2 - 6, rx + sr.W / 2 + 6) if go else (rx + sr.W / 2 + 6, lx - sl.W / 2 - 6)
        walker(s, [k1, k2], t, min(b, t + 3.0), (x0, lbot - 7), (x1, lbot - 7), z=10)
        s.ring(t, (lx + rx) / 2, lbot - 8, SURF, r=10, width=1, dur=0.4)

    # the last hook: both houses blaze, he smiles; the end: both glow and fade
    a, b = FINAL[0], end
    bg(a, b, "dc_mnight2", *night, fi=0.4, fo=2.0)
    beats = [a] + c.beats_in(a + 0.2, OUTRO[0]) + [OUTRO[0]]
    for k, (t0, t1) in enumerate(zip(beats, beats[1:])):
        ours(t0, t1, 1.0, seed=10 + k % 5)
        theirs(t0, t1, min(1.0, 0.3 + k / 8), seed=20 + k % 5)
    ours(OUTRO[0], b, 1.0, seed=10, fo=2.0)
    theirs(OUTRO[0], b, 1.0, seed=20, fo=2.0)
    sr.pic(smile, a + 1.0, b, win_x, win_y, fade_out=2.0, z=7)
    for t in times(s, "decorat", a, b):
        sl.ring(t, sl.W / 2, sl.H - HH / 2, TINSEL, r=14, width=1, dur=0.6)
        sr.ring(t, sr.W / 2, sr.H - HH / 2, TINSEL, r=14, width=1, dur=0.6)
    for st in (sl, sr):
        st.twinkle(a, b, C9, count=5, z=3)
    s.windows = [(0.0, c.duration)]

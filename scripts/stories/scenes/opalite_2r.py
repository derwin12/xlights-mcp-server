"""Opalite - Matrix - 2R (48x32): the music video's places, one per part of the song.

    python matrix_scenes.py stories/scenes/opalite_2r.py F:/ShowFolderQA/Taylor-Swift-Opalite.xsq \
        --model "Matrix - 2R" --size 48x32 --out ...

verse 1    the cocktail bar: neon COCKTAILS sign, drinks slide along the counter on the beats
chorus 1   the pool table: balls break and roll on the beats; lightning flashes; an opal ball on 'opalite'
verse 2    the Christmas party: a tree, presents, string lights blinking
chorus 2   the 'Opalite' infomercial: a big spray bottle sprays sparkles, OPALITE in pink
bridge     the storm, then the car hits the 'speed bump' and drives off into the night
chorus 3   the talk show: sofa, desk and mic, STARRING, applause sparkles, AMAZING at the end
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from opalite_common import AQUA, GOLD, GREEN, LAV, OPAL, PINK, RED, TEAL, WHITE, art, choruses, times  # noqa: E402

PREFIX = "op_2r"
W, H, CX = 48, 32, 24


def rect(s, name, w, h, col, outline=None):
    def draw(d, im):
        d.rectangle([0, 0, w - 1, h - 1], fill=col + (255,), outline=(outline + (255,)) if outline else None)
    return s.drawn(name, w, h, draw)


def cut(s, a, b):
    """Scene change: a quick white flash."""
    s.wash(a, a + 0.25, WHITE, z=40, fade_out=0.2)


def bar_scene(s, a, b):
    c = s.cues
    s.wash(a, b, (25, 8, 20), z=0, fade_in=1.0)
    s.show(s.word("COCKTAILS", PINK), a + 0.5, b, CX, 4, enter="fade", enter_s=1.0, z=20)
    for i, bar in enumerate(c.bars_in(a + 1, b)):      # the neon sign buzzes every other bar
        if i % 2:
            s.pic(s.word("COCKTAILS", (255, 180, 220)), bar, bar + 0.15, CX, 4, z=21)
    s.show(rect(s, "counter", 48, 3, (120, 70, 35)), a, b, CX, 27, enter="fade", z=15)
    s.show(rect(s, "counter_top", 48, 1, (200, 140, 80)), a, b, CX, 25, enter="fade", z=16)
    glasses = [art(s, "martini"), art(s, "tumbler")]
    for i, t in enumerate(c.beats_in(a + 2, b - 3)[::4]):     # drinks slide down the bar
        g = glasses[i % 2]
        gy = 25 - s.size(g)[1] / 2
        s.glide(g, [(t, -5, gy), (t + 1.6, 8 + (i * 9) % 32, gy), (t + 3.0, 8 + (i * 9) % 32, gy)], z=18)
    s.twinkle(a, b, (PINK, GOLD), count=4, z=2)


def pool_scene(s, a, b, h):
    c = s.cues
    s.wash(a, b, (5, 10, 5), z=0)
    s.show(rect(s, "table", 44, 22, (0, 110, 40), (110, 60, 25)), a, b, CX, 17, enter="fade", enter_s=0.6, z=10)
    s.show(rect(s, "rail", 46, 24, (110, 60, 25)), a, b, CX, 17, enter="fade", enter_s=0.6, z=9)
    cols = [RED, GOLD, (40, 60, 220), (160, 40, 200), (255, 120, 0), GREEN, (30, 30, 30)]
    balls = [s.drawn(f"ball{i}", 2, 2, lambda d, im, cc=cc: d.rectangle([0, 0, 1, 1], fill=cc + (255,)))
             for i, cc in enumerate(cols)]
    cue = s.drawn("cueball", 2, 2, lambda d, im: d.rectangle([0, 0, 1, 1], fill=(255, 255, 255, 255)))
    rack = [(32 + dx, 17 + dy) for dx, dy in ((0, 0), (2, -1), (2, 1), (4, -2), (4, 0), (4, 2), (6, -1))]
    beats = c.beats_in(a + 1, b - 0.5)
    breaks = beats[::8]
    pos = list(rack)
    t_prev = a
    for k, t in enumerate(breaks):
        s.glide(cue, [(t_prev, 12, 17), (t, 12, 17), (t + 0.35, 30, 17), (t + 0.8, 26, 17)], z=14)
        new = [(6 + (i * 13 + k * 7) % 36, 8 + (i * 5 + k * 3) % 18) for i in range(len(rack))]
        for i, ball in enumerate(balls):
            s.glide(ball, [(t_prev, *pos[i]), (t + 0.3, *pos[i]), (t + 1.3, *new[i])], z=14)
        pos, t_prev = new, t + 1.3
        s.glide(cue, [(t + 0.8, 26, 17), (t + 2.0, 12, 17)], z=14)
    for i, ball in enumerate(balls):
        s.pic(ball, t_prev, b, *pos[i], z=14)
    for t in c.beats_in(h["lightning"], h["onyx"] - 0.2)[:3]:
        s.wash(t, t + 0.15, WHITE, z=30)
        s.pic(art(s, "bolt_s"), t, t + 0.3, 40, 6, z=31)
    for o in (h["opal1"], h["opal2"]):
        s.show(art(s, "opal_s", 2), o, o + 2.8, CX, 17, enter="pop", exit="fade", z=20)
        s.ring(o, CX, 17, PINK, r=20, width=2, dur=0.6)
        s.twinkle(o, o + 2.8, OPAL, count=12, z=25)
    if h["sunshine"]:
        s.show(art(s, "sun_s"), h["sunshine"], h["sunshine"] + 2.5, 40, 8, enter="pop", exit="fade", z=20)


def party_scene(s, a, b):
    c = s.cues
    s.wash(a, b, (20, 5, 8), z=0, fade_in=0.5)
    s.show(art(s, "xtree_lit", 2), a, b, 10, 18, enter="bottom", enter_s=0.8, hits=c.beats_in(a + 1, b)[::4], amp=1,
           z=18)
    s.show(art(s, "star_s"), a + 0.8, b, 10, 4, enter="top", z=19)
    for i, (k, x) in enumerate((("gift", 26), ("gift_g", 34), ("gift", 42))):
        s.show(art(s, k), a + 1.0 + i * 0.4, b, x, 27, enter="bottom", hits=c.beats_in(a + 2, b)[i % 2::2], amp=1,
               z=18)
    lights = [s.drawn(f"lights{k}", 48, 3, lambda d, im, k=k: [d.point((x, 1 + (x // 4) % 2),
              fill=((RED, GREEN, GOLD, TEAL, PINK)[(x // 4 + k) % 5]) + (255,)) for x in range(1, 48, 4)])
              for k in range(2)]
    s.flash(lights, [a] + c.beats_in(a + 0.3, b), CX, 1, z=20, end=b)
    for t in times(s, "love", a, b):
        s.glide(art(s, "heart_s"), [(t, 26, 20), (t + 2.0, 30, -3)], z=22)
    s.snow(a, b, count=4, speed=6, z=2)


def infomercial(s, a, b, h):
    c = s.cues
    s.wash(a, b, (30, 60, 140), z=0, fade_in=0.3)
    bottle = art(s, "bottle", 2)
    s.show(bottle, a, b, 12, 17, enter="left", enter_s=0.8, hits=c.beats_in(a + 1, b)[::2], amp=1, z=20)
    spray = art(s, "spray", 2)
    for t in c.beats_in(a + 1.2, b - 0.5)[::2]:
        s.glide(spray, [(t, 24, 9), (t + 0.5, 30, 9)], z=21)
    s.letters("OPALITE", h["sky1"], b, CX, 27, color=WHITE, shade=PINK, font=6, motion="wave",
              hits=c.beats_in(h["sky1"], b), enter="drop", z=30)
    s.show(s.word("NEW", GOLD, font=6, shade=RED), a + 1.0, h["sky1"], 34, 22, enter="pop",
           hits=c.beats_in(a + 1.5, h["sky1"]), z=30)
    for o in (h["opal1"], h["opal2"]):
        s.ring(o, 12, 17, PINK, r=26, width=2, dur=0.7)
        s.twinkle(o, o + 2.5, OPAL, count=16, z=25)
    for t in c.beats_in(h["lightning"], h["onyx"] - 0.2)[:3]:
        s.wash(t, t + 0.15, WHITE, z=30)


def bridge(s, a, b):
    c = s.cues
    st = times(s, "storm", a, b)
    bump = times(s, "bump", a, b)
    t_road = bump[0] - 3.0 if bump else a + 8
    s.wash(a, b, (6, 8, 30), z=0)
    if st:
        s.show(art(s, "storm", 2), a, t_road, CX, 6, enter="top", exit="fade", z=18)
        drop = art(s, "drop")
        for i, bt in enumerate(c.beats_in(a, t_road - 0.5)):
            for j in range(3):
                x = 4 + (i * 11 + j * 15) % 40
                s.glide(drop, [(bt + j * 0.15, x, 10), (bt + j * 0.15 + 0.9, x - 2, 33)], z=17)
        s.pic(art(s, "bolt", 1), st[0], st[0] + 0.4, 36, 18, z=20)
        s.wash(st[0], st[0] + 0.15, WHITE, z=30)
    # the road and the car
    s.show(rect(s, "road", 48, 4, (40, 40, 50)), t_road, b, CX, 30, enter="fade", z=10)
    dash = s.drawn("dash", 3, 1, lambda d, im: d.line([(0, 0), (2, 0)], fill=(255, 210, 40, 255)))
    for t in c.beats_in(t_road, b - 0.6):
        s.glide(dash, [(t, 50, 30), (t + 0.8, -3, 30)], z=11)
    car = art(s, "car")
    cy = 24
    s.glide(car, [(t_road, -13, cy), (t_road + 2.0, 18, cy)], z=20)
    if bump:
        t = bump[0]
        hump = s.drawn("bump", 7, 2, lambda d, im: (d.rectangle([1, 0, 5, 0], fill=(255, 210, 40, 255)),
                                                    d.rectangle([0, 1, 6, 1], fill=(30, 30, 30, 255))))
        s.glide(hump, [(t_road + 2.0, 50, 28), (t - 0.2, 20, 28), (t + 1.5, -6, 28)], z=19)
        s.glide(car, [(t_road + 2.0, 18, cy), (t - 0.2, 18, cy), (t, 18, cy - 4), (t + 0.25, 18, cy),
                      (t + 0.45, 18, cy - 2), (t + 0.6, 18, cy), (b - 1.2, 18, cy), (b, 60, cy)], z=20)
        s.show(s.word("BUMP", GOLD, font=6, shade=RED), t, t + 1.8, CX, 6, enter="pop", exit="fade", z=30)
    s.twinkle(t_road, b, (WHITE, AQUA, LAV), count=6, z=2)


def talk_show(s, a, b, h):
    c = s.cues
    end = b
    s.wash(a, end, (40, 15, 60), z=0, fade_in=0.4, fade_out=1.5)
    s.show(s.word("STARRING", GOLD, shade=RED), a, a + 3.5, CX, 6, enter="pop", exit="fade", z=30)
    s.show(art(s, "couch"), a + 0.5, end, 14, 25, enter="left", enter_s=0.8, z=18)
    s.show(rect(s, "desk", 12, 8, (110, 60, 25), (200, 140, 80)), a + 0.8, end, 40, 26, enter="right", enter_s=0.8,
           z=18)
    s.show(art(s, "mic"), a + 1.2, end, 37, 19, enter="pop", z=19)
    host = art(s, "dancer_b")
    s.show(host, a + 1.0, end, 43, 18, enter="right", hits=c.beats_in(a + 2, end)[::4], amp=1, z=17)
    guest = art(s, "dancer_a")
    s.show(guest, a + 1.4, end, 14, 18, enter="left", hits=c.beats_in(a + 2, end)[2::4], amp=1, z=17)
    for o in (h["opal1"], h["opal2"]):
        s.ring(o, CX, 14, PINK, r=28, width=2, dur=0.7)
        s.twinkle(o, o + 2.5, OPAL, count=18, z=25)
    for t in c.beats_in(h["lightning"], h["onyx"] - 0.2)[:3]:
        s.wash(t, t + 0.15, WHITE, z=30)
    am = times(s, "amazing", a)
    if am:
        s.show(s.word("AMAZING", WHITE, font=6, shade=PINK), am[0], end, CX, 6, enter="pop", z=30)
        s.twinkle(am[0], end, (GOLD, WHITE, PINK, TEAL), count=24, z=25)


def build(s):
    c = s.cues
    end = c.duration - 0.2
    ch = choruses(s)
    parts = [(0.5, 38.0, "bar"), (38.0, ch[0]["z"], "pool"), (ch[0]["z"], ch[1]["a"], "party"),
             (ch[1]["a"], ch[1]["z"], "ad"), (ch[1]["z"], ch[2]["a"], "bridge"), (ch[2]["a"], end, "talk")]
    for a, b, what in parts:
        if a > 1:
            cut(s, a, b)
        if what == "bar":
            bar_scene(s, a, b)
        elif what == "pool":
            pool_scene(s, a, b, ch[0])
        elif what == "party":
            party_scene(s, a, b)
        elif what == "ad":
            infomercial(s, a, b, ch[1])
        elif what == "bridge":
            bridge(s, a, b)
        else:
            talk_show(s, a, b, ch[2])

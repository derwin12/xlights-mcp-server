"""Hit The Road Jack - the two garage matrices (Matrix Garage Left + Right, 48x27 each, Custom models): Jack's car.

    python matrix_scenes.py stories/scenes/hitroad_garage_left.py  SEQ --model "Matrix Garage Left"  --size 48x27 --out SEQ
    python matrix_scenes.py stories/scenes/hitroad_garage_right.py SEQ --model "Matrix Garage Right" --size 48x27 --out SEQ

matrix_scenes' stage mode takes only Matrix models, so each door is its own story drawn on one virtual 96-wide stage
(left door x 0-47, right door 48-95): the car's path is shared, so it drives straight across from one door to the other.
There is no music video to play here (the song's video is one still), so the garage doors get their own story (user):
  intro      the dark garage; the car's headlights snap on at 'back', NO on the left door, MORE on the right
  verses     the car parked in the left door, suitcases piling on its roof one per bar; the moon in the right door
  hooks      the car roars across both doors on every 'hit', a suitcase bouncing off behind it; HIT THE / ROAD big
             across the two doors on the first 'hit' of each run, a red ring on 'jack'
  questions  WHAT'D YOU on the left / SAY? on the right on every 'what'd you say'
  break      the car broke down: steam puffs from the hood, Jack kicks the tyre on the beats
  end        the car drives off through both doors past an EXIT sign
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from hitroad_common import ART, CREAM, DEEP, EMBER, GOLD, NIGHT, RED, WHITE, art, choruses, times, verses  # noqa: E402

ART.setdefault("jackcar", """
.......RRRRRRRRR.............
......RuuuRRRuuuR............
.....RuuuuRRRuuuuR...........
.RRRRRRRRRRRRRRRRRRRRRRRRRR..
RRRRRRRRRRRRRRRRRRRRRRRRRRRRY
RWWWWWWWWWWWWWWWWWWWWWWWWWWWY
rRRRRRRRRRRRRRRRRRRRRRRRRRRRR
..rKKKr..............rKKKr...
...KSK................KSK....
....K..................K.....""")
ART.setdefault("exit_sign", """
GGGGGGGGGGGGGGGGG
GWWWGWGWGWWWGWWWG
GWGGGWGWGGWGGGWGG
GWWGGGWGGGWGGGWGG
GWGGGWGWGGWGGGWGG
GWWWGWGWGWWWGGWGG
GGGGGGGGGGGGGGGGG
........S........
........S........
........S........""")
ART.setdefault("steam", """
.ww.
wwww
.www
..w.""")

DOOR = 48          # each door's width on the virtual stage


def build_side(s, side):
    c = s.cues
    end = c.duration - 0.2
    ch = choruses(s)
    vs = verses(s)
    off = 0 if side == "left" else DOOR
    W, H = s.W, s.H

    def X(gx):                                       # stage x -> this door's x
        return gx - off

    def glide(key, pts, z=20):
        s.glide(key, [(t, X(x), y) for t, x, y in pts], z=z)

    def pic(key, a, b, gx, y, **kw):
        s.pic(key, a, b, X(gx), y, **kw)

    car = art(s, "jackcar")
    cw, chh = s.size(car)
    gy = H - 1 - chh / 2                              # wheels on the bottom row
    park = DOOR / 2                                   # parked in the left door
    s.wash(0, end, NIGHT, z=0, fade_in=2, fade_out=2)
    s.twinkle(0, end, (WHITE, CREAM), count=3, z=1)
    s.pic(s.drawn("garagefloor48", W, 1, lambda d, im: d.line([(0, 0), (W - 1, 0)], fill=(45, 40, 55, 255))),
          0.5, end - 0.5, W / 2, H - 0.5, fade_in=1, fade_out=1, z=4)

    for k, (a, b) in enumerate(vs):
        if b - a < 0.8 or k == len(vs) - 1:
            continue
        pic(car, a, b, park, gy, fade_in=0.4, fade_out=0.3, z=20)
        if k == 2:                                   # the break: broken down
            for t in c.beats_in(a + 0.5, b - 0.5)[::2]:
                glide(art(s, "steam"), [(t, park + cw / 2 - 4, gy - 5), (t + 1.2, park + cw / 2 - 2, gy - 14)], z=22)
            jack = art(s, "jack")
            jx = park + cw / 2 + 8
            s.show(jack, a + 0.5, b, X(jx), H - 1 - s.size(jack)[1] / 2, enter="right", hits=c.beats_in(a + 1, b),
                   amp=1, exit="fade", z=21)
            continue
        for j, t in enumerate(c.bars_in(a + 0.5, b - 0.5)[:4]):
            s.show(art(s, "suitcase_s"), t, b, X(park - 6 + j * 4), gy - chh / 2 - 2 - (j % 2) * 3, enter="top",
                   exit="fade", z=21)
        if side == "right":
            s.pic(art(s, "moon"), a, b, W - 6, 5, fade_in=0.6, fade_out=0.4, z=3)
        if k == 0:
            for t in times(s, "back", a, b)[:1]:
                beam = s.drawn("beam", 14, 5, lambda d, im: d.polygon([(0, 2), (13, 0), (13, 4)], fill=(255, 230, 150, 255)))
                pic(beam, t, b, park + cw / 2 + 7, gy - 1, fade_out=0.4, z=12)
                s.wash(t, t + 0.2, WHITE, z=40, fade_out=0.15)
                word = s.word("NO", WHITE, font=6, shade=RED) if side == "left" else s.word("MORE", GOLD, font=6, shade=DEEP)
                s.pic(word, t + (0.4 if side == "left" else 0.8), b, W / 2, 6, fade_in=0.2, z=30)
    for h in ch:
        a, b = h["a"], h["z"]
        runs = [t for t in h["hits"] if a <= t < b] or c.bars_in(a, b)[::2]
        for t in runs:
            t1 = min(t + 2.2, b)
            glide(car, [(t, -cw, gy), (t1, 2 * DOOR + cw, gy)])
            glide(art(s, "suitcase_s"), [(t + 0.6, DOOR - 8, gy - chh / 2 - 2), (t + 1.1, DOOR - 14, gy),
                                          (t + 1.6, DOOR - 18, gy)], z=22)
        if runs:
            t = runs[0]
            if side == "left":
                s.show(s.word("HIT THE", WHITE, font=6, shade=RED), t, t + 2.4, W / 2, 6, enter="left", exit="fade", z=30)
            else:
                s.show(s.word("ROAD", GOLD, font=6, shade=DEEP), t + 0.3, t + 2.4, W / 2, 6, enter="right", exit="fade", z=30)
        for t in h["jacks"]:
            s.ring(t, X(DOOR), H / 2, RED, r=30, width=2, dur=0.6)
        s.twinkle(a, b, (GOLD, EMBER, WHITE), count=6, z=2)
    for t in times(s, "what"):
        if side == "left":
            s.pic(s.word("WHAT'D YOU", EMBER, font=6, shade=DEEP), t - 0.05, t + 1.8, W / 2, H / 2 - 3, fade_out=0.3, z=35)
        else:
            s.pic(s.word("SAY?", WHITE, font=6, shade=RED), t + 0.6, t + 1.8, W / 2, H / 2 - 3, fade_out=0.3, z=35)
    t0 = ch[-1]["z"] - 4
    if side == "right":
        s.pic(art(s, "exit_sign"), t0, end, W - 9, H - 7, fade_in=0.5, fade_out=1.0, z=8)
    glide(car, [(t0, park, gy), (t0 + 1.0, park, gy), (end - 0.5, 2 * DOOR + cw, gy)])

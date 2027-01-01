"""Pitbull 'Fireball' - dual story on Matrix-mini-left + Matrix-mini-right (25x24 each, one stage): Pit and the dancer.

    python matrix_scenes.py stories/scenes/fireball_minis.py F:/ShowFolderQA/Pitbull-Fireball.xsq \
        --model "Matrix-mini-left,Matrix-mini-right" --out ...

Pitbull (bald, shades, white dinner jacket) in the left window, a flapper dancer (gold headband, silver fringe) in the
right; the wall between them is the gap things fly across. A new scene each part of the song:
  intro      both hop on the beats; on 'baby' hearts float from him to her
  drop 1     they toss the fireball back and forth across the wall on the beats
  verse 2    'pat on the booty / walk this way': she walks over into his window and back
  refrain    'born in a flame / I'm on fire': both dance, flames under them on the beats, FIRE on 'fire'
  drop       fireball toss again, a ring each catch
  verse 3    he sings (bobs on the words), she spins (hops) on the bars
  bridge     'taking it down': both crouch lower a step per 'down', 'bringing it back': they rise on 'back'
  last drop  the fireball toss, faster (every beat)
  outro      'baby baby': hearts both ways, then a gold star over both and a Santa hat on him
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fireball_common import (CREAM, DEEP, EMBER, GOLD, GREEN, NIGHT, RED, WHITE, art, choruses,  # noqa: E402
                             drops, fire_words, times, verses)

PREFIX = "fb_minis"
L, R = "Matrix-mini-left", "Matrix-mini-right"


def build(s):
    c = s.cues
    end = c.duration - 0.2
    ch = choruses(s)
    vs = verses(s)
    dr = drops(s)
    lx, ly = s.center(L)
    rx, ry = s.center(R)
    y = ly + 3
    for m in (L, R):
        s.on(m).wash(0, end, NIGHT, z=0, fade_in=2, fade_out=2)
        s.on(m).twinkle(0, end, (GOLD, CREAM), count=3, z=2)
    pit, dancer = art(s, "pit"), art(s, "dancer")
    px, dx = lx, rx

    def pit_on(a, b, hits=(), x=None):
        s.show(pit, a, b, x or px, y, enter="fade", enter_s=0.3, exit="fade", exit_s=0.3, hits=hits, amp=1, z=20)

    def dancer_on(a, b, hits=(), x=None):
        s.show(dancer, a, b, x or dx, y, enter="fade", enter_s=0.3, exit="fade", exit_s=0.3, hits=hits, amp=1, z=20)

    def across(key, t, x0, x1, dur=1.0, lift=10, z=25):
        s.glide(key, [(t, x0, y - 5), (t + dur / 2, (x0 + x1) / 2, y - lift), (t + dur, x1, y - 5)], z=z)

    def toss(a, b, every=2):
        ball = art(s, "fireball")
        bt = c.beats_in(a, b - 0.6)[::every]
        for k, t in enumerate(bt):
            x0, x1 = (px + 5, dx - 5) if k % 2 == 0 else (dx - 5, px + 5)
            dur = min(0.9 * every * 60 / 123, b - t)
            across(ball, t, x0, x1, dur=dur)
            st = s.on(R if k % 2 == 0 else L)
            st.ring(t + dur, x1 - (rx if k % 2 == 0 else lx) + st.W / 2, y - 5 - ly + st.H / 2,
                    (GOLD, RED, GREEN)[k % 3], r=10, width=2, dur=0.4)

    def flames(a, b):
        fl = [art(s, "flame"), art(s, "flame2")]
        beats = [a] + c.beats_in(a + 0.1, b - 0.1) + [b]
        for i, (p, q) in enumerate(zip(beats, beats[1:])):
            for j, x in enumerate((px - 6, px + 6, dx - 6, dx + 6)):
                s.pic(fl[(i + j) % 2], p, q, x, y + 7, z=18)

    # intro
    a, b = vs[0]
    beats = c.beats_in(a + 1, b)
    pit_on(a, b, beats[::2])
    dancer_on(a, b, beats[1::2])
    for t in times(s, "baby", a, b)[::3]:
        across(art(s, "heart"), t, px + 5, dx - 5, dur=1.2)
    # hooks: sung part -> flames + dancing, drops -> toss
    for i, h in enumerate(ch):
        a, b = h["a"], h["z"]
        inside = [(p, q) for p, q in dr if a <= p < b]
        sung_end = inside[0][0] if inside else b
        if sung_end - a > 1.0:
            pit_on(a, sung_end, c.beats_in(a, sung_end))
            dancer_on(a, sung_end, c.beats_in(a, sung_end)[1:])
            if i in (1, 2):
                flames(a, sung_end)
            for t in fire_words(s, a, sung_end):
                for st in (s.on(L), s.on(R)):
                    st.show(s.word("FIRE", (GOLD, RED)[int(t) % 2], font=6, shade=DEEP), t, t + 1.0, st.W / 2, 4,
                            enter="pop", enter_s=0.15, exit="fade", exit_s=0.2, z=30)
            if i == 3:                       # 'bringing it back': they rise on 'back'
                bk = times(s, "back", a, sung_end)
                for k, t in enumerate(bk):
                    s.ring(t, (lx + rx) / 2, y, (GOLD, GREEN)[k % 2], r=12, width=2, dur=0.4)
        for p, q in inside:
            pit_on(p, q, c.bars_in(p, q))
            dancer_on(p, q, c.bars_in(p, q))
            toss(p, q, every=1 if i == 3 else 2)
    # verse 2: she walks over to him and back on 'walk this way' / the booty pat
    a, b = vs[1]
    pit_on(a, b, c.bars_in(a, b))
    mid = a + (b - a) / 2
    s.glide(dancer, [(a, dx, y), (mid - 1.5, dx, y), (mid, px + 8, y), (b - 2.0, px + 8, y), (b - 0.3, dx, y)], z=21)
    for t in times(s, "booty", a, b):
        across(art(s, "heart"), t, px + 5, dx - 5)
    # verse 3: he bobs on the words, she hops on the bars
    a, b = vs[2]
    pit_on(a, b, [t for _, t, _ in c.words if a <= t < b][::2])
    dancer_on(a, b, c.bars_in(a, b))
    for t in times(s, "map", a, b) + times(s, "usa", a, b):
        s.on(L).show(s.word("305", GOLD, font=6, shade=DEEP), t, t + 1.5, s.on(L).W / 2, 4, enter="pop", z=30)
    # bridge: they crouch a step per 'down'
    a, b = vs[3]
    downs = times(s, "down", a, b)
    for key, x in ((pit, px), (dancer, dx)):
        pts = [(a, x, y)]
        for k, t in enumerate(downs):
            pts += [(t - 0.05, x, pts[-1][2]), (t + 0.2, x, y + (k + 1) * 9 / max(1, len(downs)))]
        pts.append((b, x, y))
        pts = [p for j, p in enumerate(pts) if j == 0 or p[0] > pts[j - 1][0]]
        s.glide(key, pts, z=20)
    for t in downs:
        for st in (s.on(L), s.on(R)):
            st.show(s.word("DOWN", (GOLD, EMBER)[int(t) % 2], font=6, shade=DEEP), t, t + 0.8, st.W / 2, 4,
                    enter="top", enter_s=0.15, exit="fade", exit_s=0.2, z=30)
    # outro: hearts both ways, star, Santa hat
    a, b = vs[4]
    pit_on(a, end, c.bars_in(a, end))
    dancer_on(a, end, c.bars_in(a, end)[1:])
    for k, t in enumerate(times(s, "baby", a, end)[::2]):
        x0, x1 = (px + 5, dx - 5) if k % 2 == 0 else (dx - 5, px + 5)
        across(art(s, "heart"), t, x0, x1, dur=1.0)
    s.show(art(s, "santa"), a, end, px - 1, y - 9, enter="top", enter_s=0.4, exit="fade", exit_s=0.8, z=22)
    tb = times(s, "fireball", a)
    if tb:
        for st in (s.on(R),):
            st.show(art(s, "star"), tb[-1], end, st.W / 2, 4, enter="pop", exit="fade", exit_s=1.2, z=26)
            st.twinkle(tb[-1], end, (GOLD, WHITE, RED, GREEN), count=10, z=4)
    s.windows = [(0.0, end)]

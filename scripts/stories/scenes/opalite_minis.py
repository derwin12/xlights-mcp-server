"""Opalite - dual story on Matrix-mini-left + Matrix-mini-right (25x24 each, one stage): the dance contest.

    python matrix_scenes.py stories/scenes/opalite_minis.py F:/ShowFolderQA/Taylor-Swift-Opalite.xsq \
        --model "Matrix-mini-left,Matrix-mini-right" --out ...

From the music video's dance competition: two dancers in teal tracksuits (her with brown hair, him blond) in front of
a shimmering tinsel curtain with stars hanging above. Each part of the song is its own little scene (user: "switch it
up"): the intro sways a step per bar; verse 2 is the karaoke stage (she sings into a mic, notes float over the wall to
him, he cheers); the bridge is the playground swing set from the video (rain on 'storm'), then the lift after 'speed
bump'. Each chorus they swap windows through the wall with its own moves (up/down, then kicks, then everything mixed).
'lightning' flashes the stage, 'opalite' showers opal sparkles; in the finale they end together in his window while a
gold trophy pops up in hers.
"""

import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from opalite_common import GOLD, OPAL, PINK, TEAL, WHITE, art, choruses, times  # noqa: E402

PREFIX = "op_minis"
L, R = "Matrix-mini-left", "Matrix-mini-right"
TINSEL = [(150, 150, 165), (255, 96, 176), (32, 224, 208), (255, 200, 40), (176, 128, 255)]


def tinsel(s, k):
    rnd = random.Random(k)

    def draw(d, im):
        for x in range(25):
            col = TINSEL[(x + k) % len(TINSEL)]
            for y in range(4, 24):
                if rnd.random() < 0.45:
                    f = rnd.choice((0.18, 0.3, 0.45))
                    d.point((x, y), fill=tuple(int(v * f) for v in col) + (255,))
    return s.drawn(f"tinsel{k}", 25, 24, draw)


def build(s):
    c = s.cues
    end = c.duration - 0.2
    ch = choruses(s)
    lx, ly = s.center(L)
    rx, ry = s.center(R)
    y = ly + 2
    for m in (L, R):
        s.on(m).wash(0, end, (8, 4, 18), z=0, fade_in=2, fade_out=2)

    A, Aup, Ak, B, Bup, Bk = (art(s, k) for k in ("dancer_a", "dancer_a_up", "dancer_a_kick",
                                                  "dancer_b", "dancer_b_up", "dancer_b_kick"))

    def dance(keys, x, t0, t1, every, z=20):
        ts = [t0] + [t for t in every if t0 + 0.1 < t < t1 - 0.1]
        if t1 - t0 > 0.1:
            s.flash(keys, ts, x, y, z=z, end=t1)

    bump = times(s, "bump")
    lift0 = (bump[0] + 4.0) if bump else ch[2]["a"] - 9
    swing0 = ch[1]["z"]
    # the tinsel curtain (dance contest / karaoke stage) is down during the playground swings
    curtain = [tinsel(s, k) for k in range(3)]
    for a, b in ((0.5, swing0), (lift0, end)):
        for x in (lx, rx):
            s.flash(curtain, [a] + c.beats_in(a + 0.5, b), x, ly, z=4, end=b)
        for x in (lx - 8, lx + 8, rx - 8, rx + 8):
            s.pic(art(s, "star_s"), a, b, x, ly - 9, fade_in=1.0, fade_out=1.0, z=6)

    s.pic(A, 0.0, 0.8, lx, y, fade_in=0.8, z=20)
    s.pic(B, 0.0, 0.8, rx, y, fade_in=0.8, z=20)
    pos_a, pos_b, t = lx, rx, 0.8
    # each chorus its own moves: up/down; up/kick/down; everything mixed
    moves_a = [[A, Aup], [A, Aup, Ak], [Aup, Ak, A, Aup]]
    moves_b = [[B, Bup], [Bk, B, Bup], [Bup, B, Bk, Bup]]
    for k, h in enumerate(ch):
        stop = h["a"] - 1.5
        if k == 0:           # intro: a sway step per bar
            dance([A, Aup], pos_a, t, stop, c.bars)
            dance([B, Bup], pos_b, t, stop, c.bars[1:])
        elif k == 1:         # verse 2: karaoke - she sings into the mic, notes float over the wall to him
            karaoke(s, (A, Aup), (B, Bup), pos_a, pos_b, y, t, stop, dance)
        else:                # bridge: the playground swings, then the lift
            swings(s, A, B, lx, rx, y, t, lift0)
            lift(s, A, B, lx, y, rx, lift0, stop)
        # swap windows through the wall
        na, nb = (rx, lx) if pos_a == lx else (lx, rx)
        s.glide(A, [(stop, pos_a, y), (h["a"], na, y)], z=21)
        s.glide(B, [(stop, pos_b, y), (h["a"], nb, y)], z=20)
        pos_a, pos_b = na, nb
        beats = c.beats_in(h["a"], h["z"])
        dance(moves_a[k], pos_a, h["a"], h["z"], beats)
        dance(moves_b[k], pos_b, h["a"], h["z"], beats[1:])
        t = h["z"]
        for b in c.beats_in(h["lightning"], h["onyx"] - 0.2)[:3]:
            for m in (L, R):
                s.on(m).wash(b, b + 0.15, WHITE, z=2)
        for o in (h["opal1"], h["opal2"]):
            for m in (L, R):
                s.on(m).twinkle(o, o + 2.5, OPAL, count=14, z=8)
            s.ring(o, lx, ly, PINK, r=14, width=2, dur=0.6)
            s.ring(o, rx, ly, TEAL, r=14, width=2, dur=0.6)

    # finale: together in his window, a trophy in hers
    tog = t + 1.5
    s.glide(A, [(t, pos_a, y), (tog, rx - 6, y)], z=21)
    s.glide(B, [(t, pos_b, y), (tog, rx + 6, y)], z=20)
    fin = c.beats_in(tog, end)
    dance([Aup, A], rx - 6, tog, end, fin)
    dance([B, Bup], rx + 6, tog, end, fin)
    s.show(art(s, "trophy", 2), tog, end, lx, ly + 1, enter="pop", hits=fin[::2], amp=1, z=22)
    s.ring(tog, lx, ly, GOLD, r=16, width=2, dur=0.7)
    s.on(L).twinkle(tog, end, (GOLD, WHITE), count=12, z=8)


def karaoke(s, a_keys, b_keys, xa, xb, y, t0, t1, dance):
    """Verse 2: she holds the mic and sings (a step every 2 bars), notes float from her across the wall to him; he
    cheers on every other beat; hearts on 'love'."""
    c = s.cues
    dance(list(a_keys), xa, t0, t1, c.bars[::2])
    dance(list(b_keys), xb, t0, t1, c.beats[1::2])
    side = 1 if xb > xa else -1
    s.pic(art(s, "mic"), t0, t1, xa + 6 * side, y - 2, fade_in=0.5, z=22)
    note = art(s, "note")
    for i, b in enumerate(c.beats_in(t0 + 0.5, t1 - 1.6)[::2]):
        s.glide(note, [(b, xa + 6 * side, y - 8), (b + 0.8, (xa + xb) / 2, y - 12 - (i % 3)),
                       (b + 1.6, xb - 5 * side, y - 9)], z=23)
    for t in times(s, "love", t0, t1):
        s.glide(art(s, "heart_s"), [(t, xb, y - 9), (t + 1.8, xb + 2, y - 20)], z=23)


def swings(s, A, B, lx, rx, y, t0, t1):
    """Bridge: the music video's playground - a red swing set in each window, the two of them swinging on the beat,
    rain on 'storm'."""
    c = s.cues
    if t1 - t0 < 2:
        return
    red, red2, steel = (210, 40, 40, 255), (230, 60, 60, 255), (150, 150, 160, 255)

    def frame_draw(d, im):
        for a, b in (((1, 23), (6, 1)), ((11, 23), (6, 1)), ((13, 23), (18, 1)), ((23, 23), (18, 1))):
            d.line([a, b], fill=red)
        d.line([(6, 1), (18, 1)], fill=red2)

    def chain_draw(d, im):
        d.line([(0, 0), (0, 9)], fill=steel)
        d.line([(8, 0), (8, 9)], fill=steel)
    frame = s.drawn("swingset", 25, 24, frame_draw)
    chain = s.drawn("chains", 9, 10, chain_draw)
    for x in (lx, rx):
        s.pic(frame, t0, t1, x, y - 2, fade_in=0.6, fade_out=0.6, z=5)
    beats = c.beats_in(t0 + 0.6, t1 - 0.6)
    for key, x, ph in ((A, lx, 0), (B, rx, 1)):
        pts = [(t0, x, y)]
        for i, b in enumerate(beats):
            pts.append((b, x + (4 if (i + ph) % 2 else -4), y - 2))
        pts.append((t1, x, y))
        s.glide(key, pts, z=20)
        s.glide(chain, [(q[0], q[1], q[2] - 13) for q in pts], z=19)
    st = times(s, "storm", t0, t1)
    if st:
        drop = art(s, "drop")
        for i, b in enumerate(c.beats_in(st[0], min(t1, st[0] + 4.5))):
            for j in range(4):
                x = lx - 12 + (i * 13 + j * 17) % int(rx - lx + 24)
                s.glide(drop, [(b + j * 0.12, x, y - 14), (b + j * 0.12 + 0.9, x - 2, y + 12)], z=24)


def lift(s, A, B, lx, y, rx, t0, t1):
    """He crosses into her window and lifts her overhead (the video's lift), then walks back."""
    if t1 - t0 < 4:
        return
    side = lx + 5
    s.glide(B, [(t0, rx, y), (t0 + 1.5, side, y), (t1 - 1.5, side, y), (t1, rx, y)], z=20)
    s.glide(A, [(t0, lx, y), (t0 + 1.5, lx - 4, y), (t0 + 2.2, side, y - 8), (t1 - 2.2, side, y - 8),
                (t1 - 1.5, lx, y), (t1, lx, y)], z=21)
    s.twinkle(t0 + 2.2, t1 - 2.2, (GOLD, WHITE, PINK), count=10, z=8)

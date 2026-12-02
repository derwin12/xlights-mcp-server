"""Pretty Baby - story scenes on the two face matrices (Matrix - 1L / Matrix - 2R, 48x32) in the spans where the
singing face is on the OTHER matrix (user 2026-12-01: "try moving the singing face from matrix left to matrix right
and back"). The face (set_faces.py --spans) is on 1L in the verses / bridge / outro and on 2R in the choruses, so:

  pretty_2r.py  (--model "Matrix - 2R" --overlay) the verse scenes, echoing the video:
     intro / verse 1  the black-and-white stage: Alex walks in to the vintage mic in a spotlight, hops on the beats,
                      wobbles on 'balance'; 'is this too soon': a heart fades in and beats on each word
     verse 2          'your light brown eyes' two big eyes, 'perfect smile' the smile under them, 'five-foot you' she
                      pops in, 'keep dancing inside my head' they dance, 'lipstick' lips fly to his cheek,
                      'my darling my sweetheart' hearts, 'you make me weak' he sinks to his knees
     bridge           sitting on the floor with his guitar (the video's last shot), a note rises on each 'la' / 'da'
     outro            the house at night, a star on each word, the moon, the gold Christmas star at the end
  pretty_1l.py  (--model "Matrix - 1L" --overlay) the chorus scenes, each chorus its own look:
     PRETTY / BABY pop with hearts, CRAZY wobbles, candy canes slide in on 'known', big lips on 'kiss', WILD shakes,
     the sky full of stars on 'stars', the couple hugging on 'arms'; chorus 2 in snow, chorus 3 framed in candy canes
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pretty_common import (CREAM, DEEP, FACE_1L, FACE_2R, GOLD, GREEN, NIGHT, PINK, RED, ROSE, SILVER,  # noqa: E402
                           WHITE, art, choruses, first, times)

STAGE_GREY = (40, 40, 46)


def words_in(s, a, b):
    return [t for _, t, _ in s.cues.words if a <= t < b]


# ------------------------------------------------------------------ 2R: verse scenes

def stage(s, a, b):
    c = s.cues
    cx, fy = s.W // 2, s.H - 2
    s.wash(a, b, STAGE_GREY, z=0, fade_in=1.0, fade_out=0.4)
    s.ring(a + 0.5, cx + 6, fy - 12, (120, 120, 130), r=14, width=10, dur=1.2, z=1)
    mic = art(s, "mic")
    s.show(mic, a + 0.3, b, cx + 6, fy - 8, enter="fade", enter_s=0.8, exit="fade", exit_s=0.4, z=18)
    al = art(s, "alex")
    walk_in = first(s, "oh", a, b, 5.3)
    s.glide(al, [(a + 0.5, -6, fy - 9), (walk_in, cx - 3, fy - 9)], z=20)
    pre = 32.0
    hits = [t for t in c.beats_in(walk_in, pre)[::2]]
    tb = first(s, "balance", a, b)
    s.show(al, walk_in, pre, cx - 3, fy - 9, enter=None, hits=hits, amp=1, z=20)
    if tb:
        s.ring(tb, cx - 3, fy - 12, WHITE, r=10, width=2, dur=0.5, z=22)
    for t in words_in(s, 5.0, pre)[::3]:          # notes drift out of the mic
        s.glide(art(s, "note"), [(t, cx + 9, fy - 16), (t + 1.8, cx + 18, 2)], z=24)
    # pre-chorus 'is this too soon / do you want me too': a heart beats on each word
    heart = art(s, "heart", 2)
    s.show(heart, pre, b, cx, s.H // 2, enter="fade", enter_s=0.6, exit="fade", exit_s=0.3,
           hits=words_in(s, pre, b - 0.4), amp=2, z=26)
    s.wash(pre, b, (30, 0, 12), z=2, fade_in=0.5, fade_out=0.3)


def verse2(s, a, b):
    c = s.cues
    cx, cy = s.W // 2, s.H // 2
    s.wash(a, b, (16, 6, 20), z=0, fade_in=0.4, fade_out=0.4)
    t_eyes = first(s, "light", a, b, a + 0.4)
    t_smile = first(s, "smile", a, b, t_eyes + 4)
    t_five = first(s, "five", a, b, t_smile + 1)
    t_dance = first(s, "dancing", a, b, t_five + 3)
    t_lip = first(s, "lipstick", a, b, t_dance + 4)
    t_dar = first(s, "darling", a, b, t_lip + 5)
    t_weak = first(s, "weak", a, b, b - 2)
    # 'your light brown eyes, what a view': her portrait in a gold heart locket; 'perfect smile': hearts pop
    s.show(art(s, "locket", 2), t_eyes, t_five, cx, cy, enter="pop", enter_s=0.4, exit="fade", exit_s=0.3,
           hits=c.bars_in(t_eyes + 0.6, t_five - 0.4), amp=1, z=20)
    s.twinkle(t_eyes, t_five, (GOLD, CREAM), count=8, z=3)
    for n, dx in enumerate((-18, 18)):
        s.show(art(s, "heart_p"), t_smile + n * 0.2, t_five, cx + dx, cy, enter="pop", enter_s=0.2, exit="fade",
               exit_s=0.3, z=22)
    girl, al = art(s, "girl"), art(s, "alex")
    s.show(girl, t_five, t_lip, cx + 10, cy + 1, enter="pop", enter_s=0.3, exit=None, z=20)
    s.show(al, t_five + 0.3, t_lip, cx - 10, cy - 1, enter="left", enter_s=0.5, exit=None, z=20)
    beats = c.beats_in(t_dance, t_lip)
    for k, t in enumerate(beats):               # 'keep dancing inside my head': they bob in turn
        s.ring(t, (cx - 10, cx + 10)[k % 2], cy - 10, (PINK, GOLD)[k % 2], r=6, width=2, dur=0.35, z=15)
    # 'lipstick on my right cheek': lips fly from her to his cheek, then hearts on 'darling / sweetheart'
    s.show(girl, t_lip, b, cx + 6, cy + 1, enter=None, exit="fade", exit_s=0.3, z=20)
    s.show(al, t_lip, t_weak, cx - 6, cy - 1, enter=None, z=20)
    lips = art(s, "lips")
    s.glide(lips, [(t_lip, cx + 6, cy - 8), (t_lip + 0.8, cx - 4, cy - 6), (t_lip + 2.0, cx - 4, cy - 6)], z=24)
    s.ring(t_lip + 0.8, cx - 4, cy - 6, RED, r=10, width=2, dur=0.5, z=24)
    for k, t in enumerate(words_in(s, t_dar, t_weak)):
        s.glide(art(s, "heart"), [(t, cx, cy - 4), (t + 1.2, cx + (-14, 14)[k % 2], 2)], z=24)
    s.glide(al, [(t_weak, cx - 6, cy - 1), (t_weak + 0.8, cx - 6, cy + 5), (b, cx - 6, cy + 5)], z=20)   # weak


def guitar_bridge(s, a, b):
    cx, fy = s.W // 2, s.H - 2
    s.wash(a, b, STAGE_GREY, z=0, fade_in=0.4, fade_out=0.4)
    s.show(art(s, "alex_s", 2), a, b, cx - 6, fy - 8, enter="fade", enter_s=0.5, exit="fade", exit_s=0.3, z=20)
    s.show(art(s, "guitar"), a, b, cx + 5, fy - 8, enter="fade", enter_s=0.5, exit="fade", exit_s=0.3, z=21)
    s.show(art(s, "mic"), a, b, cx + 16, fy - 8, enter="fade", enter_s=0.5, exit="fade", exit_s=0.3, z=18)
    for k, t in enumerate(t for w, t, _ in s.cues.words if a <= t < b and w in ("la", "da")):
        x = cx + 2 + (k % 5 - 2) * 3
        s.glide(art(s, "note"), [(t, x, fy - 14), (t + 1.4, x + (3, -3)[k % 2], 1)], z=24)
    for t in times(s, "lipstick", a, b):
        s.show(art(s, "lips"), t, t + 1.5, cx + 14, 6, enter="pop", enter_s=0.2, exit="fade", exit_s=0.3, z=26)


def night_outro(s, a, b):
    cx = s.W // 2
    end = b
    s.wash(a, end, NIGHT, z=0, fade_in=0.8, fade_out=1.5)
    s.show(art(s, "house"), a, end, cx, s.H - 7, enter="bottom", enter_s=0.8, exit="fade", exit_s=1.5, z=18)
    s.show(art(s, "moon"), a + 1, end, 6, 6, enter="fade", enter_s=1.0, exit="fade", exit_s=1.5, z=16)
    s.show(art(s, "alex_s"), a + 2, end, cx + 12, s.H - 5, enter="fade", enter_s=0.6, exit="fade", exit_s=1.5, z=20)
    s.show(art(s, "girl_s"), a + 2, end, cx + 17, s.H - 5, enter="fade", enter_s=0.6, exit="fade", exit_s=1.5, z=20)
    for k, t in enumerate(words_in(s, a, end)):
        x, y = 12 + (k * 11) % 34, 2 + (k * 7) % 12
        s.show(art(s, "star_s"), t, end, x, y, enter="pop", enter_s=0.15, exit="fade", exit_s=1.2, z=14)
    ts = times(s, "stars", a, end)
    top = ts[-1] if ts else end - 10
    s.show(art(s, "star"), top, end, cx + 14, 6, enter="pop", enter_s=0.3, exit="fade", exit_s=1.5, z=24)
    s.ring(top, cx + 14, 6, GOLD, r=20, width=2, dur=0.8, z=24)
    for t in times(s, "arms", a, end):
        s.show(art(s, "heart"), t, t + 1.5, cx + 15, s.H - 12, enter="pop", enter_s=0.2, exit="fade", exit_s=0.3,
               z=24)
    s.twinkle(top, end, (WHITE, CREAM, RED), count=8, z=2)


def build_2r(s):
    end = s.cues.duration - 0.1
    sp = FACE_1L
    stage(s, sp[0][0], sp[0][1])
    verse2(s, sp[1][0], sp[1][1])
    guitar_bridge(s, sp[2][0], sp[2][1])
    night_outro(s, sp[3][0], min(sp[3][1], end))
    s.windows = [(a, min(b, end)) for a, b in sp]


# ------------------------------------------------------------------ 1L: chorus scenes

BACKS = [(28, 0, 6), (0, 14, 4), (24, 4, 14)]


def chorus_side(s, n, h, a, b):
    c = s.cues
    cx, cy = s.W // 2, s.H // 2
    s.wash(a, b, BACKS[n], z=0, fade_in=0.3, fade_out=0.3)
    if n == 1:
        s.snow(a, b, count=5, speed=6, z=2)
    if n == 2:
        for x, fl in ((3, False), (s.W - 4, True)):
            s.show(art(s, "cane"), a, b, x, s.H - 7, enter="bottom", enter_s=0.5, exit="fade", exit_s=0.3,
                   z=16) if not fl else s.show(art(s, "cane", flip=True), a, b, x, s.H - 7, enter="bottom",
                                                enter_s=0.5, exit="fade", exit_s=0.3, z=16)
    col = [(RED, WHITE), (GREEN, GOLD), (ROSE, GOLD)][n]
    pr = times(s, "pretty", a, b)
    t_crazy = first(s, "crazy", a, b, a + 4)
    t_known = first(s, "known", a, b, t_crazy + 3)
    t_kiss = h["kiss"]
    t_wild = first(s, "wild", a, b, t_kiss + 1.5)
    t_pb2 = next((t for t in pr if t > t_wild), t_wild + 1.5)
    t_stars = h["stars"]
    t_arms = h["arms"] or t_stars + 2.5
    # 'pretty baby (pretty baby)' : PRETTY / BABY pop, hearts on the echo
    s.show(s.word("PRETTY", col[0], font=6, shade=DEEP), pr[0] if pr else a, t_crazy, cx, cy - 6, enter="left",
           enter_s=0.25, exit="fade", exit_s=0.2, z=24)
    s.show(s.word("BABY", col[1], font=6, shade=DEEP), (pr[0] if pr else a) + 0.5, t_crazy, cx, cy + 5,
           enter="right", enter_s=0.25, exit="fade", exit_s=0.2, z=24)
    for k, t in enumerate(pr[1:3]):
        if t < t_crazy:
            s.show(art(s, "heart"), t, t_crazy, (6, s.W - 7)[k % 2], 6, enter="pop", enter_s=0.15, exit="fade",
                   exit_s=0.2, z=26)
    # 'is it crazy (is it crazy)': CRAZY wobbles on each word
    s.show(s.word("CRAZY?", WHITE, font=6, shade=col[0]), t_crazy, t_known, cx, cy, enter="pop", enter_s=0.3,
           exit="fade", exit_s=0.2, hits=words_in(s, t_crazy + 0.3, t_known), amp=2, z=24)
    # 'think I've known for a while': candy canes slide in, rings on the beats
    s.show(art(s, "cane"), t_known, t_kiss, cx - 8, cy, enter="left", enter_s=0.4, exit="fade", exit_s=0.2, z=20)
    s.show(art(s, "cane", flip=True), t_known, t_kiss, cx + 8, cy, enter="right", enter_s=0.4, exit="fade",
           exit_s=0.2, z=20)
    # 'kiss me now, drive me wild'
    s.show(art(s, "lips", 2), t_kiss, t_wild, cx, cy, enter="pop", enter_s=0.25, exit="fade", exit_s=0.15, z=26)
    s.ring(t_kiss, cx, cy, RED, r=30, width=3, dur=0.7, z=22)
    t_some = first(s, "someday", t_pb2, t_stars, t_pb2 + 1.0)
    s.show(s.word("WILD", col[0], font=6, shade=DEEP), t_wild, t_some, cx, cy, enter="pop", enter_s=0.2,
           exit="fade", exit_s=0.2, hits=c.beats_in(t_wild + 0.3, t_some - 0.5), amp=2, z=24)
    # 'pretty baby, someday maybe' : hearts rise
    for k, t in enumerate(words_in(s, t_pb2, t_stars - 0.3)):
        s.glide(art(s, "heart_p", 2), [(t, 8 + (k * 9) % 32, s.H + 6), (t + 2.0, 8 + (k * 9) % 32, -8)], z=22)
    t_maybe = first(s, "maybe", t_some, t_stars, t_some + 1.2)
    s.show(s.word("SOMEDAY", WHITE, font=6, shade=col[0]), t_some, t_stars - 0.3, cx, cy - 6, enter="left",
           enter_s=0.3, exit="fade", exit_s=0.3, z=24)
    s.show(s.word("MAYBE", col[1], font=6, shade=DEEP), t_maybe, t_stars - 0.3, cx, cy + 5, enter="right",
           enter_s=0.3, exit="fade", exit_s=0.3, hits=c.beats_in(t_maybe + 0.4, t_stars - 0.6), amp=1, z=24)
    # 'we'll look up at the stars': a sky of stars
    s.wash(t_stars - 0.3, t_arms, NIGHT, z=3, fade_in=0.3, fade_out=0.2)
    for k in range(12):
        t = t_stars + k * 0.12
        s.show(art(s, "star_s"), t, b, 3 + (k * 13) % 42, 2 + (k * 5) % 14, enter="pop", enter_s=0.1, exit="fade",
               exit_s=0.3, z=18)
    s.show(art(s, "moon"), t_stars, t_arms, s.W - 7, 6, enter="fade", enter_s=0.4, exit="fade", exit_s=0.2, z=17)
    # 'holding you in my arms': the couple together, a heart over them
    s.show(art(s, "alex"), t_stars + 0.5, b, cx - 4, s.H - 10, enter="left", enter_s=0.5, exit="fade", exit_s=0.3,
           z=20)
    s.show(art(s, "girl", flip=True), t_stars + 0.5, b, cx + 4, s.H - 8, enter="right", enter_s=0.5, exit="fade",
           exit_s=0.3, z=21)
    s.show(art(s, "heart", 2), t_arms, b, cx, 6, enter="pop", enter_s=0.25, exit="fade", exit_s=0.3,
           hits=c.beats_in(t_arms + 0.3, b), amp=1, z=26)


def build_1l(s):
    ch = choruses(s)
    for n, ((a, b), h) in enumerate(zip(FACE_2R, ch)):
        chorus_side(s, n, h, a, b)
    s.windows = list(FACE_2R)

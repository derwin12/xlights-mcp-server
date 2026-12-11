"""'Friends In Low Places' - Matrix Garage Left (48x27): two friends line dancing in every chorus (--overlay: the
shaders play in the verses). User 2026-12-06: "for friends we should have two pixel people come together .. perhaps
do a little line dance moves".

    python matrix_scenes.py stories/scenes/flp_garage_left.py SEQ --model "Matrix Garage Left" --size 48x27 --overlay --out SEQ

Each chorus: a honky-tonk dance floor (dark wall, a neon OASIS glow, wood floor). On the first 'friends' two cowboys
(pink shirt, denim shirt; jeans, boots, tan hats) walk in from opposite sides and meet in the middle, then dance side
by side, in step, a move per beat - a 16-beat routine: grapevine right (step, cross, step, heel), grapevine left,
heel taps, kicks and two claps. On every later 'friends' they turn to each other and clap; on 'okay' they tip their
hats; at the end of the chorus they walk off the way they came.
The last chorus (user 2026-12-06, "a sing-along finale"): two more friends (whiskey and green shirts) walk in from the
sides, and four dance the routine in a line.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from flp_common import BOTTLE, NEON, WHISKEY, WHITE, choruses, times  # noqa: E402

PREFIX = "flp_glinedance"

HEADS = {
    "hat": ["...TTTTT...",
            ".TTTTTTTTT.",
            "....KKK....",
            "....KKK...."],
    "tip": ["......TTTTT",       # hat lifted off to the side
            "....TTTTTTT",
            "....KKK....",
            "....KKK...."],
}
TORSOS = {
    "down": ["...SSSSS...",
             "..SSSSSSS..",
             "..SSSSSSS..",
             "..K.SSS.K..",
             "....jjj...."],
    "hips": ["...SSSSS...",
             "..SSSSSSS..",
             ".S.SSSSS.S.",
             "..S.SSS.S..",
             "....jjj...."],
    "clap": ["...SSSSS...",
             "..SSKKKSS..",
             "..SSSSSSS..",
             "...SSSSS...",
             "....jjj...."],
    "up":   ["...SSSSS.SK",       # right arm up (to the hat)
             "..SSSSSSSS.",
             "..SSSSSS...",
             "..K.SSS....",
             "....jjj...."],
}
LEGS = {
    "together": ["....JJJ....",
                 "....J.J....",
                 "....J.J....",
                 "....J.J....",
                 "....J.J....",
                 "...BB.BB..."],
    "apart":    ["....JJJ....",
                 "...J...J...",
                 "...J...J...",
                 "..J.....J..",
                 "..J.....J..",
                 ".BB.....BB."],
    "cross":    ["....JJJ....",
                 ".....J.....",
                 "....J.J....",
                 "...J...J...",
                 "...J...J...",
                 "..BB...BB.."],
    "heel":     ["....JJJ....",
                 "....J.J....",
                 "....J..J...",
                 "....J...J..",
                 "....J....J.",
                 "...BB....BB"],
    "kick":     ["....JJJ....",
                 "....J.JJ...",
                 "....J...JJB",
                 "....J......",
                 "....J......",
                 "...BB......"],
}
COLS = {"T": (200, 156, 100), "K": (232, 178, 138), "j": (84, 48, 20), "J": (52, 82, 150), "B": (120, 70, 30)}
SHIRTS = (NEON, (66, 108, 162), WHISKEY, BOTTLE)


def pose(s, who, head, torso, legs, flip=False):
    rows = HEADS[head] + TORSOS[torso] + LEGS[legs]
    if flip:
        rows = [r[::-1] for r in rows]
    cols = dict(COLS, S=SHIRTS[who])

    def draw(d, im):
        for y, row in enumerate(rows):
            for x, ch in enumerate(row):
                if ch in cols:
                    d.point((x, y), fill=cols[ch] + (255,))
    return s.drawn(f"flp_ld{who}{head}{torso}{legs}{'f' if flip else ''}", 11, len(rows), draw)


# the 16-beat routine: (torso, legs, flip, x step in pixels)
ROUTINE = [("hips", "apart", False, 2), ("hips", "cross", False, 2), ("hips", "apart", False, 2), ("clap", "heel", False, 0),
           ("hips", "apart", True, -2), ("hips", "cross", True, -2), ("hips", "apart", True, -2), ("clap", "heel", True, 0),
           ("hips", "heel", False, 0), ("hips", "together", False, 0), ("hips", "heel", True, 0), ("hips", "together", False, 0),
           ("down", "kick", False, 0), ("down", "kick", True, 0), ("clap", "together", False, 0), ("clap", "together", False, 0)]


def floor(s, a, b, z=1):
    W, H = s.W, s.H

    def draw(d, im):
        for y in range(H):
            f = y / (H - 1)
            d.line([(0, y), (W - 1, y)], fill=(int(14 + 16 * f), int(6 + 6 * f), int(26 - 10 * f), 255))
        d.rectangle([0, H - 3, W - 1, H - 1], fill=(110, 64, 28, 255))
        for x in range(0, W, 6):
            d.line([(x, H - 3), (x, H - 1)], fill=(70, 40, 16, 255))
        for k in range(3):                                         # the neon glow on the back wall
            d.line([(W // 2 - 10 + k, 3 + k), (W // 2 + 10 - k, 3 + k)], fill=(90 - 25 * k, 14, 60 - 15 * k, 255))
    s.pic(s.drawn(f"flp_ldfloor{W}x{H}", W, H, draw), a, b, W / 2, H / 2, fade_in=0.4, fade_out=0.4, z=z)


def chorus(s, h, crew=2):
    c = s.cues
    W, H = s.W, s.H
    a, z = h["a"], min(h["z"], c.duration - 0.6)
    fr = [t for t in times(s, "friend", a, z)]
    start = (fr[0] if fr else a) - 1.6
    a = max(a - 0.5, start - 0.4)
    floor(s, a, z)
    y = H - 3 - 15 / 2 - 0.5
    home = (W / 2 - 7, W / 2 + 7) if crew == 2 else (W / 2 - 5.5, W / 2 + 5.5, W / 2 - 16, W / 2 + 16)
    who_all = range(crew)
    left = lambda who: who in (0, 2)                         # noqa: E731 - the dancers on the left half
    travel = 1.0 if crew == 2 else 0.5                       # four in a line: shorter grapevine steps
    meet = (fr[0] if fr else a + 1.6)
    beats = [t for t in c.beats_in(a, z + 0.01)]
    walk_in = [t for t in beats if start - 0.01 <= t < meet] or [start]
    # walk in from the sides, a step per half beat
    steps = []
    t = start
    step = (beats[1] - beats[0]) / 2 if len(beats) > 1 else 0.28
    while t < meet - 0.02:
        steps.append(t)
        t += step
    for who in who_all:
        x0, x1 = (-6 if left(who) else W + 6), home[who]
        for k, t in enumerate(steps):
            f = (k + 1) / len(steps)
            x = x0 + (x1 - x0) * f
            s.pic(pose(s, who, "hat", "down", ("apart", "together")[k % 2], flip=not left(who)), t, min(t + step, meet),
                  x, y, z=10 + who)
    # the routine on the beat, in step, side by side
    claps = set(round(t, 2) for t in fr[1:])
    tips = [t for t in times(s, "okay", a, z)]
    dance = [t for t in beats if meet - 0.05 <= t < z - 2.0]
    if not dance or dance[0] > meet + 0.05:
        dance = [meet] + dance
    off = 0
    out_t = z - 2.0
    for k, (t, t1) in enumerate(zip(dance, dance[1:] + [out_t])):
        torso, legs, flip, dx = ROUTINE[k % len(ROUTINE)]
        head = "hat"
        face = (flip, flip)
        if any(t - 0.25 <= c0 < t1 for c0 in claps):            # a later 'friends': turn to each other and clap
            torso, legs, face, dx = "clap", "together", (False, True), 0
        if any(c0 - 0.25 <= t < c0 + 2.7 for c0 in tips):     # 'okay' (sung out ~2.7 s): hats tipped through it
            head, torso, legs, dx = "tip", "up", "together", 0
        off += dx * travel
        for who in who_all:
            fl = face[0] if face[0] == face[1] else not left(who)    # clapping: each faces the middle
            s.pic(pose(s, who, head, torso, legs, flip=fl), t, t1, home[who] + off, y, z=10 + who)
        if torso == "clap" and legs == "together" and face == (False, True):
            s.ring(t, W / 2 + off, y - 3, WHITE, r=5, width=1, dur=0.3, z=12)
        if k % len(ROUTINE) == 15:
            off = 0                                              # back to the middle for the next round
    # walk off the way they came
    w_steps = []
    t = out_t
    while t < z - 0.05:
        w_steps.append(t)
        t += step
    for who in who_all:
        x0, x1 = home[who] + off, (-6 if left(who) else W + 6)
        for k, t in enumerate(w_steps):
            f = (k + 1) / len(w_steps)
            s.pic(pose(s, who, "hat", "down", ("apart", "together")[k % 2], flip=left(who)), t, min(t + step, z),
                  x0 + (x1 - x0) * f, y, z=10 + who)
    s.wash(a, z, (0, 0, 0), z=0)
    return a, z


def build(s):
    ch = choruses(s)
    w = [chorus(s, h, crew=4 if k == len(ch) - 1 else 2) for k, h in enumerate(ch)]
    s.windows = w
    for a, b in w:
        print(f"  dance {a:6.2f} - {b:6.2f}")


def solo(s, h, who, travel=0.5, z=22, cover=False):
    """One line dancer for a small window in chorus h, in step with the garage door: walks in from its side on the
    first 'friends', dances the ROUTINE on the beats (grapevine steps scaled by travel - 0 for a narrow window), tips
    the hat through 'okay', walks off over the chorus's last 2 s like the garage dancers. cover=True lays the dance
    floor over the window's own scene for the whole span (user 2026-12-06: dancers in the window matrices at the end)."""
    c = s.cues
    W, H = s.W, s.H
    z_end = min(h["z"], c.duration - 0.6)
    lz = z_end - 2.0
    fr = times(s, "friend", h["a"], lz)
    meet = fr[0] if fr else h["a"] + 1.6
    la = max(h["a"] - 0.5, meet - 2.0)
    if cover:
        floor(s, la - 0.4, z_end, z=z - 2)
    yy = H - 3 - 15 / 2 - 0.5
    side = -1 if who % 2 == 0 else 1
    s.glide(pose(s, who, "hat", "down", "apart", flip=side > 0), [(la, W / 2 + side * (W / 2 + 6), yy), (meet, W / 2, yy)],
            z=z)
    tips = times(s, "okay", h["a"], lz)
    beats = c.beats_in(meet - 0.05, lz)
    off = 0
    for k, (t, t1) in enumerate(zip(beats, beats[1:] + [lz])):
        torso, legs, flip, dx = ROUTINE[k % len(ROUTINE)]
        head = "hat"
        off = 0 if k % len(ROUTINE) == 0 else off + dx * travel
        if any(c0 - 0.25 <= t < c0 + 2.7 for c0 in tips):
            head, torso, legs = "tip", "up", "together"
        s.pic(pose(s, who, head, torso, legs, flip=flip), t, t1, W / 2 + off, yy, z=z)
    for k in range(8):                                               # walk off outward
        t = lz + k * 0.25
        x = W / 2 + off + side * (W / 2 + 6) * (k + 1) / 8
        s.pic(pose(s, who, "hat", "down", ("apart", "together")[k % 2], flip=side < 0), t, t + 0.25, x, yy, z=z)
    return la - 0.4, z_end

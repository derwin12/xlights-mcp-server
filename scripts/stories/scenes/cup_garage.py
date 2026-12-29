"""'Cupid Shuffle' V2 - Matrix Garage Right 66x44: THE COMPLETE STORY (the music video plays on the left door).

A street party learns the line dance (three dancers in the video's green, red and blue shirts), the sun goes down, and the
party moves on to the big stage (mustard, white jacket, pink). Each call is danced on its beat with the word on top.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cup_common as C  # noqa: E402
from cup_common import (BEAT, BLUE, GREEN, LAMP, LOUD, MAGENTA, MUSTARD, PARTS, RED, STAGE, STAGE_CREW, STREET_CREW, VIOLET, WHITE,  # noqa: E402
                        arrow_im, fd, moves, paste, person, scene, title)

PREFIX = "cup_garR"
WORDCOL = {"right": GREEN, "left": BLUE, "kick": RED, "walk": MUSTARD}


def car_im(k):
    from PIL import Image, ImageDraw
    im = Image.new("RGBA", (30, 13), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    y = k % 2
    d.polygon([(7, 5 - y), (11, 1 - y + (y > 0)), (20, 1 - y + (y > 0)), (24, 5 - y)], fill=C.rgba((150, 210, 240)))
    d.rectangle([0, 5 - y, 29, 9 - y], fill=C.rgba(MUSTARD))
    d.line([(15, 1), (15, 8 - y)], fill=C.rgba((160, 110, 20)))
    d.rectangle([28, 6 - y, 29, 7 - y], fill=C.rgba(WHITE))
    for x in (6, 23):
        d.ellipse([x - 3, 7, x + 2, 12], fill=C.rgba((120, 120, 140)))
        d.point((x - 1 + (k % 2), 9), fill=C.rgba(WHITE))
    return im


def build(s):
    c = s.cues
    W, H = s.W, s.H
    for nm, (a, b) in PARTS:
        a = max(a, .5)
        scene(s, nm, c)
        crew = STAGE_CREW if nm in STAGE else STREET_CREW
        mv = moves(nm, c)
        for k, (p, q, x, pose, flip, back, call) in enumerate(mv):
            u = (p - a) / (b - a)
            for j, who in enumerate(crew):
                if nm == "intro" and u < (.15, .45, .7)[(1, 0, 2)[j]]:
                    continue                                       # the crew turns up one by one
                if nm in ("verse1", "verse2", "bridge") and j != 1:   # a soloist in front, the other two smaller at the sides
                    solo = crew[(int((p - a) / (8 * BEAT)) + j) % 3]
                    person(s, p, q, W / 2 + (j - 1) * 24, H - 4, 14, 22, "bop0" if k % 2 else "bop1", solo, flip=j == 2, z=12, **fd(nm, p, q))
                    continue
                if nm in ("verse1", "verse2", "bridge"):
                    turn = int((p - a) / (8 * BEAT))
                    ps = (("wave", "bop1", "wave", "bop0"), ("out", "in", "kick", "in"), ("cheer", "down", "cheer", "down"))[turn % 3][k % 4]
                    person(s, p, q, W / 2, H, 21, 32, ps, crew[(turn + 1) % 3], flip=k % 8 >= 4, z=20, **fd(nm, p, q))
                    continue
                x0 = W / 2 + (j - 1) * 19.5 + (x - 2) * 3 * nm.startswith("ref")
                person(s, p, q, x0, H, 19, 29 if nm.startswith(("ref", "hook")) else 27, pose, who, flip ^ (j == 2 and nm == "outro"), back, z=20 + (j == 1), **fd(nm, p, q))
        if nm.startswith("ref"):
            for t, kind, i in [k for k in C.CALLS if a - .05 <= k[0] < b - .05]:
                e = min(t + 2 * BEAT, b)
                w = title(s, kind.upper(), WHITE, WORDCOL[kind], 2 if kind != "right" else 1)
                if kind in ("right", "left"):
                    r = kind == "right"
                    w = title(s, kind.upper(), WHITE, WORDCOL[kind], 1)
                    s.show(w, t, e, W / 2 + (-13 if r else 13), 7, enter="pop", enter_s=.12, z=40)
                    n = i + 1
                    for m in range(2):                             # arrows run off the way everybody steps
                        x0 = W / 2 + (4 if r else -4) + (m * 13 if r else -m * 13)
                        paste(s, f"ar{int(r)}_{m}", arrow_im(12, 11, r, (MUSTARD, WHITE)[m]), t, e, at=(x0 + (2 if r else -14), 2),
                              to=(x0 + (8 if r else -20), 2), z=38)
                    _ = n
                else:
                    s.show(w, t, e, W / 2, 8, enter="pop", enter_s=.12, z=40)
                if kind == "kick":
                    s.ring(t, W / 2 + (22 if i % 2 == 0 else -22), H - 8, (MUSTARD, WHITE)[i % 2], r=16, width=2, dur=.5, z=18)
        elif nm.startswith("hook"):
            for t in c.bars_in(a - .05, b - .5):
                s.show(title(s, "DOWN", WHITE, crewcol(nm), 2), t, t + 2 * BEAT, W / 2, 8, enter="top", enter_s=.12, z=40)
                s.show(title(s, "DANCE", WHITE, MUSTARD, 2), t + 2 * BEAT, min(b, t + 4 * BEAT), W / 2, 8, enter="pop", enter_s=.12, z=40)
        elif nm in ("intro", "crowd", "outro"):
            t0 = 8.0 if nm == "intro" else a
            for w, col, y in (("CUPID", GREEN if nm not in STAGE else VIOLET, 4), ("SHUFFLE", RED if nm not in STAGE else MAGENTA, 12)):
                s.show(title(s, w, WHITE, col, 1), t0 + (y > 6) * .4, b, W / 2, y, enter="pop", exit="fade" if nm == "outro" else None, exit_s=1.0,
                       hits=c.beats_in(t0 + 1, b - 1.6)[::2], amp=1, z=40)
        if nm == "verse1":                                     # the old gold car cruises past twice
            for t0, sg in ((a + 2, 1), (a + 14, -1)):
                for k, (p, q) in enumerate(C.steps(c, t0, t0 + 7, 1)):
                    n = 7 / BEAT
                    x0, x1 = -32 + 100 * k / n, -32 + 100 * (k + 1) / n
                    im = car_im(k)
                    if sg < 0:
                        x0, x1, im = W - 30 - x0, W - 30 - x1, im.transpose(0)
                    paste(s, f"car{sg}_{k % 2}", im, p, q, at=(x0, 21), to=(x1, 21), z=8)
        if nm == "outro":
            for k, t in enumerate(c.beats_in(a, C.END - 2)):
                s.burst(t, t + .5, ((MAGENTA, WHITE), (MUSTARD, LAMP), (BLUE, WHITE))[k % 3], n=6, at=((k * 23 + 9) % W, 22 + (k * 7) % 10), z=16)
    s.windows = [(0.0, c.duration)]
    _ = LOUD


def crewcol(nm):
    return MAGENTA if nm in STAGE else GREEN

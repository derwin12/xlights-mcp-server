"""KISS 'Rock And Roll All Nite' - the two garage doors as ONE stage (no video, user). Run once per door; things
that cross leave the left door's right edge and enter the right door's left edge.

    python matrix_scenes.py stories/scenes/kiss_garage.py SEQ --model "Matrix Garage Left"  --size 48x27 --out SEQ
    python matrix_scenes.py stories/scenes/kiss_garage.py SEQ --model "Matrix Garage Right" --size 66x44 --out SEQ

  Left door : Snow (singer) and Candy (guitar), an amp behind each.  Right door: Holly's drum riser in the middle,
  Rudy (bass) beside it, amp stacks at the edges. A string of Christmas lights along the top of both doors.
  intro  dark stage, lightning on the riff's bars; the band walks on one by one (Candy, Holly, Rudy, Snow last)
  verse  the band bobs on the beats, snow falls in verse 1, gold sparkle in verse 2
  pre    spotlights sweep, lightning bolts flicker, the band bobs on every beat
  chorus no backdrop: the chorus shader (Kaleidoscope Jewels) plays as the LED wall behind the band;
         pyro shoots up at the stage edges on each title 'rock' (Snow's arms go up), a lightning bolt crosses both
         doors on 'night', fireworks on 'party'; Holly hits on every beat
  ch3    a Christmas tree rises behind the left door's pair, a disco ball lowers on the right
  outro  a wall of pyro, the band jumps on the last bars, a gold star and sparks, out
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kiss_common as C  # noqa: E402
from kiss_common import (GOLD, GREEN, ICE, NIGHT, RED, SILVER, WHITE, art, art_big, part, sky, times)  # noqa: E402


def model_arg():
    return sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else ""


SIDE = "right" if "Right" in model_arg() else "left"
PREFIX = f"kiss_garage_{SIDE}"
L = SIDE == "left"

BACK = {"intro": (NIGHT, (20, 6, 30)), "v1": ((4, 8, 30), (30, 30, 70)), "pre1": (NIGHT, (50, 30, 10)),
        "ch1": ((30, 2, 10), (80, 10, 20)), "v2": ((4, 10, 30), (20, 40, 70)), "pre2": (NIGHT, (50, 30, 10)),
        "ch2": ((2, 24, 10), (20, 70, 30)), "ch3": ((30, 2, 10), (90, 20, 20)), "outro": (NIGHT, (60, 20, 10))}


def build(s):
    c = s.cues
    W, H = s.W, s.H
    X, end = W / 2, c.duration - 0.2
    F = 1.5 if H >= 40 else 1.0                     # figure scale (20 -> 30 rows on the big door)

    def spr(name, **kw):
        return art(s, name, 1, **kw) if F == 1 else art_big(s, name, F, **kw)

    FLOOR = H - 2                                   # stage floor row
    floor = s.drawn(f"kiss_floor{W}", W, 2, lambda d, im: (d.rectangle([0, 0, W - 1, 1], fill=(60, 60, 74, 255)),
                                                            [d.point((x, 0), fill=SILVER + (255,))
                                                             for x in range(0, W, 4)]))
    s.pic(floor, 0.3, end, X, H - 1, fade_in=0.5, fade_out=0.5, z=3)
    for name, (a, b) in C.PARTS:
        a, b = max(a, 0.1), min(b, end)
        if C.KIND[name] == "chorus":
            continue                                # the Kaleidoscope Jewels shader is the LED wall behind the band
        top, bot = BACK[name]
        s.pic(sky(s, f"g{name}", top, bot), a, b, X, H / 2, fade_in=0.4, fade_out=0.4, z=1)

    # Christmas lights along the top: a wire and bulbs that blink through the part's colours
    wire = s.drawn(f"kiss_wire{W}", W, 2, lambda d, im: [d.point((x, round(0.8 * abs(((x % 8) - 4) / 4))),
                                                                  fill=(30, 70, 30, 255)) for x in range(W)])
    s.pic(wire, 13.6, end, X, 1, fade_in=0.5, fade_out=0.5, z=4)
    bulbs = [(x, 2) for x in range(4 if L else 0, W, 8)]
    for name, (a, b) in C.PARTS[1:]:
        b = min(b, end)
        cols = (RED, GREEN, GOLD, ICE) if C.KIND[name] != "chorus" else (RED, GREEN, WHITE, GOLD)
        for i, (bx, by) in enumerate(bulbs):
            col = cols[i % len(cols)]
            dot = s.drawn(f"kiss_bulb_{col[0]}{col[1]}", 1, 2, lambda d, im, col=col: d.rectangle(
                [0, 0, 0, 1], fill=col + (255,)))
            step = 2 if C.KIND[name] == "chorus" else 4
            bt = c.beats_in(a, b)
            for j in range(0, len(bt) - 1, step):
                if (j // step + i) % 2 == 0:
                    s.pic(dot, bt[j], bt[min(j + step, len(bt) - 1)], bx + 0.5, by + 1, z=5)

    # where everybody stands (centre x, feet on the floor)
    fh = s.size(spr("snow"))[1]
    yf = FLOOR - fh / 2
    if L:
        cast = {"candy": (W * 0.72, 1.0), "snow": (W * 0.32, 13.0)}
        amps = [W * 0.12, W * 0.92]
    else:
        cast = {"deer": (W * 0.2, 10.0)}
        amps = [W * 0.05, W * 0.95]
    kit = spr("kit")
    kw, kh = s.size(kit)
    riser_h = round(3 * F)
    kx, ky = W * 0.6, FLOOR - riser_h - kh / 2

    # amps (stacked on the big door)
    amp = spr("amp")
    aw, ah = s.size(amp)
    for k, x in enumerate(amps):
        for j in range(2 if H >= 40 else 1):
            s.show(amp, 2.0 + 0.3 * k + 0.2 * j, end, x, FLOOR - ah / 2 - j * ah, enter="bottom", exit="fade", z=8)

    beats = c.beats_in(0, end)
    hk = C.hooks(s)

    def perform(name, alt, a, b, x, y, alts, alt_len, hits, enter):
        """name on stage a..b hopping on hits; swapped for `alt` for alt_len after each time in alts."""
        key, key2 = spr(name), (spr(alt) if alt else None)
        segs, t = [], a
        for h in sorted(alts):
            if key2 is None or h < t + 0.4 or h + alt_len > b - 0.4:
                continue
            segs.append((key, t, h))
            segs.append((key2, h, h + alt_len))
            t = h + alt_len
        segs.append((key, t, b))
        for i, (k, p, q) in enumerate(segs):
            hs = [h for h in hits if p + 0.05 < h < q - 0.3]
            if i == 0:
                s.show(k, p, q, x, y, enter=enter, exit="fade" if i == len(segs) - 1 else None, enter_s=0.6,
                       exit_s=0.8, hits=hs, amp=F, z=20)
            else:
                s.hold(k, p, q, x, y, hits=hs, amp=F, fade_out=0.8 if i == len(segs) - 1 else 0, z=20)

    for name, (x, t_in) in cast.items():
        alt, alts = ("snow_up", hk) if name == "snow" else (None, [])
        perform(name, alt, t_in, end, x, yf, alts, 1.3, beats[::2], "left" if L else "right")
    # Holly behind the kit on the riser
    if not L:
        riser = s.drawn(f"kiss_riser{round(kw)}x{riser_h}", kw + 4, riser_h, lambda d, im: (
            d.rectangle([0, 0, kw + 3, riser_h - 1], fill=(50, 50, 62, 255)),
            d.line([(0, 0), (kw + 3, 0)], fill=SILVER + (255,))))
        s.show(riser, 6.6, end, kx, FLOOR - riser_h / 2, enter="bottom", exit="fade", z=9)
        hol = spr("holly")
        hit = spr("holly_hit")
        hy = ky - kh / 2 + 9 * F - s.size(hol)[1] / 2      # his chest behind the bass drum
        s.show(hol, 7.0, 13.6, kx, hy, enter="bottom", z=10)
        s.show(kit, 7.0, end, kx, ky, enter="bottom", exit="fade", z=11)
        # verses: a hit on each bar; choruses / pre: on every beat
        t = 13.6
        for name, (a, b) in C.PARTS[1:]:
            b = min(b, end)
            hits = c.bars_in(a, b) if C.KIND[name] == "verse" else c.beats_in(a, b)
            t = a
            for h in hits:
                if h < t:
                    continue
                if h > t + 0.02:
                    s.pic(hol, t, h, kx, hy, z=10)
                q = min(b, h + 0.15)
                s.pic(hit, h, q, kx, hy, z=10)
                t = q
            if t < b:
                s.pic(hol, t, b, kx, hy, fade_out=0.8 if b >= end - 0.05 else 0, z=10)

    # ---- intro: lightning on the riff's bars, spot sweeps
    a, b = part("intro")
    bolt = spr("bolt")
    for j, t in enumerate(c.bars_in(0.5, b - 0.5)):
        if j % 2 == (0 if L else 1):
            s.pic(bolt, t, t + 0.25, W * (0.3 + 0.4 * ((j // 2) % 2)), H * 0.35, z=24)
            s.wash(t, t + 0.12, (90, 90, 120), z=2)

    # ---- verses
    a, b = part("v1")
    s.snow(a + 0.5, b, count=5 if L else 8, speed=8, z=6)
    a, b = part("v2")
    s.twinkle(a, b, (GOLD, WHITE), count=6 if L else 10, z=6)

    # ---- pre-choruses: spotlights + flickering bolts
    for name in ("pre1", "pre2"):
        a, b = part(name)
        for j, t in enumerate(c.bars_in(a, b)):
            s.sweep(t, t + 0.9, (GOLD, ICE)[j % 2], side=("left", "right")[(j + (0 if L else 1)) % 2],
                    tail=(40, 30, 10), z=5)
        for j, t in enumerate(c.beats_in(b - 2.0, b)):
            if j % 2 == 0:
                s.pic(bolt, t, t + 0.12, W * (0.2 + 0.6 * ((j // 2) % 2)), H * 0.3, z=24)

    # ---- choruses
    fw, fhh = round(5 * F), round(H * 0.55)
    edges = (W * 0.04, W * 0.96)
    for t in hk:
        for x in edges:
            C.pyro(s, t, t + 1.2, x, FLOOR, fw, fhh)
    # 'night': a lightning bolt across both doors
    big = spr("bolt")
    for t in times(s, "night"):
        a0, a1 = (t, t + 0.45) if L else (t + 0.45, t + 0.9)
        bw = s.size(big)[0]
        s.pic(big, a0, a1, -bw / 2, H * 0.3, to=(W + bw / 2, H * 0.3), z=24)
    # 'party': fireworks
    for j, t in enumerate(times(s, "party", 40, end)):
        cols = [(RED, GOLD, WHITE), (GREEN, WHITE, GOLD), (RED, GREEN, WHITE)][j % 3]
        s.burst(t, t + 1.0, list(cols), n=8, at=(W * (0.3 if (j + (0 if L else 1)) % 2 else 0.7), H * 0.3),
                duration=70, z=12)
    # confetti in the choruses
    for name in ("ch1", "ch2", "ch3"):
        a, b = part(name)
        s.twinkle(a, b, C.COLS[name] + (WHITE,), count=6 if L else 10, z=6)

    # ---- ch3: a Christmas tree behind (left), presents (right)
    a, b = part("ch3")
    if L:
        tw, th = 15, 22
        key, spots = C.xmas_tree(s, tw, th)
        s.show(key, a + 0.3, b, W * 0.52, FLOOR - th / 2, enter="bottom", enter_s=0.8, exit="fade", z=7)
        x0, y0 = W * 0.52 - tw / 2, FLOOR - th
        for i, (ox, oy) in enumerate(spots):
            col = (RED, GOLD, WHITE, ICE)[i % 4]
            dot = s.drawn(f"kiss_o_{col[0]}{col[1]}", 1, 1, lambda d, im, col=col: d.point((0, 0), fill=col + (255,)))
            bt = c.beats_in(a + 1.2, b)
            for j in range(i % 2, len(bt) - 1, 2):
                s.pic(dot, bt[j], bt[j + 1], x0 + ox + 0.5, y0 + oy + 0.5, z=7)
    else:
        # a disco ball lowers over the riser and turns; presents by the right amp stack
        d = round(9 * F)
        dy, dx = H * 0.15, W * 0.36
        line = s.drawn(f"kiss_dline{round(dy)}", 1, max(1, round(dy - d / 2)), lambda d_, im: d_.line(
            [(0, 0), (0, im.height - 1)], fill=(150, 150, 160, 255)))
        s.pic(line, a + 0.3, b, dx, (dy - d / 2) / 2, fade_in=0.3, fade_out=0.3, z=12)
        s.pic(C.disco(s, d, 0), a + 0.3, a + 1.0, dx, -d / 2, to=(dx, dy), z=13)
        C.spinner(s, lambda j: C.disco(s, d, j), a + 1.0, b, dx, dy, step=0.12, steps=8, fade_out=0.3, z=13)
        s.twinkle(a + 1.0, b, (WHITE, ICE, GOLD), count=10, z=6)

    # ---- outro: a wall of pyro on the bars, a star
    a, b = part("outro")
    for j, t in enumerate(c.bars_in(a, b - 2.5)):
        for k in range(4):
            if (k + j) % 2 == 0:
                C.pyro(s, t, t + 1.0, W * (0.1 + 0.27 * k), FLOOR, fw, round(H * 0.7))
    star = spr("star")
    sy = H * (0.28 if L else 0.13)
    s.show(star, b - 2.6, end, X if L else kx, sy, enter="pop", exit="fade", exit_s=1.0, z=26)
    s.burst(b - 2.6, b - 1.2, [GOLD, WHITE, RED], n=10, at=(X if L else kx, sy), duration=70, z=12)
    _ = (GREEN,)
    s.windows = [(0.0, c.duration)]

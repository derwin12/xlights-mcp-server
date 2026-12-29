"""Chicken Techno - the two garage matrices: a barnyard rave on one 96-wide stage across both doors (no video).

    python matrix_scenes.py stories/scenes/chicken_garage.py SEQ --model "Matrix Garage Left"  --size 48x27 --out SEQ
    python matrix_scenes.py stories/scenes/chicken_garage.py SEQ --model "Matrix Garage Right" --size 66x44 --out SEQ

Left door: the red barn with the DJ hen (headphones) at her deck on the grass; right door: the dance floor - three
hens taking turns hopping on the beats under a disco egg. A fence runs along the bottom of both doors.
  intro    CHICKEN on the left, TECHNO on the right, popping in on the first clucks
  groove   the barn and the DJ fade in, she bobs on the beats; the dancers arrive one per bar
  drops    an egg (every 3rd a feather) flies out of the barn loft and arcs onto the dance floor on every cluck;
           the disco egg spins; rave light beams (magenta / cyan rings) on the bars; BAWK on the 1st bar
  breaks   night falls: a moon, snow, the dancers stand still, the barn's loft window glows
  outro    a string of Christmas lights across both doors, the hens in Santa hats, MERRY left / XMAS right
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from chicken_common import (BPM, BREAKS, BUILDS, CHICK, CREAM, CYAN, DEEP, DROPS, GOLD, GREEN, INTRO,  # noqa: E402
                            MAGENTA, NIGHT, OUTRO, RED, WHITE, art, barn, clucks, disco_egg, garland, piece, rnd)

DOOR = 48


def model_arg():
    return sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else ""


SIDE = "right" if "Right" in model_arg() else "left"
PREFIX = f"chicken_garage_{SIDE}"


def build(s):
    c = s.cues
    end = c.duration - 0.2
    W, H = s.W, s.H
    left, right = SIDE == "left", SIDE == "right"
    off = DOOR if right else 0
    sx = W / DOOR
    k = 2 if H >= 40 else 1          # Garage Right (66x44) draws its sprites at 2x
    beat = 60 / BPM

    def X(gx):
        return (gx - off) * sx

    floor = H - 3 * k                # feet line, just above the fence
    s.wash(0, end, NIGHT, z=0, fade_in=0.5, fade_out=1.0)
    grass = s.drawn(f"ck_grass{W}x{k}", W, 2 * k, lambda d, im: d.rectangle([0, 0, W - 1, 2 * k - 1],
                                                                          fill=(20, 110, 30, 255)))
    s.pic(grass, BUILDS[0][0], end, W / 2, H - k, fade_in=0.5, fade_out=1.0, z=2)
    fence = s.drawn(f"ck_gfence{W}x{k}", W, 4 * k, lambda d, im: [
        d.rectangle([0, k, W - 1, 2 * k - 1], fill=(235, 235, 235, 255)),
        [d.rectangle([x, 0, x + k - 1, 4 * k - 1], fill=(235, 235, 235, 255)) for x in range(2, W, 6 * k)]])
    s.pic(fence, BUILDS[0][0], end, W / 2, H - 2 * k, fade_in=0.5, fade_out=1.0, z=30)

    # intro words
    word = s.word("CHICKEN" if left else "TECHNO", CHICK if left else CYAN, font=6, scale=k, shade=DEEP)
    first = (clucks(s, 0, INTRO[1] + 0.2) or [0.5])[0]
    s.show(word, max(0.3, first - 0.05), BUILDS[0][0] + 1.0, W / 2, H / 2 - 2 * k, enter="pop", exit="fade",
           exit_s=0.4, hits=clucks(s, first + 0.3, BUILDS[0][0]), amp=k, z=40)

    # --- the barn and the DJ (left door)
    barn_gx, loft = 14, None
    if left:
        bw, bh = 24, min(H - 6, 22)
        bk = barn(s, bw, bh)
        bx, by = X(barn_gx), floor - bh / 2 + 1
        loft = (bx, by - bh / 2 + bh // 4 + 2)
        s.pic(bk, BUILDS[0][0], OUTRO[0] + 0.5, bx, by, fade_in=1.0, fade_out=0.5, z=10)
        # the DJ: hen with headphones behind a deck
        deck = s.drawn("ck_deck", 14, 5, lambda d, im: [
            d.rectangle([0, 1, 13, 4], fill=(50, 50, 60, 255)),
            d.ellipse([1, 0, 5, 3], fill=(20, 20, 20, 255), outline=(200, 200, 210, 255)),
            d.ellipse([8, 0, 12, 3], fill=(20, 20, 20, 255), outline=(200, 200, 210, 255)),
            d.point((10, 1), fill=(255, 30, 190, 255))])
        dx = X(36)
        s.pic(deck, BUILDS[0][0] + 0.5, end, dx, floor - 2, fade_in=0.6, fade_out=1.0, z=22)
        dj_beats = [t for a, b in BUILDS + DROPS for t in c.beats_in(a + 0.3, b - 0.3)]
        s.show(art(s, "hen"), BUILDS[0][0] + 0.5, end, dx, floor - 10, enter="fade", enter_s=0.6, exit="fade",
               exit_s=1.0, hits=dj_beats, amp=1, z=20)
        s.show(art(s, "headphones"), BUILDS[0][0] + 0.5, OUTRO[0], dx + 1, floor - 14, enter="fade", enter_s=0.6,
               exit="fade", exit_s=0.3, hits=dj_beats, amp=1, z=21)

    # --- the dance floor (right door)
    dancers = [57, 72, 87]           # hen, chick, hen (facing each other) - three 2x hens overlap on 66 wide
    disco = (72, 5 * k)
    if right:
        allbeats = sorted(t for a, b in DROPS + BUILDS for t in c.beats_in(a, b))
        for i, gx in enumerate(dancers):
            arrive = (c.bars_in(BUILDS[0][0], BUILDS[0][1]) + [BUILDS[0][1]] * 3)[i]
            # take turns: each dancer hops on one beat of three
            hops = [t for j, t in enumerate(allbeats) if j % 3 == i]
            key, y = (art(s, "chick", k), floor - 3 * k) if i == 1 else (art(s, "hen", k, flip=(i == 2)),
                                                                          floor - 6 * k)
            s.show(key, arrive, end, X(gx), y, enter="right", enter_s=0.5, exit="fade", exit_s=1.0, hits=hops,
                   amp=2 * k, z=20)
        for a, b in DROPS:          # the disco egg spins, one frame per half-beat
            t, n = a, 0
            while t < b - 0.01:
                s.pic(disco_egg(s, n, 1), t, min(b, t + beat / 2), X(disco[0]), disco[1] + 2, z=25)
                t += beat / 2
                n += 1
            for j, t in enumerate(c.bars_in(a, b)):
                s.ring(t, X(disco[0]), disco[1] + 2, (MAGENTA, CYAN)[j % 2], r=30 * k, width=1 + k, dur=0.6)

    # --- drops: eggs fly from the loft to the dance floor on every cluck
    for di, (a, b) in enumerate(DROPS):
        for n, t in enumerate(clucks(s, a, b - 0.3)):
            gx1 = 56 + rnd(t) * 36
            pts = [(t, barn_gx, 0.35), (t + 0.45, (barn_gx + gx1) / 2, 0.05), (t + 0.9, gx1, 0.8)]
            s.glide(piece(s, n, k), [(tt, X(gx), fy * H) for tt, gx, fy in pts], z=28)
        bar1 = (c.bars_in(a, b) or [a])[0]
        if (di % 2 == 0) == left:
            s.show(s.word("BAWK", (CHICK, WHITE, MAGENTA, CYAN)[di], font=6, scale=k, shade=DEEP), bar1,
                   bar1 + 1.4, W / 2, 5 * k, enter="pop", exit="fade", exit_s=0.25, z=40)
        s.wash(a, a + 0.25, WHITE, z=3, fade_out=0.2)

    # --- breaks: night, a moon, snow
    for a, b in BREAKS:
        s.wash(a, b, (6, 8, 40), z=1, fade_in=0.3, fade_out=0.3)
        if right:
            moon = s.drawn(f"ck_moon{k}", 6 * k, 6 * k, lambda d, im: d.ellipse([0, 0, 6 * k - 1, 6 * k - 1],
                                                                             fill=(250, 245, 210, 255)))
            s.pic(moon, a, b, W - 6 * k, 5 * k, fade_in=0.4, fade_out=0.4, z=5)
        s.snow(a, b, count=6, speed=10, z=6)
        if left and loft:
            glow = s.drawn("ck_loftglow", 5, 5, lambda d, im: d.ellipse([0, 0, 4, 4], fill=(255, 220, 120, 255)))
            s.pic(glow, a, b, loft[0], loft[1], fade_in=0.3, fade_out=0.3, z=11)

    # --- outro: Christmas lights, Santa hats, MERRY / XMAS
    a = OUTRO[0]
    s.pic(garland(s, W, 8, 4, phase=0 if left else 1), a, end, W / 2, 4, fade_in=0.4, fade_out=1.0, z=35)
    if right:
        for i in (0, 2):
            gx = dancers[i]
            s.show(art(s, "minisanta", k, flip=(i == 2)), a + 0.3 + i * 0.2, end, X(gx) + (k if i == 0 else -k),
                   floor - 12 * k - k, enter="top", exit="fade", exit_s=1.0, z=24)
        s.show(s.word("XMAS", GREEN, font=6, shade=WHITE), a + 1.0, end, W / 2, 10, enter="pop", exit="fade",
               exit_s=1.0, z=40)
    else:     # the barn has gone: MERRY where it stood, the DJ keeps playing in a Santa hat
        s.show(art(s, "minisanta"), a + 0.3, end, X(36) + 1, floor - 16, enter="top", exit="fade", exit_s=1.0,
               z=24)
        s.show(s.word("MERRY", RED, font=6, shade=GOLD), a + 1.0, end, X(14), H / 2 + 1, enter="pop", exit="fade",
               exit_s=1.0, z=40)
    s.twinkle(a, end, (RED, GREEN, GOLD, CREAM), count=8, z=4)
    s.windows = [(0.0, end)]

"""Teknova 'Popcorn 2k18' - the two garage matrices: the cinema concession (one 96-wide stage across both doors).

    python matrix_scenes.py stories/scenes/popcorn_garage.py SEQ --model "Matrix Garage Left"  --size 48x27 --out SEQ
    python matrix_scenes.py stories/scenes/popcorn_garage.py SEQ --model "Matrix Garage Right" --size 48x27 --out SEQ
    (production: Matrix Garage Right is a 66x44 Matrix - --size 66x44, the stage stretches to fit)
    EON remix (SONG 2012): Garage Left is dark, so the right door alone plays BOTH halves ('both'): the cart on its
    left, the screen on its right, popcorn arcing from one to the other (user: "we are missing half the story").

Left door: the red popcorn cart with its glass case; right door: the movie screen. Marquee bulbs chase along the top
of both doors (one bulb per beat in the builds, per half-beat in the drops).
  intro    the marquee lights up bulb by bulb, POP on the left, CORN on the right on the last bar
  drops    popcorn shoots out of the cart and arcs across onto the right door on every note; the case fills; the
           screen flashes per bar
  breaks   the screen plays a snowy Christmas movie (a pine, snow); the cart glows
  builds   rings pulse out of the cart on the beats, faster in the last 2 bars
  outro    a popcorn-and-cranberry garland swags across both doors, MERRY on the left, XMAS on the right
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from popcorn_common import (BPM, BREAKS, BUILDS, BUTTER, CREAM, DEEP, DROPS, GOLD, GREEN, NIGHT, OUTRO, RED,  # noqa: E402
                            SONG, WHITE, art, garland, piece, pops, rnd)

DOOR = 48


def model_arg():
    return sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else ""


SIDE = "right" if "Right" in model_arg() else "left"
if SONG == "2012" and SIDE == "right":
    SIDE = "both"      # EON remix: Garage Left stays dark, so the whole two-door story plays on Garage Right (user)
PREFIX = f"popcorn_garage_{SIDE}"


def build(s):
    c = s.cues
    end = c.duration - 0.2
    W, H = s.W, s.H
    both = SIDE == "both"
    left = SIDE == "left" or both          # the cart side's things
    right = SIDE == "right" or both        # the screen side's things
    off = DOOR if SIDE == "right" else 0
    sx = W / (2 * DOOR if both else DOOR)

    def X(gx):
        return (gx - off) * sx

    s.wash(0, end, NIGHT, z=0, fade_in=1.0, fade_out=1.5)
    # the marquee: a row of bulbs along the top, chasing
    bulbs_x = list(range(2, 96, 4))

    def bulb_frame(k):
        def draw(d, im):
            for i, gx in enumerate(bulbs_x):
                x = int(X(gx))
                if 0 <= x < W:
                    on = (i + k) % 3 == 0
                    d.rectangle([x, 0, x + 1, 1], fill=((255, 230, 120) if on else (120, 70, 10)) + (255,))
        return s.drawn(f"pc_marq_{SIDE}{W}_{k}", W, 2, draw)
    frames = [bulb_frame(k) for k in range(3)]

    def marquee(a, b, step):
        t, i = a, 0
        while t < b - 0.01:
            s.pic(frames[i % 3], t, min(b, t + step), W / 2, 1, z=6)
            t += step
            i += 1
    beat = 60 / BPM
    marquee(2.0, DROPS[0][0], beat)
    for a, b in DROPS:
        marquee(a, b, beat / 2)
    for a, b in BREAKS + BUILDS:
        marquee(a, b, beat)
    marquee(OUTRO[0], end, beat)

    # the cart (left door) and the screen (right door)
    cart_x, case_top = 24, 6
    if both:   # the cart and the screen side by side on one door (positions in stage units, X() squeezes them)
        cart_x = max(13, W * 0.2) / sx
    def draw_cart(d, im):
        d.rectangle([4, 0, 19, 1], fill=(200, 20, 20, 255))                  # red roof
        d.rectangle([5, 2, 18, 13], outline=(200, 220, 240, 255))           # glass case
        d.rectangle([3, 14, 20, 19], fill=(200, 20, 20, 255))               # cart body
        d.rectangle([8, 15, 15, 17], fill=(255, 210, 40, 255))              # gold panel
        for x in (6, 17):
            d.ellipse([x - 2, 19, x + 1, 21], fill=(60, 60, 70, 255))       # wheels
    cart = s.drawn("pc_cart", 24, 22, draw_cart)
    sw, sh = (34, 17) if not both or W >= 60 else (22, 12)

    def draw_screen(d, im):
        d.rectangle([0, 0, sw - 1, sh - 1], fill=(200, 215, 255, 255))
        d.rectangle([0, 0, sw - 1, sh - 1], outline=(150, 10, 20, 255))
    screen = s.drawn("pc_screen", sw, sh, draw_screen)
    scr_x, scr_y = 72, 12
    if both:
        scr_x, scr_y = (W - sw / 2 - 2) / sx, max(12, sh / 2 + 3)
    if left:
        s.pic(cart, 1.0, OUTRO[0], X(cart_x), H - 11, fade_in=1.5, fade_out=0.5, z=10)
    if right:
        s.pic(screen, 1.0, OUTRO[0], X(scr_x), scr_y, fade_in=1.5, fade_out=0.5, z=8)
    for a, b in DROPS:
        if left:          # the case fills
            for i, t in enumerate(c.bars_in(a, b)[::4]):
                lvl = min(10, 2 + i * 2)
                heap = s.drawn(f"pc_case{lvl}", 12, lvl, lambda d, im, lvl=lvl: [
                    d.point((x, y), fill=((255, 250, 230) if (x + y) % 3 else (255, 200, 40)) + (255,))
                    for x in range(12) for y in range(lvl)])
                s.pic(heap, t, b, X(cart_x), H - 11 - 11 + 13 - lvl / 2, z=11)
        if right:
            for k, t in enumerate(c.bars_in(a, b)):
                col = (BUTTER, WHITE, RED, GREEN)[k % 4]
                tint = s.drawn(f"pc_flash{k % 4}", sw - 2, sh - 2,
                               lambda d, im, col=col: d.rectangle([0, 0, sw - 3, sh - 3], fill=col + (255,)))
                s.pic(tint, t, t + 0.3, X(scr_x), scr_y, fade_out=0.25, z=9)
        notes = sorted(set(pops(s, a, b)) | set(c.beats_in(a + 0.2, b)))
        for n, t in enumerate(notes):
            gx1 = 54 + rnd(t) * 36
            if both:     # land on the screen's side
                gx1 = scr_x + (rnd(t) - 0.5) * sw / sx
            pts = [(t, cart_x, H - 18), (t + 0.45, (cart_x + gx1) / 2, 3), (t + 0.9, gx1, H - 3)]
            s.glide(piece(s, n), [(tt, X(gx), y) for tt, gx, y in pts], z=24)
        if both:
            s.show(s.word("POP", BUTTER, font=6, shade=DEEP), a, a + 1.5, X(cart_x), 7, enter="pop", exit="fade",
                   z=30)
            s.show(s.word("CORN", WHITE, font=6, shade=DEEP), a + 0.3, a + 1.6, X(scr_x), scr_y, enter="pop",
                   exit="fade", z=30)
        elif left:
            s.show(s.word("POP", BUTTER, font=6, shade=DEEP), a, a + 1.5, W / 2 + 8, 7, enter="pop", exit="fade",
                   z=30)
        else:
            s.show(s.word("CORN", WHITE, font=6, shade=DEEP), a + 0.3, a + 1.6, W / 2, 7, enter="pop",
                   exit="fade", z=30)
    for a, b in BREAKS:
        if right:         # the Christmas movie
            s.pic(art(s, "pine", 2), a, b, X(scr_x), scr_y + 2, fade_in=0.5, fade_out=0.5, z=10)
            for i, t in enumerate(c.beats_in(a, b)):
                x = X(scr_x) + (rnd(t) - 0.5) * (sw - 4) * sx
                s.pic(s.drawn("pc_flake", 1, 1, lambda d, im: d.point((0, 0), fill=(255, 255, 255, 255))),
                      t, t + 1.5, x, scr_y - 7, to=(x, scr_y + 7), z=11)
        if not right:
            s.wash(a, b, (40, 18, 0), z=1, fade_in=0.5, fade_out=0.5)
    for a, b in BUILDS:
        beats = c.beats_in(a, b)
        last = [t for t in beats if t > b - 2 * 4 * 60 / BPM]
        for t in beats + [u + 60 / BPM / 2 for u in last]:
            s.ring(t, X(cart_x), H - 14, (BUTTER, RED)[int(t * 2) % 2], r=16 * sx, width=1, dur=0.4)
    # intro words
    t = (c.bars_in(DROPS[0][0] - 2.2, DROPS[0][0]) or [DROPS[0][0] - 1.9])[0]
    if both:
        s.show(s.word("POP", BUTTER, font=6, shade=DEEP), t, DROPS[0][0], X(cart_x), H / 2 - 4, enter="pop",
               exit="fade", exit_s=0.15, z=30)
        s.show(s.word("CORN", WHITE, font=6, shade=DEEP), t + 60 / BPM, DROPS[0][0], X(scr_x), H / 2 - 4,
               enter="pop", exit="fade", exit_s=0.15, z=30)
    else:
        s.show(s.word("POP" if left else "CORN", BUTTER if left else WHITE, font=6, shade=DEEP), t, DROPS[0][0],
               W / 2, H / 2, enter="pop", exit="fade", exit_s=0.15, z=30)
    # outro: garland + MERRY / XMAS
    a = OUTRO[0]
    for i, y in enumerate((7, 16)):
        g = garland(s, W, 8, 5, phase=i + (0 if left else 1))
        s.pic(g, a + i * 1.8, end, W / 2, y, fade_in=0.5, fade_out=1.5, z=20)
    if both:     # MERRY then XMAS under it (side by side does not fit)
        s.show(s.word("MERRY", RED, font=6, shade=GOLD), a + 4, end, W / 2, H - 15, enter="pop", exit="fade",
               exit_s=1.5, z=30)
        s.show(s.word("XMAS", GREEN, font=6, shade=WHITE), a + 5, end, W / 2, H - 6, enter="pop", exit="fade",
               exit_s=1.5, z=30)
    else:
        s.show(s.word("MERRY" if left else "XMAS", RED if left else GREEN, font=6, shade=GOLD if left else WHITE),
               a + 4, end, W / 2, H - 6, enter="pop", exit="fade", exit_s=1.5, z=30)
    s.twinkle(a, end, (RED, GREEN, GOLD, CREAM), count=8, z=4)
    s.windows = [(0.0, end)]

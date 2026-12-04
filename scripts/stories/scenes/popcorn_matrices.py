"""Teknova 'Popcorn 2k18' - Matrix - 2R and Matrix - 1L (48x32 each; one file, the story picks by model).

    python matrix_scenes.py stories/scenes/popcorn_matrices.py SEQ --model "Matrix - 2R" --size 48x32 --out SEQ
    python matrix_scenes.py stories/scenes/popcorn_matrices.py SEQ --model "Matrix - 1L" --size 48x32 --out SEQ

2R - the air popper and the bowl: a red popper on the left shoots popcorn out of its chute in arcs into a bowl on the
  right on every note in the drops; the bowl's heap rises; the breaks string a popcorn garland across the room one
  piece per beat; the builds rattle the popper; the outro is a little Christmas tree hung with the garland, a star.
1L - the microwave: in the calm parts its clock blinks 00 and the window is dark; through each build the window
  glows hotter, the bag puffs up, kernels pop inside and the display counts down, then it POPS into a giant piece on
  the drop; the piece bounces on the beats with POP / CORN flashing; the outro: the microwave in a Santa hat.
  (User: the old big yellow kernel "doesnt look good" - replaced.)
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from popcorn_common import (BREAKS, BUILDS, BUTTER, DEEP, DROPS, FLAME, GOLD, GREEN, INTRO, NIGHT, OUTRO,  # noqa: E402
                            RED, WHITE, art, garland, piece, popfly, pops, rnd)


def model_arg():
    return sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else ""


PREFIX = "popcorn_" + "".join(ch for ch in model_arg().lower() if ch.isalnum())
W, H, CX = 48, 32, 24


def popper(s):
    c = s.cues
    end = c.duration - 0.2
    s.wash(0, end, NIGHT, z=0)

    def draw_popper(d, im):
        d.rectangle([2, 6, 11, 17], fill=(210, 20, 25, 255))            # body
        d.rectangle([0, 17, 13, 18], fill=(60, 60, 70, 255))            # base
        d.rectangle([4, 2, 9, 5], fill=(255, 230, 150, 255))            # clear dome
        d.polygon([(9, 3), (15, 0), (15, 3), (10, 5)], fill=(210, 20, 25, 255))   # chute
        d.point((6, 11), fill=(255, 200, 40, 255))
    pop_key = s.drawn("pc_popper", 16, 19, draw_popper)
    px, py = 8, H - 10
    rattle = [t for a, b in BUILDS for t in c.beats_in(a, b)]
    s.show(pop_key, 0.4, OUTRO[0], px, py, enter="fade", enter_s=1.0, exit="fade", exit_s=0.5, hits=rattle, amp=1,
           z=10)

    def draw_bowl(d, im):
        d.chord([0, -8, 17, 9], 0, 180, fill=(40, 120, 200, 255))
        d.line([(0, 0), (17, 0)], fill=(120, 190, 255, 255))
    bowl = s.drawn("pc_bowl", 18, 9, draw_bowl)
    bx, byy = 38, H - 5
    s.pic(bowl, 0.4, OUTRO[0], bx, byy, fade_in=1.0, fade_out=0.5, z=12)
    for a, b in DROPS:
        notes = sorted(set(pops(s, a, b)) | set(c.beats_in(a + 0.2, b)))
        for n, t in enumerate(notes):
            x1 = bx + (rnd(t) - 0.5) * 12
            s.glide(piece(s, n), [(t, px + 7, py - 9), (t + 0.4, (px + x1) / 2 + 3, 2), (t + 0.8, x1, byy - 5)],
                    z=24)
        steps = c.bars_in(a, b)[::3]
        for i, t in enumerate(steps):
            lvl = min(7, 1 + i)
            heap = s.drawn(f"pc_bowlheap{lvl}", 16, lvl, lambda d, im, lvl=lvl: [
                d.point((x, y), fill=((255, 250, 230) if (x * 7 + y * 3) % 5 else (255, 200, 40)) + (255,))
                for x in range(16) for y in range(lvl) if (abs(x - 7.5) < 8 - y * 0.8)])
            nxt = steps[i + 1] if i + 1 < len(steps) else b
            s.pic(heap, t, nxt, bx, byy - 4 - lvl / 2, z=11)
    for j, (a, b) in enumerate(BREAKS):
        y = 6 + j * 5
        s.pic(s.drawn("pc_room_thread", W, 1, lambda d, im: d.line([(0, 0), (W - 1, 0)], fill=(90, 90, 100, 255))),
              a, b, CX, y, fade_in=0.3, fade_out=0.3, z=8)
        for i, t in enumerate(c.beats_in(a, b)):
            x = 2 + (i * 3) % (W - 4)
            key = art(s, "cranberry") if i % 3 == 2 else piece(s, i)
            s.glide(key, [(t - 0.3, x, -3), (t, x, y)], z=20)
            s.pic(key, t, b, x, y, fade_out=0.3, z=20)
    a = OUTRO[0]
    s.show(art(s, "pine", 3), a, end, CX, H - 12, enter="bottom", exit="fade", exit_s=1.5, z=14)
    for i, y in enumerate((H - 25, H - 18, H - 11)):
        s.pic(garland(s, 8 + i * 6, 4, 2, phase=i), a + 1 + i, end, CX, y, fade_in=0.4, fade_out=1.5, z=16)
    s.show(art(s, "star"), a + 0.5, end, CX, 3, enter="top", exit="fade", exit_s=1.5, z=17)
    s.twinkle(a, end, (RED, GREEN, GOLD, WHITE), count=10, z=4)
    s.windows = [(0.0, end)]


DIGITS = {"0": "111101101101111", "1": "010110010010111", "2": "111001111100111", "3": "111001111001111",
          "4": "101101111001001", "5": "111100111001111", "6": "111100111101111", "7": "111001001001001",
          "8": "111101111101111", "9": "111101111001111"}


def microwave(s, stage, glow, num, hat=False):
    """The microwave (34x22): grey body, a window with the bag inside (stage 0..4 = how puffed up it is), glow
    0..3 (dark / amber / orange / red-hot light in the window), num = the 2-digit display ('' = blank)."""
    w, h = 34, 22

    def draw(d, im):
        d.rectangle([0, 0, w - 1, h - 3], fill=(150, 152, 165, 255))
        d.rectangle([0, 0, w - 1, h - 3], outline=(90, 92, 105, 255))
        win = ((18, 18, 30), (90, 55, 10), (170, 90, 10), (200, 40, 10))[glow]
        d.rectangle([2, 2, 22, h - 5], fill=win + (255,))
        d.rectangle([2, 2, 22, h - 5], outline=(60, 60, 70, 255))
        d.line([23, 4, 23, h - 7], fill=(220, 220, 230, 255))              # door handle
        bw, bh = 8 + 2 * stage, 5 + stage                                   # the bag puffs up
        bx, by = 12 - bw // 2, h - 6 - bh
        d.rectangle([bx, by, bx + bw - 1, by + bh - 1], fill=(250, 240, 215, 255))
        d.rectangle([bx, by + bh // 2, bx + bw - 1, by + bh // 2], fill=(210, 20, 25, 255))
        if stage >= 3:                                                      # puffed corners
            d.point((bx, by), fill=win + (255,))
            d.point((bx + bw - 1, by), fill=win + (255,))
        d.rectangle([25, 2, 31, 8], fill=(10, 10, 12, 255))                 # display
        for i, ch in enumerate(num[-2:]):
            bits = DIGITS[ch]
            for k, bit in enumerate(bits):
                if bit == "1":
                    d.point((25 + i * 4 + k % 3, 3 + k // 3), fill=(60, 255, 90, 255))
        for y in (11, 14):                                                  # buttons
            d.rectangle([26, y, 27, y + 1], fill=(70, 72, 85, 255))
            d.rectangle([29, y, 30, y + 1], fill=(70, 72, 85, 255))
        d.rectangle([2, h - 2, 4, h - 1], fill=(60, 60, 70, 255))           # feet
        d.rectangle([w - 5, h - 2, w - 3, h - 1], fill=(60, 60, 70, 255))
    return s.drawn(f"pc_mw{stage}{glow}{num or 'x'}", w, h, draw)


def kernel(s):
    """1L: the microwave popping a bag (user: the old yellow kernel picture did not read)."""
    c = s.cues
    end = c.duration - 0.2
    s.wash(0, end, NIGHT, z=0)
    big_pop = art(s, "bigpop", 3)
    cy = H / 2 + 2
    for a, b in [INTRO] + list(BREAKS):          # calm: window dark, the clock blinks 00 on the bars
        bars = [max(a, 0.5)] + c.bars_in(a + 0.3, b)
        for i, t in enumerate(bars):
            t1 = bars[i + 1] if i + 1 < len(bars) else b
            s.show(microwave(s, 0, 0, "00" if i % 2 == 0 else ""), t, t1, CX, cy,
                   enter="fade" if i == 0 else None, enter_s=0.6, exit=None, z=20)
    for a, b in BUILDS:                          # heating: the window glows hotter, the bag puffs, the count runs down
        bars = c.bars_in(a, b) or [a]
        if bars[0] > a + 0.05:
            bars = [a] + bars
        for i, t in enumerate(bars):
            t1 = bars[i + 1] if i + 1 < len(bars) else b
            f = i / max(1, len(bars) - 1)
            left = max(0, int(round(b - t)))
            s.show(microwave(s, min(4, int(f * 5)), 1 + min(2, int(f * 3)), f"{min(99, left):02d}"), t, t1, CX,
                   cy, enter=None, exit=None, hits=c.beats_in(t + 0.05, t1 - 0.05) if f > 0.5 else [], amp=1, z=20)
            if f > 0.4:
                col = (BUTTER, FLAME, RED)[min(2, int(f * 3))]
                s.ring(t, CX - 5, cy, col, r=12 + 10 * f, width=1 + int(f * 2), dur=0.5)
        for t in pops(s, a, b):                  # kernels pop inside the bag's window
            popfly(s, t, CX - 5 + (rnd(t, 7) - 0.5) * 10, cy + 4, up=5, spread=5, z=24, dur=0.5)
    for j, (a, b) in enumerate(DROPS):
        s.wash(a, a + 0.3, WHITE, z=5, fade_out=0.25)
        for i in range(8):
            s.ring(a + i * 0.05, CX, cy, (BUTTER, WHITE)[i % 2], r=30, width=2, dur=0.5)
        s.show(big_pop, a, b, CX, cy, enter="pop", enter_s=0.2, exit="shrink", exit_s=0.3,
               hits=c.beats_in(a + 0.4, b - 0.4), amp=2, z=20)
        for k, t in enumerate(c.bars_in(a, b)[::2]):
            w, col = (("POP", BUTTER), ("CORN", WHITE))[k % 2]
            s.show(s.word(w, col, font=6, shade=DEEP), t, t + 1.0, CX, 5 if k % 2 == 0 else H - 5, enter="pop",
                   enter_s=0.1, exit="fade", exit_s=0.2, z=30)
    a = OUTRO[0]                                 # outro: the microwave in a Santa hat, the bag done, 00
    s.show(microwave(s, 4, 1, "00"), a, end, CX, cy + 3, enter="fade", exit="fade", exit_s=1.5, z=20)
    s.show(art(s, "santa", 2), a + 0.5, end, CX - 6, cy - 10, enter="top", exit="fade", exit_s=1.5, z=21)
    s.twinkle(a, end, (RED, GREEN, GOLD), count=8, z=4)
    s.windows = [(0.0, end)]


def build(s):
    if "1L" in model_arg():
        kernel(s)
    else:
        popper(s)

"""'You Spin Me Round x Big and Chunky' - the two garage matrices (Matrix Garage Left + Right, 48x27, Custom models).

    python matrix_scenes.py stories/scenes/spin_garage.py SEQ --model "Matrix Garage Left"  --size 48x27 --out SEQ
    python matrix_scenes.py stories/scenes/spin_garage.py SEQ --model "Matrix Garage Right" --size 48x27 --out SEQ

No video (the song's video is a still), so the garage doors get a story (user). Each door is its own story on one
virtual 96-wide stage (left 0-47, right 48-95), so things cross straight from one door to the other:
  'I want your love'   the savanna sunset across both doors; WANT on the left door, LOVE on the right on the words
  spin chorus          two giant records, one per door, spinning; SPIN / ROUND across both doors
  the verse            the animal parade walks across both doors (giraffe, zebra, lion, hippo), one per bar
  chunky chant         BIG on the left / CHUNKY on the right, swapping colours on the beats; splashes
  'say my name'        the plane flies across both doors trailing SAY MY NAME
  end                  MERRY on the left, XMAS on the right, twinkle
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from spin_common import (CYAN, DEEP, GOLD, GREEN, NIGHT, PINK, PURPLE, RED, WHITE, art, record,  # noqa: E402
                         times)

DOOR = 48


def model_arg():
    return sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else ""


SIDE = "right" if "Right" in model_arg() else "left"
PREFIX = f"spin_garage_{SIDE}"


def build(s):
    c = s.cues
    end = c.duration - 0.2
    W, H = s.W, s.H
    off = 0 if SIDE == "left" else DOOR
    left = SIDE == "left"

    def X(gx):
        return gx - off

    def glide(key, pts, z=20):
        s.glide(key, [(t, X(x), y) for t, x, y in pts], z=z)

    def mine(text_l, text_r):
        return text_l if left else text_r

    s.wash(0, end, NIGHT, z=0, fade_in=2, fade_out=2)

    def draw_sky(d, im):
        for y in range(H):
            f = y / (H - 1)
            top, bot = (90, 10, 40), (255, 120, 20)
            d.line([(0, y), (W - 1, y)], fill=tuple(int(top[i] + (bot[i] - top[i]) * f) for i in range(3)) + (255,))
    # 1 sunset; the sun sits across the gap (half on each door)
    a, b = 0.4, 30.0
    s.pic(s.drawn("gsky", W, H, draw_sky), a, b, W / 2, H / 2, fade_in=1.5, fade_out=0.4, z=1)
    s.pic(art(s, "sun", 3), a, b, X(48), H - 6, fade_in=2.0, z=3)
    for gx in (6, 20, 76, 90):
        s.pic(art(s, "pine", 2), a, b, X(gx), H - 7, fade_in=1.0, z=8)
    for t in times(s, "want", a, b):
        if left:
            s.show(s.word("WANT", GOLD, font=6, shade=DEEP), t, t + 0.8, W / 2, 6, enter="pop", enter_s=0.1,
                   exit="fade", exit_s=0.15, z=30)
    for t in times(s, "love", a, b):
        if not left:
            s.show(s.word("LOVE", RED, font=6, shade=DEEP), t, t + 0.8, W / 2, 6, enter="pop", enter_s=0.1,
                   exit="fade", exit_s=0.15, z=30)
        glide(art(s, "heart"), [(t, 40, H - 6), (t + 1.2, 56, 2)], z=24)
    # 2 two giant records
    a, b = 30.0, 37.0
    beats = [a] + c.beats_in(a + 0.1, b - 0.1) + [b]
    for i, (p, q) in enumerate(zip(beats, beats[1:])):
        s.pic(record(s, i if left else i + 2, 2), p, q, W / 2, H / 2, z=14)
    for t in times(s, "spin", a, b):
        s.show(s.word(mine("SPIN", "ME"), CYAN, font=6, shade=(0, 60, 90)), t, t + 1.2, W / 2, H - 4,
               enter="bottom", z=30)
    for n, t in enumerate(times(s, "round", a, b)):
        s.ring(t, W / 2, H / 2, (PINK, CYAN, GOLD)[n % 3], r=24, width=2, dur=0.45)
    # 3 the parade across both doors
    a, b = 37.0, 71.9
    s.pic(s.drawn("gground", W, 2, lambda d, im: d.rectangle([0, 0, W - 1, 1], fill=(120, 90, 30, 255))),
          a, b, W / 2, H - 1, fade_in=0.4, fade_out=0.4, z=6)
    parade = ["giraffe", "zebra", "lion", "hippo"]
    for k, t in enumerate(c.bars_in(a, b - 7.0)):
        key = art(s, parade[k % 4])
        h = s.size(key)[1]
        glide(key, [(t, -10, H - 2 - h / 2), (t + 7.0, 106, H - 2 - h / 2)], z=18)
    for t in times(s, "shark", a, b):
        glide(art(s, "fin", 2), [(t, 106, H - 5), (t + 2.0, -10, H - 5)], z=22)
    # 4 BIG / CHUNKY
    a, b = 71.9, 99.3
    bt = [a] + c.beats_in(a + 0.1, b - 0.1) + [b]
    cols = (PURPLE, GOLD, PINK, CYAN)
    for i, (p, q) in enumerate(zip(bt, bt[1:])):
        col = cols[(i + (0 if left else 2)) % 4]
        s.pic(s.word(mine("BIG", "CHUNKY"), col, font=6, shade=DEEP), p, q, W / 2, H / 2 - 3, z=26)
    for n, t in enumerate(times(s, "chunky", a, b) + times(s, "plumpy", a, b)):
        if (n % 2 == 0) == left:
            s.show(art(s, "splash", 2), t, t + 0.35, W / 2 + (-10, 10)[n % 4 // 2], H - 4, enter="bottom",
                   enter_s=0.08, exit="fade", exit_s=0.1, z=18)
    # 5 the plane across both doors
    a, b = 99.3, end - 6
    for k, t in enumerate(times(s, "say", a, b - 7.5)[::4]):
        pts = [(t, 110, 6), (t + 7.0, -60, 6)]
        glide(art(s, "plane"), pts, z=20)
        glide(s.word("SAY MY NAME", (GOLD, RED, WHITE)[k % 3], font=6, shade=DEEP),
              [(tt, x + 42, 7) for tt, x, _ in pts], z=20)
    s.twinkle(a, b, (WHITE, CYAN), count=4, z=2)
    # 6 MERRY / XMAS
    a = end - 6
    s.show(s.word(mine("MERRY", "XMAS"), (RED if left else GREEN), font=6, shade=(GOLD if left else WHITE)), a, end,
           W / 2, H / 2, enter="pop", exit="fade", exit_s=1.2, z=30)
    s.twinkle(a, end, (RED, GREEN, GOLD, WHITE), count=14, z=4)
    s.windows = [(0.0, end)]

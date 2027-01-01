"""KISS 'Rock And Roll All Nite' - Matrix - 2R (48x32): the crowd at the Christmas rock show. A row of heads at the
bottom; lighters sway in the verses, the disco-ball sparkle in the pre-choruses, hands jump up on the beats in the
choruses with confetti, a neon ROCK sign flashes on each title hook, fireworks on 'party'; the outro waves Santa hats
and a gold star rises.
Matrix - 1L (48x32, the singing face): the intro only (he sings from 13.7 s) - amps and lightning.

    python matrix_scenes.py stories/scenes/kiss_matrices.py SEQ --model "Matrix - 2R" --size 48x32 --overlay --out SEQ
    python matrix_scenes.py stories/scenes/kiss_matrices.py SEQ --model "Matrix - 1L" --size 48x32 --overlay --out SEQ
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kiss_common as C  # noqa: E402
from kiss_common import GOLD, GREEN, ICE, NIGHT, RED, WHITE, art, part, sky, times  # noqa: E402


def model_arg():
    return sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else ""


ONE_L = "1L" in model_arg()
PREFIX = "kiss_1l" if ONE_L else "kiss_2r"


def build(s):
    (intro_1l if ONE_L else crowd)(s)


def intro_1l(s):
    c, W, H = s.cues, s.W, s.H
    a, b = 0.3, 13.4
    s.pic(sky(s, "1lin", NIGHT, (30, 6, 30)), a, b, W / 2, H / 2, fade_in=0.5, fade_out=0.4, z=1)
    amp = art(s, "amp", 2)
    aw, ah = s.size(amp)
    for k, x in enumerate((W * 0.22, W * 0.78)):
        s.show(amp, a + 0.5 + 0.4 * k, b, x, H - ah / 2, enter="bottom", exit="fade", hits=c.bars_in(a + 2, b - 0.5),
               amp=1, z=20)
    bolt = art(s, "bolt", 2)
    for j, t in enumerate(c.bars_in(a + 1.0, b - 0.5)):
        s.pic(bolt, t, t + 0.3, W * (0.4 + 0.2 * (j % 2)), H * 0.35, z=24)
        s.wash(t, t + 0.1, (60, 60, 90), z=2)
    s.windows = [(0.0, b + 0.1)]


def crowd(s):
    c, W, H = s.cues, s.W, s.H
    end = c.duration - 0.2
    BG = {"intro": (NIGHT, (20, 6, 30)), "verse": ((4, 6, 24), (24, 24, 60)), "pre": (NIGHT, (50, 30, 10)),
          "chorus": ((30, 2, 10), (80, 10, 20)), "outro": (NIGHT, (60, 20, 10))}
    for name, (a, b) in C.PARTS:
        a, b = max(a, 0.2), min(b, end)
        top, bot = BG[C.KIND[name]]
        s.pic(sky(s, f"c{C.KIND[name]}", top, bot), a, b, W / 2, H / 2, fade_in=0.4, fade_out=0.4, z=1)

    # the crowd: a row of heads + shoulders along the bottom, bobbing in two halves
    def heads(phase):
        def draw(d, im):
            for k in range(8):
                x = k * 6 + 3
                y = 3 + ((k + phase) % 2)
                d.ellipse([x - 2, y, x + 2, y + 4], fill=(80, 70, 100, 255))
                d.rectangle([x - 3, y + 5, x + 3, 9], fill=(60, 52, 80, 255))
        return s.drawn(f"kiss_heads{phase}", W, 10, draw)
    beats = [0.5] + c.beats_in(0.6, end) + [end]
    for j, (p, q) in enumerate(zip(beats, beats[1:])):
        s.pic(heads(j % 2), p, q, W / 2, H - 5, fade_out=0.8 if q >= end else 0, z=20)

    lighter = art(s, "lighter", 1)
    for name in ("v1", "v2", "pre1", "pre2"):
        a, b = part(name)
        bars = c.bars_in(a, b) + [b]
        for k in range(4):
            x0 = W * (0.15 + 0.23 * k)
            pts = [(a + 0.2 * k, x0, H - 10)]
            for j, t in enumerate(bars[1:]):
                pts.append((t, x0 + (2 if (j + k) % 2 else -2), H - 10))
            s.glide(lighter, pts, z=18)
        if C.KIND[name] == "pre":
            s.twinkle(a, b, (WHITE, ICE, GOLD), count=10, z=6)
        else:
            s.snow(a, b, count=5, speed=8, z=6)

    hand = s.drawn("kiss_hand", 3, 5, lambda d, im: (d.rectangle([0, 0, 2, 1], fill=(240, 205, 180, 255)),
                                                     d.rectangle([1, 2, 1, 4], fill=(240, 205, 180, 255))))
    for name in ("ch1", "ch2", "ch3"):
        a, b = part(name)
        bt = c.beats_in(a, b)
        for j, t in enumerate(bt):
            for k in range(8):
                if (k + j) % 2 == 0:
                    s.pic(hand, t, t + 0.25, k * 6 + 3, H - 12, z=19)
        s.twinkle(a, b, C.COLS[name] + (WHITE,), count=10, z=6)
    # the neon sign on each title hook
    for j, t in enumerate(C.hooks(s)):
        col, shade = [(WHITE, RED), (GOLD, RED), (WHITE, GREEN)][j % 3]
        s.letters("ROCK", t, t + 1.6, W / 2, 9, color=col, shade=shade, font=6, scale=1, enter="pop", exit="fade",
                  hits=c.beats_in(t + 0.3, t + 1.5), motion="alternate", amp=1, z=26)
    for j, t in enumerate(times(s, "party", 40, end)):
        s.burst(t, t + 1.0, [[RED, GOLD, WHITE], [GREEN, WHITE, GOLD]][j % 2], n=8,
                at=(W * (0.25 if j % 2 else 0.75), 8), duration=70, z=12)
    a, b = part("outro")
    hat = art(s, "hat", 1)
    for k in range(4):
        x = W * (0.12 + 0.25 * k)
        s.show(hat, a + 0.3 * k, end, x, H - 11, enter="bottom", exit="fade", exit_s=0.8,
               hits=c.beats_in(a + 1 + 0.2 * k, end - 1)[k % 2::2], amp=2, z=21)
    s.show(art(s, "star", 2), b - 3.0, end, W / 2, 9, enter="bottom", exit="fade", exit_s=0.8, z=24)
    s.windows = [(0.0, c.duration)]

"""KISS 'Rock And Roll All Nite' - the three windows, each its own story.

    python matrix_scenes.py stories/scenes/kiss_windows.py SEQ --model "Window Frame-Upper-1 Matrix" --size 13x27 --out SEQ
    python matrix_scenes.py stories/scenes/kiss_windows.py SEQ --model "Window Frame-Upper-3 Matrix" --size 17x27 --out SEQ
    python matrix_scenes.py stories/scenes/kiss_windows.py SEQ --model "Matrix Seeds" --size 28x41 --out SEQ

  Upper-1  a gold guitar on its stand: it rattles on the bars in the verses, on every beat in the choruses, sparks fly
           on each title 'rock'; a Santa hat drops onto its head for the outro
  Upper-3  the amp: a volume meter climbing a notch per part and pumping on the beats, the knob glows red in the
           choruses; it blows (white flash, smoke) on the last hook
  Seeds    the party room: a Christmas tree with presents, the disco ball comes down in the pre-choruses, balloons
           rise on each 'party', the tree lights up more each chorus
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kiss_common as C  # noqa: E402
from kiss_common import GOLD, GREEN, ICE, NIGHT, RED, WHITE, art, art_big, part, sky, times  # noqa: E402


def model_arg():
    return sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else ""


M = model_arg()
WHICH = "u1" if "Upper-1" in M else ("u3" if "Upper-3" in M else "seeds")
PREFIX = f"kiss_win_{WHICH}"


def build(s):
    c = s.cues
    W, H = s.W, s.H
    X, end = W / 2, c.duration - 0.2
    BG = {"verse": ((4, 6, 24), (24, 24, 60)), "pre": (NIGHT, (50, 30, 10)), "chorus": ((30, 2, 10), (80, 10, 20)),
          "intro": (NIGHT, (20, 6, 30)), "outro": (NIGHT, (60, 20, 10))}
    for name, (a, b) in C.PARTS:
        a, b = max(a, 0.2), min(b, end)
        top, bot = BG[C.KIND[name]]
        s.pic(sky(s, f"w{WHICH}{name}", top, bot), a, b, X, H / 2, fade_in=0.4, fade_out=0.4, z=1)
    hk = C.hooks(s)
    {"u1": guitar_window, "u3": amp_window, "seeds": party_window}[WHICH](s, hk, end)


def guitar_window(s, hk, end):
    c, W, H, X = s.cues, s.W, s.H, s.W / 2
    g = art_big(s, "guitar", 1.4)
    gw, gh = s.size(g)
    stand = s.drawn("kiss_stand", 7, 6, lambda d, im: (d.line([(3, 0), (3, 5)], fill=(120, 120, 135, 255)),
                                                       d.line([(0, 5), (6, 5)], fill=(120, 120, 135, 255))))
    y = H - 6 - gh / 2
    s.pic(stand, 1.0, end, X, H - 3, fade_in=0.5, fade_out=0.6, z=10)
    hits = []
    for name, (a, b) in C.PARTS:
        hits += c.beats_in(a, b) if C.KIND[name] == "chorus" else c.bars_in(a, b)
    s.show(g, 1.0, end, X, y, enter="bottom", exit="fade", exit_s=0.8, hits=hits, amp=1, z=20)
    for t in hk:
        s.burst(t, t + 0.8, [GOLD, WHITE, RED], n=6, at=(X, y), duration=70, z=14)
    a, b = part("outro")
    s.show(art(s, "hat", 1), a + 0.5, end, X - 1, y - gh / 2 + 1, enter="top", exit="fade", exit_s=0.8, z=22)
    s.snow(a, end, count=3, speed=8, z=6)


def amp_window(s, hk, end):
    c, W, H, X = s.cues, s.W, s.H, s.W / 2
    body = s.drawn(f"kiss_ampbox{W}", W - 2, 12, lambda d, im: (
        d.rectangle([0, 0, W - 3, 11], fill=(30, 30, 38, 255), outline=(110, 110, 125, 255)),
        [d.point((x, y), fill=(70, 70, 84, 255)) for x in range(2, W - 4, 2) for y in range(5, 11, 2)]))
    s.pic(body, 0.6, end, X, H - 7, fade_in=0.5, fade_out=0.6, z=10)
    knob = lambda col: s.drawn(f"kiss_knob{col[0]}", 3, 3, lambda d, im: d.ellipse([0, 0, 2, 2], fill=col + (255,)))  # noqa
    # the meter: bars stacked up from the amp top, level per part, pumping on the beats
    top_y = H - 14
    levels = {"intro": 2, "v1": 3, "pre1": 4, "ch1": 6, "v2": 4, "pre2": 5, "ch2": 6, "ch3": 7, "outro": 3}
    seg = s.drawn(f"kiss_seg{W}", W - 6, 1, lambda d, im: d.line([(0, 0), (W - 7, 0)], fill=(255, 255, 255, 255)))
    cols = [GREEN, GREEN, GREEN, GOLD, GOLD, RED, RED, RED]
    segs = {}
    for k, col in enumerate(cols):
        segs[k] = s.drawn(f"kiss_seg{W}_{k}", W - 6, 1, lambda d, im, col=col: d.line(
            [(0, 0), (W - 7, 0)], fill=col + (255,)))
    for name, (a, b) in C.PARTS:
        a, b = max(a, 0.8), min(b, end)
        lv = levels[name]
        chorus = C.KIND[name] == "chorus"
        s.pic(knob(RED if chorus else GOLD), a, b, W - 4, H - 10, z=12)
        bt = c.beats_in(a, b) or [a]
        bt = [a] + [t for t in bt if t > a + 0.05] + [b]
        for j, (p, q) in enumerate(zip(bt, bt[1:])):
            n = lv if j % 2 == 0 else max(1, lv - 2)
            for k in range(n):
                s.pic(segs[k], p, q, X, top_y - 2 * k, z=14)
    _ = seg
    # it blows on the last hook
    t = hk[-1] if hk else end - 10
    s.wash(t + 1.0, t + 1.2, WHITE, z=30)
    for k in range(6):
        puff = s.drawn(f"kiss_puff{k % 2}", 3 + k % 2, 3, lambda d, im: d.ellipse(
            [0, 0, im.width - 1, 2], fill=(110, 110, 120, 255)))
        s.pic(puff, t + 1.2 + 0.25 * k, t + 3.0 + 0.25 * k, X + (k % 3 - 1) * 3, top_y, to=(X + (k % 2) * 2, 2),
              fade_out=0.6, z=24)


def party_window(s, hk, end):
    c, W, H, X = s.cues, s.W, s.H, s.W / 2
    floor_y = H - 2
    fl = s.drawn(f"kiss_pfloor{W}", W, 2, lambda d, im: d.rectangle([0, 0, W - 1, 1], fill=(90, 50, 25, 255)))
    s.pic(fl, 0.5, end, X, H - 1, fade_in=0.5, fade_out=0.6, z=3)
    tw, th = 14, 24
    key, spots = C.xmas_tree(s, tw, th)
    tx = W * 0.32
    s.show(key, 1.0, end, tx, floor_y - th / 2, enter="bottom", exit="fade", exit_s=0.8, z=10)
    x0, y0 = tx - tw / 2, floor_y - th
    # tree lights: more of them light each chorus
    lit = {"intro": 0, "v1": 2, "pre1": 3, "ch1": 6, "v2": 6, "pre2": 8, "ch2": 11, "ch3": 99, "outro": 99}
    ocols = (RED, GOLD, WHITE, ICE, GREEN)
    for name, (a, b) in C.PARTS:
        b = min(b, end)
        for i, (ox, oy) in enumerate(spots[:lit[name]]):
            col = ocols[i % len(ocols)]
            dot = s.drawn(f"kiss_pdot_{col[0]}{col[1]}", 1, 1, lambda d, im, col=col: d.point((0, 0), fill=col + (255,)))
            bt = c.bars_in(a, b) if C.KIND[name] != "chorus" else c.beats_in(a, b)
            bt = [a] + [t for t in bt if t > a + 0.05] + [b]
            for j, (p, q) in enumerate(zip(bt, bt[1:])):
                if (j + i) % 3 != 0:
                    s.pic(dot, p, q, x0 + ox + 0.5, y0 + oy + 0.5, z=11)
    for k, nm in enumerate(("present", "present2")):
        pr = art(s, nm, 1)
        pw, ph = s.size(pr)
        s.show(pr, 2.0 + 0.5 * k, end, W * (0.72 if k == 0 else 0.78), floor_y - ph / 2 - k * ph, enter="top",
               exit="fade", exit_s=0.8, z=12 + k)
    # pre-choruses: the disco ball comes down and turns, sparkles on the walls
    for name in ("pre1", "pre2"):
        a, b = part(name)
        d = 9
        dy = H * 0.2
        s.pic(C.disco(s, d, 0), a + 0.2, a + 0.9, W * 0.62, -d / 2, to=(W * 0.62, dy), z=20)
        C.spinner(s, lambda j: C.disco(s, d, j), a + 0.9, b + 0.6, W * 0.62, dy, step=0.12, steps=8,
                  fade_out=0.4, z=20)
        s.twinkle(a + 0.9, b + 0.6, (WHITE, ICE, GOLD), count=8, z=6)
    # balloons rise on each 'party'
    bcols = (RED, GREEN, GOLD, ICE, WHITE)
    for j, t in enumerate(times(s, "party")):
        for k in range(2):
            col = bcols[(j * 2 + k) % len(bcols)]
            bal = s.drawn(f"kiss_bal_{col[0]}{col[1]}", 5, 9, lambda d, im, col=col: (
                d.ellipse([0, 0, 4, 5], fill=col + (255,)), d.line([(2, 6), (2, 8)], fill=(200, 200, 210, 255))))
            x = W * (0.55 + 0.25 * k) + (j % 3 - 1) * 2
            s.pic(bal, t + 0.2 * k, t + 2.6 + 0.2 * k, x, H + 5, to=(x + (1 if k else -1) * 3, -6), z=22)
    # the title hooks: a gold star flashes on the treetop
    star = art(s, "star", 1)
    for t in hk:
        s.show(star, t, t + 1.2, tx, y0 + 1, enter="pop", exit="fade", z=24)
    a, b = part("outro")
    s.show(star, a + 0.5, end, tx, y0 + 1, enter="pop", exit="fade", exit_s=0.8,
           hits=c.beats_in(a + 1, end - 1), amp=1, z=24)

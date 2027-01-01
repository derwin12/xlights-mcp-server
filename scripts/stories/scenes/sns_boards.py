"""Silent Night Shift - the smaller matrices, each with its own piece of the night shift (the story is picked by --model).

    python matrix_scenes.py stories/scenes/sns_boards.py SEQ --model "Matrix - 2R" --size 48x32 --out SEQ
    python matrix_scenes.py stories/scenes/sns_boards.py SEQ --model "Matrix - 1L" --size 48x32 --overlay --out SEQ
    ... "Window Frame-Upper-1 Matrix" 13x27 / "Window Frame-Upper-3 Matrix" 17x27 / "Matrix Seeds" 28x41
    ... "Matrix - ColL,Matrix - ColR" --layout LAYOUT / "Matrix-mini-left,Matrix-mini-right"

  2R       the workshop's job board: each carol's job (name + its picture, hopping on the beats) pinned up; in the drops
           a GIFTS counter climbs one per bar, with the conveyor on the garage doors
  1L       the singing face; where nobody sings (>= 3 s) the elves' break room: a snowman, cocoa, a train, a drum
  Upper-1  a lantern in the window; snow piles up on the sill all song, the flame flickers on the bars
  Upper-3  the moon crosses the sky over one house whose window goes dark at silent night and lights again
  Seeds    a living room: the tree gets one more ornament row per carol, presents gather, Santa pops by on the housetop
  columns  the carol's word, one letter on top of the other, left and right answering
  minis    a toy train crossing both, snowmen bowing, the gnome-size elves tossing a present over the wall in the drops
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sns_common as C  # noqa: E402
from sns_common import (COLS, EMBER, GOLD, HOLLY, LAMP, LILAC, MAG, P, PARTS, RASP, SNOW, TEAL, ULTRA, WHITE,  # noqa: E402
                        art, fit, times, word)

MODEL = sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else ""
PREFIX = "sns_" + "".join(ch for ch in MODEL.split(",")[0].lower() if ch.isalnum())[:22]
JOBS = {"jing": ("SLEIGH", "BELLS", "j5:bells"), "deck": ("DECK", "HALLS", "j5:holly"), "joy": ("JOY", "", "j5:star"),
        "rest": ("COMFORT", "& JOY", "j5:candle"), "silent": ("SILENT", "NIGHT", "j5:moon"),
        "hark": ("HARK", "", "trumpet"), "twelve": ("DAY", "FIVE", "ring"), "ho": ("HO HO", "HO", "j5:santahat"),
        "jolly": ("JOLLY", "ST NICK", "j5:stocking"), "star": ("STAR OF", "WONDER", "j5:star"),
        "silent2": ("ALL IS", "CALM", "j5:lantern"), "auld": ("AULD", "SYNE", "j5:cocoa"),
        "wenc": ("GOOD", "KING", "king"), "angels": ("ANGELS", "", "angel"), "deck2": ("FA LA", "LA LA", "j5:wreath"),
        "jing2": ("JINGLE", "WAY", "j5:bell"), "merry": ("MERRY", "XMAS", "j5:tree")}


def steps(c, a, b, every=1):
    ts = [a] + c.beats_in(a + 0.1, b - 0.05)[::every] + [b]
    return list(zip(ts, ts[1:]))


def job_board(s):
    c = s.cues
    W, H = s.W, s.H
    count = 0
    frame = s.drawn("sns_board", W, H, lambda d, im: (d.rectangle([0, 0, W - 1, H - 1], fill=(20, 12, 60, 255)),
                                                      d.rectangle([0, 0, W - 1, H - 1], outline=(150, 96, 50, 255)),
                                                      d.rectangle([1, 1, W - 2, H - 2], outline=(100, 60, 34, 255))))
    s.pic(frame, 0.2, C.END, W / 2, H / 2, fade_in=0.6, fade_out=1.5, z=1)
    for nm, (a, b) in PARTS:
        a, b = max(a, 0.3), min(b, C.END)
        ca, cb = COLS[nm]
        if nm.startswith("drop") or nm == "outro":
            b2 = min(b, 436.0)                           # GIFTS made so far: one per bar, like the garage conveyor
            gk = [fit(s, g, 17, 15, fmax=2) for g in ("j5:gift", "j5:gift2", "j5:gift3")]
            pts = [t for t in c.bars_in(a, b2 - 0.8) if t > a + 0.4]
            s.show(word(s, "GIFTS", LAMP, RASP), a, b2, W / 2, H - 7, enter="bottom", exit="fade", z=22)
            for k, (p, q) in enumerate(zip([a] + pts, pts + [b2])):
                count += 1
                s.show(word(s, str(count), WHITE, (RASP, MAG, TEAL)[k % 3], 2), p, q, 33, 13, enter="pop", enter_s=0.15, z=20)
                g = gk[(count - 1) % 3]
                s.show(g, p, q, 11, 13, enter="top", enter_s=0.2, hits=c.beats_in(p + 0.4, q - 0.1), amp=2, z=20)
            s.twinkle(a, b2, (ca, cb), count=4, z=2)
            if nm == "outro":
                s.show(word(s, "SHIFT", LAMP, ULTRA, 1), b2, b, W / 2, 11, enter="pop", exit="fade", exit_s=1.5, z=30)
                s.show(word(s, "OVER", LAMP, ULTRA, 1), b2 + 0.4, b, W / 2, 21, enter="pop", exit="fade", exit_s=1.5, z=30)
            continue
        t1, t2, pic = JOBS[nm]
        long_ = max(len(t1), len(t2)) > 5
        key = fit(s, pic, 15, 13 if long_ else 22, fmax=2.0)
        s.wash(a, b, tuple(int(v * 0.16) for v in ca), z=0)
        if long_:                                            # the name in two lines, the picture below
            tx, y1, y2, px, py = W / 2, 6, 13, W / 2, 24
        else:
            tx, y1, y2, px, py = 31, 11, 20, 11, 16
        s.show(word(s, t1, WHITE, ca), a + 0.05, b, tx, y1 if t2 else (y1 + y2) / 2, enter="right", exit="left", z=30)
        if t2:
            s.show(word(s, t2, cb if cb != ULTRA else LILAC, ULTRA if cb != ULTRA else MAG), a + 0.3, b, tx, y2, enter="left", exit="right", z=30)
        s.show(key, a + 0.2, b, px, py, enter="bottom", exit="fade", hits=c.beats_in(a + 0.8, b - 0.3)[::2], amp=2, z=20)
        s.twinkle(a, b, (ca, cb), count=4, z=2)
    s.windows = [(0.0, c.duration)]


def sung_gaps(c, min_gap=3.0):
    ts = sorted((t, max(e or 0, t + 0.2)) for _, t, e in c.words)
    out, last = [], 0.1
    for a, b in ts + [(C.END, C.END)]:
        if a - last >= min_gap:
            out.append((last + 0.3, a - 0.3))
        last = max(last, b)
    return out


def break_room(s):
    c = s.cues
    W, H = s.W, s.H
    k = 0
    for a, b in sung_gaps(c):
        # long gaps change picture every 4 bars
        cuts = [a] + [t for t in c.bars_in(a + 5, b - 5)[::4]] + [b]
        for p, q in zip(cuts, cuts[1:]):
            s.pic(C.night_sky(s, W, H, 20 + k, bot=((90, 10, 60), (0, 70, 70), (40, 10, 110), (80, 40, 20))[k % 4], stars=10),
                  p, q, W / 2, H / 2, fade_in=0.3, fade_out=0.3, z=2)
            bt = c.beats_in(p + 0.5, q - 0.3)
            kind = k % 6
            if kind == 0:
                for j, fx in enumerate((0.22, 0.5, 0.78)):
                    key = fit(s, "j5:snowman", 14, 22)
                    s.show(key, p + 0.1 * j, q, W * fx, H - s.size(key)[1] / 2 - 1, enter="bottom", exit="fade", hits=bt[j::3], amp=3, z=10)
            elif kind == 1:
                tr = art(s, "j5:train", 1.6)
                tw, th = s.size(tr)
                n = max(1, round((q - p) / 4.4))
                for j in range(n):
                    u, v = p + (q - p) * j / n, p + (q - p) * (j + 1) / n
                    s.pic(tr, u, v, -tw / 2, H - th / 2 - 4, to=(W + tw / 2, H - th / 2 - 4), z=10)
                s.sweep(p, p + 0.4, (110, 120, 170), "left", band=(0.0, 0.1), z=8)
                s.pic(s.drawn("sns_rail", W, 2, lambda d, im: d.rectangle([0, 0, W, 1], fill=(130, 140, 190, 255))), p, q, W / 2, H - 3, z=8)
            elif kind == 2:
                for i, (u, v) in enumerate(steps(c, p, q)):
                    key = art(s, ("elf_up", "elf_l", "elf_up", "elf_l")[i % 4], 1.8, flip=i % 4 == 3)
                    s.pic(key, u, v, W / 2, H - s.size(key)[1] / 2 - (2 if i % 2 else 0), z=10)
                    if i % 4 == 0:
                        s.ring(u, W / 2, H / 2, (RASP, LAMP, LILAC)[i // 4 % 3], r=26, width=2, dur=0.8, z=6)
            elif kind == 3:
                key = fit(s, "j5:drum", 20, 18, fmax=2)
                s.show(key, p, q, W / 2, H * 0.62, enter="pop", exit="fade", hits=bt, amp=3, z=10)
                nt = art(s, "j5:note", 1.2)
                for i, t in enumerate(bt[::2]):
                    s.pic(nt, t, t + 1.0, W / 2 + (-14, 14)[i % 2], H * 0.6, to=(W / 2 + (-20, 20)[i % 2], 3), fade_out=0.3, z=12)
            elif kind == 4:
                cols = ("j5:bauble", "j5:baubleB")
                for j, fx in enumerate((0.14, 0.38, 0.62, 0.86)):
                    key = fit(s, cols[j % 2], 11, 14, fmax=1.4)
                    s.show(key, p + 0.08 * j, q, W * fx, 9 + (j % 2) * 7, enter="top", exit="fade", hits=bt[j::4], amp=4, z=10)
                s.snow(p, q, count=5, z=4)
            else:
                key = fit(s, "j5:gingerhouse", 24, 22, fmax=2)
                s.show(key, p, q, W * 0.36, H - s.size(key)[1] / 2 - 1, enter="bottom", exit="fade", z=10)
                g = fit(s, "j5:ginger", 14, 20)
                s.show(g, p + 0.4, q, W * 0.8, H - s.size(g)[1] / 2 - 1, enter="right", exit="fade", hits=bt[::2], amp=4, z=12)
                s.snow(p, q, count=5, z=4)
            k += 1
    s.windows = sung_gaps(c)


def lantern(s):
    c = s.cues
    W, H = s.W, s.H
    s.pic(C.night_sky(s, W, H, 31, bot=(30, 14, 90)), 0.2, C.END, W / 2, H / 2, fade_in=1, fade_out=2, z=1)
    s.snow(0.2, C.END, count=3, speed=4, z=3)
    marks = [0.3] + c.bars_in(1, C.END - 1)[::2] + [C.END]
    n = len(marks) - 1
    for k, (p, q) in enumerate(zip(marks, marks[1:])):
        warm = (GOLD, (255, 225, 120), EMBER)[k % 3]

        def lamp(d, im, warm=warm):
            d.rectangle([4, 0, 6, 1], fill=(180, 190, 220, 255))
            d.polygon([(1, 4), (5, 2), (9, 4)], fill=(180, 190, 220, 255))
            d.rectangle([1, 5, 9, 13], outline=(180, 190, 220, 255), fill=(96, 50, 30, 255))
            d.ellipse([3, 7, 7, 12], fill=warm + (255,))
            d.point((5, 8), fill=WHITE + (255,))
            d.rectangle([0, 14, 10, 15], fill=(180, 190, 220, 255))
        sn = 2 + round(7 * k / max(1, n - 1))

        def sill(d, im, sn=sn):
            for x in range(W):
                d.line([(x, 9 - sn + (abs(x - W // 2) // 4)), (x, 10)], fill=SNOW + (255,))
        key = s.drawn(f"sns_lamp{k % 3}", 11, 16, lamp)
        sl = s.drawn(f"sns_sill{sn}", W, 10, sill)
        sh = s.size(sl)[1]
        fo = 2 if k == n - 1 else 0
        s.pic(key, p, q, W / 2, H - 4 - 8, fade_out=fo, z=10)
        s.pic(sl, p, q, W / 2, H - sh / 2, fade_out=fo, z=12)
    for nm in ("silent", "silent2", "star"):
        a, b = P[nm]
        s.show(art(s, "j5:moon" if nm != "star" else "j5:star", 0.6), a, b, W / 2, 5, enter="fade", enter_s=1, exit="fade", exit_s=1, z=6)
    s.windows = [(0.0, c.duration)]


def house_window(s):
    c = s.cues
    W, H = s.W, s.H
    s.pic(C.night_sky(s, W, H, 41, bot=(10, 30, 96)), 0.2, C.END, W / 2, H / 2, fade_in=1, fade_out=2, z=1)

    def house(lit, smoke):
        def draw(d, im):
            d.rectangle([2, 9, 14, 18], fill=(130, 46, 66, 255))
            for i in range(8):
                d.line([(0 + i, 9 - i), (16 - i, 9 - i)], fill=SNOW + (255,))
            d.rectangle([11, 0, 13, 4], fill=(176, 80, 66, 255))
            d.rectangle([4, 12, 7, 15], fill=((255, 205, 90) if lit else (44, 44, 96)) + (255,))
            d.rectangle([10, 13, 12, 18], fill=(96, 60, 36, 255))
        return s.drawn(f"sns_hw{int(lit)}", 17, 19, draw)
    dark = [(P["silent"][0] + 6, P["drop1"][0]), (P["silent2"][0] + 4, P["auld"][0] + 10), (436.0, C.END)]
    cuts = sorted({0.3, C.END, *[t for ab in dark for t in ab]})
    for p, q in zip(cuts, cuts[1:]):
        lit = not any(a <= p < b for a, b in dark)
        s.pic(house(lit, 0), p, q, W / 2, H - 9.5, fade_out=2 if q == C.END else 0, z=10)
        if not lit:
            s.pic(art(s, "j5:zzz", 0.8), p + 1, q, W * 0.5, 9, to=(W * 0.65, 4), fade_in=0.5, fade_out=0.5, z=14)
    n = 6
    mo = art(s, "j5:moon", 0.5)
    for k in range(n):
        a, b = 0.3 + (C.END - 0.6) * k / n, 0.3 + (C.END - 0.6) * (k + 1) / n
        s.pic(mo, a, b, 2 + (W - 4) * k / n, 6 - 3 * (1 - abs(k - 2.5) / 2.5), to=(2 + (W - 4) * (k + 1) / n, 6 - 3 * (1 - abs(k + 1 - 2.5) / 2.5 if k < 5 else 0)), z=6)
    puff = s.drawn("sns_puff", 3, 3, lambda d, im: d.ellipse([0, 0, 2, 2], fill=(190, 200, 225, 255)))
    for k, t in enumerate(c.bars_in(1, 434)):
        if not any(a <= t < b for a, b in dark):
            s.pic(puff, t, t + 2.0, 12, H - 20, to=(12 + (k % 3), H - 27), fade_out=0.8, z=9)
    rd = art(s, "j5:sleigh", 0.8)
    for nm in ("jing", "ho", "jing2"):
        a, b = P[nm]
        s.pic(rd, a + 2, a + 6, -8, 7, to=(W + 8, 4), z=16)
    s.windows = [(0.0, c.duration)]


def living_room(s):
    c = s.cues
    W, H = s.W, s.H

    def room(d, im):
        d.rectangle([0, 0, W, H], fill=(48, 18, 62, 255))
        for x in range(2, W, 5):
            d.line([(x, 0), (x, H - 9)], fill=(62, 26, 78, 255))
        d.rectangle([0, H - 8, W, H], fill=(96, 56, 40, 255))
        d.line([(0, H - 8), (W, H - 8)], fill=(150, 96, 66, 255))
    s.pic(s.drawn("sns_room", W, H, room), 0.2, C.END, W / 2, H / 2, fade_in=1, fade_out=2, z=1)
    carols = [(nm, ab) for nm, ab in PARTS if not nm.startswith("drop") and nm != "outro"]
    bulbs = (RASP, LAMP, ULTRA, LILAC, MAG)
    marks = [0.3] + c.bars_in(1, C.END - 1) + [C.END]

    def xtree(n, ph):
        def draw(d, im):
            for y in range(25):
                w = 1 + (y % 9) * 0.7 + y * 0.22
                d.line([(10 - w, 3 + y), (10 + w, 3 + y)], fill=((36, 140, 60) if y % 9 < 7 else (24, 100, 44)) + (255,))
            d.rectangle([9, 28, 11, 31], fill=(120, 72, 36, 255))
            for i in range(n * 2):                      # two more ornaments per carol, from the bottom up
                y = 26 - (i // 3) * 2
                w = 1 + ((y - 3) % 9) * 0.7 + (y - 3) * 0.22
                x = 10 + ((i * 7) % 5 - 2) / 2.4 * w
                d.rectangle([x, y, x + 1, y], fill=bulbs[(i + ph) % 5] + (255,))
            if n >= 10:
                d.polygon([(10, 0), (12, 3), (8, 3)], fill=GOLD + (255,))
        return s.drawn(f"sns_xt{n}_{ph % 5}", 21, 32, draw)
    for k, (p, q) in enumerate(zip(marks, marks[1:])):
        n = sum(1 for _, (a, _b) in carols if a <= p)
        key = xtree(n, k)
        s.pic(key, p, q, W / 2, H - 5 - s.size(key)[1] / 2, fade_out=2 if q == C.END else 0, z=10)
    for k, (nm, (a, b)) in enumerate(x for x in PARTS if x[0].startswith("drop")):
        key = art(s, ("j5:gift", "j5:gift2", "j5:gift3")[k % 3], 0.75)
        x = (5, 23, 11, 18, 3, 25)[k]
        s.show(key, a + 0.5, C.END, x, H - 3 - (k // 4), enter="top", exit="fade", exit_s=2, z=14 + k)
    sa = fit(s, "de:santa", 13, 20)
    t = (times(s, "down", *P["ho"]) or [122.2])[0] + 1.6
    s.show(sa, t, P["ho"][1] + 2, W - 8, H - 4 - s.size(sa)[1] / 2, enter="top", enter_s=0.7, exit="top", z=24)
    ow = art(s, "ga:kid2", 0.9)
    a, b = P["jolly"]
    s.show(ow, a, b, 6, H - 4 - s.size(ow)[1] / 2, enter="left", exit="left", hits=c.bars_in(a + 1, b), amp=1, z=26)
    s.windows = [(0.0, c.duration)]


def columns(s):
    c = s.cues
    cl, cr = s.on("Matrix - ColL"), s.on("Matrix - ColR")
    sc = cl.W / 8

    def pop(st, text, t0, t1, col, shade):
        key = C.vtext(st, text, col, shade)
        h = st.size(key)[1]
        if h <= st.H:
            st.show(key, t0, t1, st.W / 2, st.H / 2, enter="pop", enter_s=0.2, exit="fade", exit_s=0.25, z=30)
        else:
            d = max(t1 - t0, 1.8)
            st.glide(key, [(t0, st.W / 2, st.H + h / 2), (t0 + d, st.W / 2, -h / 2)], z=30)
    pairs = [("jingle", "JINGLE", "bells", "BELLS"), ("joy", "JOY", "world", "WORLD"), ("comfort", "REST", "joy", "JOY"),
             ("silent", "SILENT", "night", "NIGHT"), ("calm", "CALM", "bright", "BRIGHT"), ("merry", "MERRY", "christmas", "XMAS"),
             ("gold", "FIVE", "rings", "RINGS"), ("auld", "AULD", "syne", "SYNE"), ("good", "GOOD", "king", "KING"),
             ("wonder", "STAR", "night", "NIGHT"), ("perfect", "PURE", "light", "LIGHT"), ("deck", "DECK", "halls", "HALLS")]
    busy = []
    for lw, lt, rw, rt in pairs:
        for t in times(s, lw):
            t2 = [u for u in times(s, rw) if t < u < t + 4]
            if not t2 or any(abs(t - u) < 2.0 for u, _ in busy):
                continue
            q = t2[0] + 1.6
            ca, cb = COLS[C.part_of(t)]
            pop(cl, lt, t, q, WHITE, ca)
            pop(cr, rt, t2[0], q + 0.3, cb if cb != ULTRA else LILAC, ULTRA if cb != ULTRA else MAG)
            busy.append((t, q + 0.4))
    for t in times(s, ("gloria", "glory")):
        for st in (cl, cr):
            pop(st, "GLORIA", t, t + 2.4, GOLD, MAG)
        busy.append((t, t + 2.5))
    hs = [t for t in times(s, "ho", *P["ho"]) if t < 117]
    for k, t in enumerate(hs):
        pop((cl, cr)[k % 2], "HO", t, t + 0.6, WHITE, RASP)
        busy.append((t, t + 0.7))
    # everywhere else: presents riding up one column and down the other on the beats (drops), candy twists (carols)
    gk = [art(cl, g, 0.5 * max(1.0, sc * 0.9)) for g in ("j5:gift", "j5:gift2", "j5:gift3")]
    for nm, (a, b) in PARTS:
        a, b = max(a, 0.3), min(b, 436.0)
        ca, cb = COLS[nm]
        if nm.startswith("drop") or nm == "outro":
            for k, t in enumerate(c.beats_in(a, b - 1.3)[::2]):
                for st, up in ((cl, True), (cr, False)):
                    g = art(st, ("j5:gift", "j5:gift2", "j5:gift3")[k % 3], 0.5 * max(1.0, st.W / 9))
                    y0, y1 = (st.H + 4, -4) if up else (-4, st.H + 4)
                    st.pic(g, t, t + 1.9, st.W / 2, y0, to=(st.W / 2, y1), z=20)
        else:
            for k, t in enumerate(c.bars_in(a, b - 0.8)):
                if any(p - 0.3 < t < q for p, q in busy):
                    continue
                st = (cl, cr)[k % 2]
                st.sweep(t, t + 1.1, (ca, cb)[k % 2], ("bottom", "top")[k // 2 % 2], z=8)
                fl = art((cr, cl)[k % 2], "j5:flake", 0.8)
                o = (cr, cl)[k % 2]
                o.pic(fl, t, t + 2.1, o.W / 2, -4, to=(o.W / 2, o.H + 4), z=12)
        for st in (cl, cr):
            st.twinkle(a, b, (ca, cb), count=4, z=2)
    for st in (cl, cr):
        st.twinkle(436.0, C.END, (LILAC, WHITE), count=3, z=2)
    s.windows = [(0.0, c.duration)]
    _ = gk


def minis(s):
    c = s.cues
    L, R = "Matrix-mini-left", "Matrix-mini-right"
    sl, sr = s.on(L), s.on(R)
    W, H = sl.W, sl.H
    SW = s.W
    y0 = s.center(L)[1] - H / 2
    xl, xr = s.center(L)[0], s.center(R)[0]
    backs = [(30, 12, 96), (0, 60, 66), (84, 10, 60), (16, 40, 110), (70, 30, 24)]
    for i, (nm, (a, b)) in enumerate(PARTS):
        a, b = max(a, 0.3), min(b, C.END)
        for st in (sl, sr):
            st.pic(C.night_sky(st, W, H, 50 + i, bot=backs[i % 5], stars=8), a, b, W / 2, H / 2, fade_in=0.4, fade_out=0.4, z=1)
            hk = C.hills(st, W, 5, 4, 0 if st is sl else 30)
            st.pic(hk, a, b, W / 2, H - st.size(hk)[1] / 2, fade_in=0.4, fade_out=0.4, z=6)
        g = y0 + H - 3
        if nm.startswith("drop") or nm == "outro":             # two elves toss presents over the wall
            b2 = min(b, 436.0)
            bt = c.beats_in(a, b2)
            e1, e2 = art(s, "elf", 1.0), art(s, "elf_up", 1.0)
            eh = s.size(e1)[1]
            for k, (p, q) in enumerate(steps(c, a, b2)):
                for j, x in enumerate((xl - 5, xr + 5)):
                    s.pic(e2 if (k // 2 + j) % 2 == 0 else e1, p, q, x, g - eh / 2, z=12)
            for k, t in enumerate(bt[::2]):
                if t + 1.05 > b2:
                    break
                x0, x1 = (xl - 3, xr + 3) if k % 2 == 0 else (xr + 3, xl - 3)
                gk = art(s, ("j5:gift", "j5:gift2", "j5:gift3")[k % 3], 0.6)
                s.glide(gk, [(t, x0, g - eh + 1), (t + 0.52, (x0 + x1) / 2, y0 + 3), (t + 1.04, x1, g - eh + 1)], z=16)
            if nm == "outro":
                for st in (sl, sr):
                    st.pic(art(st, "j5:zzz", 0.9), b2 + 1, b, W / 2, H * 0.5, to=(W * 0.65, 4), fade_in=0.4, fade_out=1.2, z=14)
                    el = art(st, "elf", 1.0)
                    st.pic(el, b2, b, W / 2, H - 3 - st.size(el)[1] / 2, fade_out=1.5, z=12)
        elif nm in ("jing", "jing2", "wenc"):                  # the toy train crosses both windows
            tr = art(s, "j5:train", 1.2)
            tw, th = s.size(tr)
            t, k = a + 0.3, 0
            while t < b - 2:
                q = min(t + 5.0, b)
                d = 1 if k % 2 == 0 else -1
                key = tr if d > 0 else art(s, "j5:train", 1.2, flip=True)
                x0, x1 = (-tw / 2, SW + tw / 2) if d > 0 else (SW + tw / 2, -tw / 2)
                s.pic(key, t, q, x0, g - th / 2, to=(x1, g - th / 2), z=12)
                t, k = t + 5.3, k + 1
        elif nm in ("silent", "silent2", "auld"):              # two candles / lanterns, then cocoa for auld
            for j, st in enumerate((sl, sr)):
                for k, (p, q) in enumerate(steps(c, a, b, 2)):
                    key = C.candle(st, 5, 16, (k + j) % 2)
                    st.pic(key, p, q, W / 2, H - 3 - st.size(key)[1] / 2, z=12)
            s.snow(a, b, count=3, speed=4, z=4)
        elif nm in ("hark", "angels", "joy"):
            for j, st in enumerate((sl, sr)):
                an = fit(st, "angel", W * 0.7, H * 0.75)
                st.show(an, a, b, W / 2, H - 3 - st.size(an)[1] / 2, enter="top", exit="top", hits=c.beats_in(a + 1, b - 1)[j * 2::4], amp=2, z=12)
            for st in (sl, sr):
                st.twinkle(a, b, (GOLD, WHITE), count=3, z=4)
        elif nm == "twelve":
            for nm2, pre in (("ring", "rings"), ("bluebird", "birds"), ("hen", "hens"), ("dove", "doves"), ("partridge", "partridge")):
                ts = times(s, pre, a - 1, b)
                if ts:
                    for j, st in enumerate((sl, sr)):
                        key = fit(st, nm2, W * 0.6, H * 0.6, fmax=1.6, flip=j == 1)
                        st.show(key, ts[0] - 0.7, min(b, ts[0] + 0.9), W / 2, H / 2, enter="pop", enter_s=0.2, exit="fade", exit_s=0.2, z=14)
        else:                                                  # snowmen bow to each other, a snowball flies over
            sm = fit(s, "j5:snowman", W * 0.6, H * 0.75)
            sh = s.size(sm)[1]
            bt = c.beats_in(a + 0.6, b - 0.8)
            for j, x in enumerate((xl, xr)):
                s.show(sm, a, b, x, g - sh / 2, enter="bottom", exit="fade", hits=bt[j::2], amp=2, z=12)
            ball = s.drawn("sns_ball", 4, 4, lambda d, im: d.ellipse([0, 0, 3, 3], fill=WHITE + (255,)))
            for k, t in enumerate(bt[::4]):
                x0, x1 = (xl, xr) if k % 2 == 0 else (xr, xl)
                s.glide(ball, [(t, x0, g - sh), (t + 0.5, (x0 + x1) / 2, y0 + 2), (t + 1.0, x1, g - sh)], z=14)
    s.windows = [(0.0, c.duration)]


def build(s):
    m = MODEL.lower()
    fn = (job_board if "2r" in m else break_room if "1l" in m else lantern if "upper-1" in m else
          house_window if "upper-3" in m else living_room if "seeds" in m else columns if "col" in m else minis)
    fn(s)
    _ = HOLLY

"""U2 'New Year's Day' - the smaller matrices, each with its own story (picked by --model).

  "Matrix - 1L" 48x32 --overlay         the drawn singer; where he rests (>= 3 s) sky lanterns rise over the snow, more after midnight
  "Matrix - 2R" 48x32                   THE YEAR COUNTER: 1983 ... 2026, 2027, its wheels turning; sparks and fireworks round it
  "Window Frame-Upper-1 Matrix" 13x27   the white flag in the wind, the sky behind it changing with the song
  "Window Frame-Upper-3 Matrix" 17x27   a bell: hangs still at first, swings from the first chorus, rings the new year in
  "Matrix Seeds" 28x41                  a bare winter tree; its buds light up one by one, full of blossom in 2027
  "Matrix-mini-left,Matrix-mini-right"  three riders cross both minis, slow in the verses, at the gallop in the loud parts
  "Matrix - ColL,Matrix - ColR"         the year in two halves, 19|83 to 20|27
"""
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import nyd_common as C  # noqa: E402
from nyd_common import CORAL, CRIM, END, FLIP, FROST, GOLD, PARTS, SNOW, TEAL, VIOLET, WHITE, backdrop, every, hot, parts, paste, rgba, steps  # noqa: E402

MODEL = sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else ""
PREFIX = "nyd_" + "".join(ch for ch in MODEL.split(",")[0].lower() if ch.isalnum())[:22]
IDX = {nm: i for i, (nm, _) in enumerate(PARTS)}


def fd_(nm, p, q):
    return C.fades(nm, p <= .3, q >= END)


def rests(s):
    seq = next(x for x in sys.argv if x.endswith(".xsq"))
    tr = next(e for e in ET.parse(seq).getroot().find("ElementEffects") if e.get("name") == "Lyrics")
    ph = sorted((int(x.get("startTime")) / 1000, int(x.get("endTime")) / 1000) for x in tr.findall("EffectLayer")[0] if x.get("label"))
    gaps, last = [], .3
    for a, b in ph + [(END, END)]:
        if a - last >= 3:
            gaps.append((last + .3, a - .3))
        last = max(last, b)
    c = s.cues
    W, H = s.W, s.H
    for g, (a, b) in enumerate(gaps):
        for k, (p, q) in enumerate(every(c, a, b, 2)):
            f = dict(fade_in=.3 if k == 0 else 0, fade_out=.3 if q >= b else 0)
            paste(s, f"a{k % 12}", C.aurora_im(W, H, k % 12), p, q, z=1, **f)
        paste(s, "hh", C.hills_im(W, 9), a, b, at=(0, H - 9), z=4, fade_out=.3)
        party = a >= FLIP - 1
        kit = PARTS[1][1][0]                                           # the drums come in: the drummer plays the real hits
        if a < kit < b:
            ev = sorted({round(t * 20) / 20 for k in ("kick", "snare") for t in C.drums(k, kit, b)} | {round(t * 20) / 20 for t in c.beats_in(kit - .05, b)})
            ev = [t for i, t in enumerate(ev) if i == 0 or t - ev[i - 1] > .08]           # a hit and its beat are one picture
            for i, t in enumerate(ev):
                e = ev[i + 1] if i + 1 < len(ev) else b
                near = lambda k, t=t: any(abs(t - x) < .06 for x in C.drums(k, kit - .1, b))  # noqa: E731
                hit = (near("kick"), near("snare"), any(abs(t - x) < .06 for x in c.beats_in(kit - .05, b)))
                m = min(e, t + .15)
                for st, p, q in ((hit, t, m), ((False,) * 3, m, e)):
                    if q - p >= .05:
                        paste(s, "dk" + "".join(str(int(v)) for v in st) + str(i % 2), C.drummer_im(W, 31, *st, i % 2), p, q, at=(0, H - 31), z=14)
            b = kit
        solo = PARTS[IDX["solo"]][1][0]                                # the guitar solo: the guitarist strums on the real picks
        if a < solo < b:
            ev = [t for t, _, _ in C.picks(solo, b - .2, .13)]
            for i, t in enumerate([solo] + ev):
                e = ev[i] if i < len(ev) else b
                paste(s, f"gp{i % 2}", C.player_im(28, i % 2, CRIM, GOLD, TEAL), t, e, at=(11, H - 30), z=14)
            for i, (t, u, v) in enumerate(C.picks(solo, b - .8, .3)):     # notes fly off to the right, high ones higher
                pt = s.drawn(f"gn{i % 3}", 2, 2, lambda d, im, q=i % 3: d.rectangle([0, 0, 1, 1], fill=rgba((GOLD, WHITE, CORAL)[q])))
                s.pic(pt, t, t + .7, 30, H - 20, to=(46, H - 12 - 18 * u), z=16, fade_out=.2)
        life = 5.0 if not party else 4.0
        gap = 1.8 if not party else .9
        n = max(1, int((b - a - life) / gap) + 1)
        for j in range(n):                                             # each lantern rises from the snow and grows smaller
            t = a + j * gap
            e = min(b, t + life)
            x = (6, 30, 17, 40, 11, 35, 23)[(j + g) % 7]
            col = (CORAL, GOLD, CRIM, VIOLET, TEAL)[j % 5] if party else (CORAL, GOLD)[j % 2]
            m = t + life / 2
            big_, small = C.lantern_im(13, col), C.lantern_im(9, col)
            tag = f"{col[0]}{col[2]}"
            u = lambda v: (v - t) / life  # noqa: E731
            pos = lambda v, x=x, j=j: (x + (3 if j % 2 else -3) * u(v), H - 10 - (H + 3) * u(v))  # noqa: E731
            if m < e:
                paste(s, f"lb{tag}", big_, t, m, at=pos(t), to=pos(m), z=10, fade_in=.3)
                paste(s, f"ls{tag}", small, m, e, at=(pos(m)[0] + 2, pos(m)[1] + 2), to=(pos(e)[0] + 2, pos(e)[1] + 2), z=9, fade_out=.3)
        if party and b - a > 8:
            C.show_fireworks(s, a, b, every_n=4, sizes=(13, 17, 11), top=.1, low=.4, z=6, launch=False, seed=g)
    print("rests filled:", len(gaps))
    s.windows = gaps


def counter(s):
    c = s.cues
    W, H = s.W, s.H
    cw, ch = 47, 22
    for nm, a, b, fd in parts(s):
        backdrop(s, nm, a, b, .6, **fd)
        s.twinkle(a, b, (WHITE, C.COLS[nm][0]), count=6 if hot(nm) else 3, z=2)
        gold = a >= FLIP - .1
        for i, (t0, t1, yr) in enumerate(C.year_spans(c, a, b)):
            f = fd_(nm, t0, t1)
            col = GOLD if gold else TEAL
            if yr not in (1983, 2027) and yr != C.year_at(t0 - .2):       # the wheel turns into place
                m = min(t1, t0 + .15)
                paste(s, f"r{yr}", C.counter_im(yr - 1, cw, ch, col, .5), t0, m, at=(0, 5), z=20)
                t0 = m
            if gold and nm != "dawn":                                       # 2027 changes colour on every second beat
                for k, (p, q) in enumerate(every(c, t0, t1, 2 if hot(nm) else 4)):
                    cc = (GOLD, TEAL, CORAL, WHITE)[k % 4]
                    paste(s, f"g{k % 4}", C.counter_im(2027, cw, ch, cc), p, q, at=(0, 5), z=20)
            else:
                paste(s, f"y{yr}{int(gold)}", C.counter_im(yr, cw, ch, col), t0, t1, at=(0, 5), z=20, **f)
        # a string of lamps above and below, one step on every beat
        for k, (p, q) in enumerate(every(c, a, b, 1 if hot(nm) else 2)):
            def lamps(d, im, k=k, cs=C.COLS[nm]):
                for i in range(12):
                    for y in (0, H - 3):
                        d.rectangle([i * 4 + 1, y, i * 4 + 2, y + 1], fill=rgba((cs[0], cs[1], WHITE)[(i + k) % 3]))
            s.pic(s.drawn(f"lp{k % 3}{IDX[nm]}", W, H, lamps), p, q, W / 2, H / 2, z=22, **fd_(nm, p, q))
        if nm in ("midnight", "solo", "final"):
            C.show_fireworks(s, a, b, every_n=1 if nm != "solo" else 2, sizes=(16, 20, 13), top=.1, low=.9, z=12, launch=False, seed=IDX[nm])
    s.windows = [(0.0, c.duration)]


def flag(s):
    c = s.cues
    for nm, a, b, fd in parts(s):
        backdrop(s, nm, a, b, .9, **fd)
        s.twinkle(a, b, (WHITE, C.COLS[nm][1]), count=3, z=2)
        col, sh = ((255, 214, 90), GOLD) if a >= FLIP - .1 and nm != "tour" else (WHITE, (170, 196, 245))
        for k, (p, q) in enumerate(steps(c, a, b, 1)):
            paste(s, f"fl{k % 4}{sh[2]}", C.flag_im(s.W, s.H, k % 4, col, sh), p, q, z=8, **fd_(nm, p, q))
    s.windows = [(0.0, c.duration)]


def bell(s):
    c = s.cues
    W, H = s.W, s.H
    for nm, a, b, fd in parts(s):
        backdrop(s, nm, a, b, .65, **fd)
        s.twinkle(a, b, (WHITE, FROST), count=4, z=2)
        still = nm in ("intro", "riff", "v1", "tour", "dawn")
        for k, (p, q) in enumerate(every(c, a, b, 2 if still else 1)):
            lean = ((0, 0, 0, 0) if nm in ("intro", "riff") else (-.4, 0, .4, 0) if still else (-1, 0, 1, 0))[k % 4]
            paste(s, f"bl{lean}", C.bell_im(W, H - 3, lean), p, q, at=(0, 0), z=8, **fd_(nm, p, q))
        if not still:
            for i, t in enumerate(c.beats_in(a, b - .6)[::2]):
                s.ring(t, W / 2, H * .5, (GOLD, C.COLS[nm][0], WHITE)[i % 3], r=17, width=2, dur=.8, z=5)
    s.windows = [(0.0, c.duration)]


def blossom(s):
    c = s.cues
    for nm, a, b, fd in parts(s):
        backdrop(s, nm, a, b, .7, **fd)
        st = every(c, a, b, 1 if hot(nm) else 2)
        for k, (p, q) in enumerate(st):
            lit = 1.0 if p >= FLIP - .1 else round(.05 + .6 * p / FLIP, 2)
            paste(s, f"bt{lit}_{k % 4}", C.bloom_im(s.W, s.H, lit, k % 4, True), p, q, z=8, **fd_(nm, p, q))
        if nm in ("intro", "riff", "v1"):
            C.snowfall(s, a, b, max(3, int((b - a) / 1.4)), z=12, seed=int(a))
        if nm in ("midnight", "solo", "final"):                            # petals drift down
            for i, t in enumerate(c.beats_in(a, b - 2.4)[::2]):
                x = (i * 11 + 4) % s.W
                pt = s.drawn(f"pt{i % 3}", 2, 2, lambda d, im, v=i % 3: d.rectangle([0, 0, 1, 1], fill=rgba((GOLD, (255, 120, 170), WHITE)[v])))
                s.pic(pt, t, t + 2.4, x, 10, to=(x + (5 if i % 2 else -5), s.H - 2), z=14)
    s.windows = [(0.0, c.duration)]


def riders(s):
    c = s.cues
    names = ("Matrix-mini-left", "Matrix-mini-right")
    vs = [s.on(n) for n in names]
    W, H = vs[0].W, vs[0].H
    offs = [(0, W), (W + 4, 2 * W + 4)]
    h = min(H - 3, 17)
    hw = C.horse_im(h, 0).width
    space, total = hw + 7, max(3 * (hw + 7), 2 * W + 4 + hw)
    cloths, dist = (WHITE, CRIM, GOLD), 0.0
    for nm, a, b, fd in parts(s):
        for v in vs:
            backdrop(v, nm, a, b, .85, **fd)
            paste(v, "sn", C.hills_im(W, 5), a, b, at=(0, H - 5), z=4, **fd)
            v.twinkle(a, b, (WHITE,), count=2, z=2)
        step = 3.6 if hot(nm) else 1.9
        for k, (p, q) in enumerate(steps(c, a, b, 2)):
            f = fd_(nm, p, q)
            for j in range(3):
                im = C.horse_im(h, k + j, True, WHITE, (170, 190, 235), (C.SLATE, VIOLET, TEAL)[j], cloths[j])
                for r in (-1, 0, 1):
                    x = (dist % total) - j * space + r * total
                    for v, (x0, x1) in zip(vs, offs):
                        if x + step + hw > x0 and x < x1:
                            paste(v, f"rd{j}{(k + j) % 4}", im, p, q, at=(x - x0, H - h - 1), to=(x + step - x0, H - h - 1), z=12 - j, **f)
            dist += step
    s.windows = [(0.0, c.duration)]


def halves(s):
    c = s.cues
    for nm, a, b, fd in parts(s):
        for j, v in enumerate((s.on("Matrix - ColL"), s.on("Matrix - ColR"))):
            backdrop(v, nm, a, b, .6, **fd)
            v.twinkle(a, b, (WHITE,), count=2, z=2)
            gold = a >= FLIP - .1
            tall = v.H > v.W * 1.3
            for t0, t1, yr in C.year_spans(c, a, b):
                two = str(yr)[j * 2: j * 2 + 2]
                pairs = every(c, t0, t1, 2 if hot(nm) else 4) if gold else [(t0, t1)]
                for k, (p, q) in enumerate(pairs):
                    cc = ((GOLD, WHITE), (WHITE, GOLD), (CORAL, GOLD), (WHITE, TEAL))[k % 4] if gold else (C.COLS[nm][0], WHITE)
                    if cc[0] == cc[1]:
                        cc = (TEAL, WHITE)
                    if tall:
                        gw, gh = max(4, v.W - 4), max(6, (v.H - 7) // 2)
                        im = C.stack_im(two, gw, gh, 1, (cc,))
                    else:
                        gw, gh = max(4, (v.W - 5) // 2), max(6, v.H - 4)
                        im = C.word_im(two, gw, gh, 1, *cc)
                    paste(v, f"hv{two}{cc[0][0]}{cc[0][2]}{cc[1][2]}", im, p, q, at=((v.W - im.width) // 2, (v.H - im.height) // 2), z=10, **fd_(nm, p, q))
    s.windows = [(0.0, c.duration)]


def build(s):
    m = MODEL.lower()
    (rests if "1l" in m else counter if "2r" in m else flag if "upper-1" in m else bell if "upper-3" in m else blossom if "seeds" in m
     else halves if "col" in m else riders)(s)
    _ = SNOW

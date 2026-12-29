"""'Cupid Shuffle' V2 - the smaller matrices, each with its own story (picked by --model).

  "Matrix - 1L" 48x32 --overlay    the singing face's matrix; in his long rests the stage crew takes over
  "Matrix - 2R" 48x32              a light-up dance floor seen from above: a pair of sneakers shows the steps
  "Window Frame-Upper-1 Matrix" 13x27   a tall speaker stack, cones pumping, its level lights climbing
  "Window Frame-Upper-3 Matrix" 17x27   noon to midnight: the sun sinks, then a mirror ball comes down and turns
  "Matrix Seeds" 28x41             the rooster from the video learns the line dance
  "Matrix-mini-left,Matrix-mini-right"  the old gold car leads a convoy: bouncing on their springs, driving across both on the calls
  "Matrix - ColL,Matrix - ColR"    big chevrons run the called way; between the calls two dancers take turns
"""
import math
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cup_common as C  # noqa: E402
from cup_common import (BEAT, BLUE, COLS, END, GREEN, GREY, LAMP, MAGENTA, MUSTARD, P, PARTS, RED, STAGE, VIOLET, WHITE, dim, fd,  # noqa: E402
                        moves, paste, person, rgba, sky, steps)

MODEL = sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else ""
PREFIX = "cup_" + "".join(ch for ch in MODEL.split(",")[0].lower() if ch.isalnum())[:22]


def wash(s, nm, c, k_=.45):
    """A two-tone backdrop that swaps every bar."""
    a, b = P[nm]
    a = max(a, .3)
    m = [a] + c.bars_in(a + .3, b - .3) + [b]
    x, y = COLS[nm]
    for k, (p, q) in enumerate(zip(m, m[1:])):
        s.pic(sky(s, *((x, y) if k % 2 else (y, x)), k_), p, q, s.W / 2, s.H / 2, z=1, **fd(nm, p, q))


def rests(s):
    seq = next(x for x in sys.argv if x.endswith(".xsq"))
    tr = next(e for e in ET.parse(seq).getroot().find("ElementEffects") if e.get("name") == "Lyrics")
    ph = sorted((int(x.get("startTime")) / 1000, int(x.get("endTime")) / 1000) for x in tr.findall("EffectLayer")[0] if x.get("label"))
    gaps, last = [], .3
    for a, b in ph + [(END, END)]:
        if a - last >= 2.5:
            gaps.append((last + .3, a - .3))
        last = max(last, b)
    c = s.cues
    for a, b in gaps:
        st = steps(c, a, b, 1)
        for k, (p, q) in enumerate(st):
            f = dict(fade_in=.2 if k == 0 else 0, fade_out=.2 if k == len(st) - 1 else 0)
            paste(s, f"rs{k % 2}", C.stage_im(s.W, s.H, k), p, q, z=2, **f)
            for j, who in enumerate(("mustard", "white", "pink")):
                person(s, p, q, 9 + j * 15, s.H, 14, 22, ("wave", "bop1", "cheer", "bop0")[(k + j) % 4], who, flip=(k + j) % 2 == 1, z=20, **f)
    s.windows = gaps


def shoe_im(kind="L", flat=True):
    """One sneaker seen from above, 7 x 13, toe up."""
    im = Image.new("RGBA", (7, 13), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, 6, 12], radius=3, fill=rgba(WHITE))
    d.rounded_rectangle([1, 1, 5, 11], radius=2, fill=rgba(RED if flat else MUSTARD))
    d.rectangle([2, 5, 4, 9], fill=rgba((110, 120, 150)))
    for y in (4, 6):
        d.line([(1, y), (5, y)], fill=rgba(WHITE))
    return im if kind == "R" else im.transpose(Image.FLIP_LEFT_RIGHT)


def floor(s):
    c = s.cues
    W, H = s.W, s.H
    T = 8

    def tiles(k, x, y, mode):
        im = Image.new("RGBA", (W, H), (0, 0, 0, 255))
        d = ImageDraw.Draw(im)
        for i in range(W // T):
            for j in range(H // T):
                on = {"check": (i + j + k) % 2, "cols": (i - k) % 3 == 0, "rcols": (i + k) % 3 == 0, "ring": (max(abs(i - 2.5), abs(j - 1.5)) // 1 + k) % 2,
                      "rows": (j + k) % 2}[mode]
                d.rectangle([i * T, j * T, i * T + T - 2, j * T + T - 2], fill=rgba(dim(x, .62) if on else dim(y, .24)))
        return im
    L, R_ = shoe_im("L"), shoe_im("R")
    for nm, (a, b) in PARTS:
        x, y = COLS[nm]
        for k, (p, q, dx, pose, flip, back, call) in enumerate(moves(nm, c)):
            mode = {"right": "cols", "left": "rcols", "kick": "ring", "walk": "rows"}.get(call, ("check", "ring")[nm.startswith("hook")])
            paste(s, f"fl{mode}{k % 6}_{nm}", tiles(k % 6, x, y, mode), p, q, z=1, **fd(nm, p, q))
            cx = W / 2 + (dx - 2) * 7 * nm.startswith("ref")
            gap, ly, ry, rot = 5, 0, 0, 0
            if pose == "out":
                gap = 9
            elif pose == "kick":
                ly, ry = (0, -7) if not flip else (-7, 0)
            elif pose == "down":
                gap = 8
            elif pose == "wave":
                ly, ry = (-3, 3) if flip else (3, -3)
            elif pose.startswith("walk"):
                rot = 90 * (int((k % 8) / 2))
                ly, ry = (-3, 3) if k % 2 else (3, -3)
            elif pose.startswith("bop") or pose == "cheer":
                ly, ry = (-2, 0) if k % 2 else (0, -2)
            pair = Image.new("RGBA", (30, 30), (0, 0, 0, 0))
            pair.paste(L, (15 - gap - 4, 8 + ly), L)
            pair.paste(R_, (15 + gap - 3, 8 + ry), R_)
            if rot:
                pair = pair.rotate(-rot)
            paste(s, f"sh{gap}{ly}{ry}{rot}", pair, p, q, at=(cx - 15, H / 2 - 15), z=20, **fd(nm, p, q))
            if pose == "kick":
                s.ring(p, cx + (-6 if flip else 6), 6, WHITE, r=12, width=2, dur=.4, z=12)
    s.windows = [(0.0, c.duration)]


def speakers(s):
    c = s.cues
    W, H = s.W, s.H

    def draw(big, lv, a, b):
        im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.rectangle([0, 0, W - 1, H - 1], fill=rgba(dim(b, .35)))
        d.rectangle([0, 0, W - 1, H - 1], outline=rgba(dim(b, .8)))
        for j, (y, r) in enumerate(((9, 3), (19, 5))):
            r += big
            d.ellipse([6 - r, y - r, 6 + r, y + r], fill=rgba(a))
            d.ellipse([6 - r + 1, y - r + 1, 6 + r - 1, y + r - 1], fill=rgba(dim(a, .45)))
            d.ellipse([6 - 1 - big, y - 1 - big, 6 + 1 + big, y + 1 + big], fill=rgba(WHITE))
        for i in range(5):
            d.rectangle([1 + i * 2 + (i > 2), 2, 1 + i * 2 + (i > 2), 3], fill=rgba((GREEN, GREEN, MUSTARD, MUSTARD, RED)[i] if i < lv else (60, 60, 80)))
        return im
    for nm, (a, b) in PARTS:
        x, y = COLS[nm]
        for k, (p, q) in enumerate(steps(c, max(a, .3), b, 2 if nm in C.LOUD else 1)):
            big, lv = (1 - k % 2), (5, 2, 4, 1, 5, 3, 4, 2)[k % 8] if nm in C.LOUD else (3, 1, 2, 1)[k % 4]
            paste(s, f"spk{nm}{big}{lv}", draw(big, lv, x, y), p, q, z=5, **fd(nm, p, q))
    s.windows = [(0.0, c.duration)]


def dusk(s):
    c = s.cues
    W, H = s.W, s.H
    sun0 = P["verse2"][0]
    m = [.3] + c.bars_in(.8, END - .5) + [END]
    for k, (p, q) in enumerate(zip(m, m[1:])):
        nm = next(n for n, (a, b) in PARTS if a <= (p + q) / 2 < b)
        u = min(1.0, p / sun0)
        n = round(u * 10) / 10
        top = [int(a + (b - a) * n) for a, b in zip((40, 110, 220), (26, 10, 80))]
        bot = [int(a + (b - a) * min(1, n * 1.2)) for a, b in zip((140, 190, 220), (200, 60, 110) if u < 1 else (90, 20, 110))]
        s.pic(sky(s, tuple(top), tuple(bot), .8), p, q, W / 2, H / 2, z=1, **fd(nm, p, q))
        if u < 1:
            y0, y1 = 5 + 24 * u, 5 + 24 * min(1, q / sun0)
            key = s.drawn("cup_sun", 11, 11, lambda d, im: d.ellipse([0, 0, 10, 10], fill=rgba((255, 214, 70))))
            s.pic(key, p, q, W / 2, y0, to=(W / 2, y1), z=5, **fd(nm, p, q))
    s.pic(s.drawn("cup_roofs", W, 6, lambda d, im: (d.rectangle([0, 2, 7, 5], fill=rgba((110, 70, 90))), d.polygon([(7, 3), (12, 0), (W - 1, 3), (W - 1, 5), (7, 5)], fill=rgba((90, 80, 130))),
                                                   d.point((3, 3), fill=rgba(MUSTARD)), d.point((12, 3), fill=rgba(MUSTARD)))), .3, sun0 + 2 * BEAT, W / 2, H - 3, z=8)

    def ball(k):
        im = Image.new("RGBA", (13, 13), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.ellipse([0, 0, 12, 12], fill=rgba((150, 160, 200)))
        for y in range(0, 13, 2):
            for x in range(0, 13, 2):
                if im.getpixel((x, y))[3] and (x // 2 + y // 2 + k) % 3 == 0:
                    d.rectangle([x, y, x + 1, y + 1], fill=rgba((WHITE, LAMP, MUSTARD)[(x // 2 + y) % 3]))
        a = Image.new("L", (13, 13), 0)
        ImageDraw.Draw(a).ellipse([0, 0, 12, 12], fill=255)
        im.putalpha(a)
        return im
    st = steps(c, sun0, END, 1)
    for k, (p, q) in enumerate(st):
        nm = next(n for n, (a, b) in PARTS if a <= (p + q) / 2 < b)
        y = -14 + min(1, k / 12) * 21
        y1 = -14 + min(1, (k + 1) / 12) * 21
        paste(s, f"mb{k % 3}", ball(k % 3), p, q, at=(2, y), to=(2, y1), z=20, **fd(nm, p, q))
        if k >= 12:
            s.pic(s.drawn("cup_string", 1, 8, lambda d, im: d.rectangle([0, 0, 0, 7], fill=rgba(GREY))), p, q, W / 2, 3, z=15)
            for i in range(5):                                 # light spots wander over the wall
                an = k * .35 + i * 1.26
                col = (MAGENTA, WHITE, MUSTARD, BLUE, LAMP)[i]
                key = s.drawn(f"cup_spot{i}", 2, 2, lambda d, im, col=col: d.rectangle([0, 0, 1, 1], fill=rgba(col)))
                s.pic(key, p, q, W / 2 + 8 * math.cos(an), 14 + 12 * math.sin(an * .7 + i), z=10, **fd(nm, p, q))
    s.windows = [(0.0, c.duration)]


def rooster(s):
    c = s.cues
    W, H = s.W, s.H

    def bird(pose, cap):
        lift = {"kick": 1, "out": 0, "down": 5}.get(pose, 0)
        wing = pose in ("wave", "cheer")

        def draw(p):
            y = lift if pose == "down" else 0
            for i, col in enumerate((GREEN, BLUE, VIOLET)):    # tail feathers
                p.line([(6.5, 13 + y), (3.2 - i * .6, 9.5 + y + i * 1.6), (1.6 + i * .4, 5.5 + y + i * 3)], col, 1.7)
            p.dot(9.6, 13.6 + y, 4.8, WHITE, 4)
            p.poly([(10, 14 + y), (11.4, 6 + y), (14.4, 6 + y), (14, 14 + y)], WHITE)
            p.dot(12.8, 5.8 + y, 2.3, WHITE)
            p.poly([(14.8, 5 + y), (17.4, 6.2 + y), (14.8, 7.2 + y)], MUSTARD)
            p.dot(14.4, 8.4 + y, 1, RED, 1.5)
            if cap:
                p.poly([(10.3, 4.8 + y), (10.8, 2.2 + y), (14.6, 2.2 + y), (15.2, 4.6 + y)], cap)
                p.box(14, 3.7 + y, 17.2, 4.7 + y, WHITE, .3)
            else:
                for x in (11.4, 12.8, 14.2):
                    p.dot(x, 2.9 + y, 1.1, RED)
            p.dot(13.4, 5.6 + y, .62, (60, 40, 90))
            p.poly([(6.4, 12 + y), (11.4, 12 + y), (8, 9 if wing else 17)] if not wing else [(6.4, 13), (11.4, 13), (7, 6)], (190, 200, 225))
            f = {"out": ((7, 23), (13.4, 23)), "kick": ((9, 23), (16, 19)), "walk0": ((7.4, 23), (12.6, 22.4))}.get(pose, ((8.4, 23), (11.4, 23)))
            for (x, yy), hip in zip(f, (8.8, 11)):
                p.line([(hip, 16.6 + y * .8), (x, yy)], MUSTARD, 1)
                p.line([(x - 1.2, yy), (x + 1.8, yy)], MUSTARD, 1)
        from adv_common import big
        return big(28, 34, draw)
    for nm, (a, b) in PARTS:
        wash(s, nm, c, .5)
        cap = None if nm in ("intro", "crowd", "hook1", "verse1") else GREEN if nm not in STAGE else MAGENTA
        s.pic(s.drawn("cup_fence", W, 9, lambda d, im: ([d.rectangle([x, 0, x + 3, 8], fill=rgba((150, 96, 52))) for x in range(0, W, 5)],
                                                        d.rectangle([0, 3, W, 4], fill=rgba((190, 130, 70))))), max(a, .3), b, W / 2, H - 5, z=4, **fd(nm, .3 if nm == "intro" else a, b))
        for p, q, x, pose, flip, back, _ in moves(nm, c):
            dx = (x - 2) * 1.6 if nm.startswith("ref") else 0
            im = bird(pose, cap)
            turned = flip or back
            if turned:
                im = im.transpose(Image.FLIP_LEFT_RIGHT)
            hop = 2 if pose in ("bop1", "cheer", "in") else 0
            paste(s, f"rb{pose}{int(turned)}{cap[0] if cap else 0}", im, p, q, at=(dx, H - 36 - hop), z=20, **fd(nm, p, q))
    s.windows = [(0.0, c.duration)]


def cars(s):
    c = s.cues
    views = (s.on("Matrix-mini-left"), s.on("Matrix-mini-right"))
    W, H = views[0].W, views[0].H

    def car(nose, flip, lit, body):
        def draw(p):
            f, r = -nose, nose
            p.poly([(5, 12 + r), (8, 6 + r * .6), (15.5, 6 + f * .6), (19, 12 + f)], (150, 214, 244))
            p.poly([(1, 11.6 + r), (23, 11.6 + f), (23, 17 + f), (1, 17 + r)], body)
            p.line([(1.4, 14 + r), (22.6, 14 + f)], WHITE, 1)
            p.line([(11.8, 6), (11.8, 16)], dim(body, .7), .9)
            p.dot(22.4, 13 + f, 1.2, WHITE if lit else LAMP)
            p.dot(1.4, 13 + r, 1, RED)
            for x in (6, 18):
                p.dot(x, 19, 3.2, (120, 126, 150))
                p.dot(x, 19, 1.3, WHITE)
        from adv_common import big
        im = big(24, 24, draw)
        return im.transpose(Image.FLIP_LEFT_RIGHT) if flip else im
    for nm, (a, b) in PARTS:
        for v in views:
            wash(v, nm, c, .42)
            v.pic(v.drawn("cup_road", W, 3, lambda d, im: (d.rectangle([0, 0, W, 2], fill=rgba((110, 110, 135))), [d.line([(x, 1), (x + 3, 1)], fill=rgba(MUSTARD)) for x in range(1, W, 7)])),
                  max(a, .3), b, W / 2, H - 1.5, z=3, **fd(nm, .3 if nm == "intro" else a, b))
        for k, (p, q, x, pose, flip, back, call) in enumerate(moves(nm, c)):
            nose = (2, -2)[k % 2] if pose in ("kick", "down", "wave", "cheer") else (0, 1)[k % 2]
            face = call == "left" or back or (not call and (int(p / (16 * BEAT)) % 2 == 1))
            home = (x * (W + 2) / 4) if nm.startswith("ref") else (0 if int(p / (8 * BEAT)) % 2 == 0 else W + 2)
            for i, v in enumerate(views):                      # one stage two windows wide
                for j, body in enumerate((BLUE, MUSTARD, RED)):   # a convoy: both windows always have a car
                    X = home + (j - 1) * (W + 2) - i * (W + 2)
                    if -24 < X < W:
                        n = nose if (j + k // 2) % 2 == 0 or call else -nose
                        paste(v, f"lr{n}{int(face)}{k % 2}{j}", car(n, face, k % 2, body), p, q, at=(X, H - 24), z=10, **fd(nm, p, q))
    s.windows = [(0.0, c.duration)]


def columns(s):
    c = s.cues
    views = (s.on("Matrix - ColL"), s.on("Matrix - ColR"))

    def chev(w, h, right, k, col, back):
        im = Image.new("RGBA", (w, h), rgba(dim(back, .4)))
        d = ImageDraw.Draw(im)
        for i in range(-2, 4):
            x = i * 8 + (k % 2) * 4
            pts = [(x, 0), (x + 4, 0), (x + 4 + h * .3, h / 2), (x + 4, h - 1), (x, h - 1), (x + h * .3, h / 2)]
            d.polygon(pts, fill=rgba(col))
        return im if right else im.transpose(Image.FLIP_LEFT_RIGHT)
    for nm, (a, b) in PARTS:
        x, y = COLS[nm]
        for v in views:
            wash(v, nm, c, .4)
        for k, (p, q, _, pose, flip, back, call) in enumerate(moves(nm, c)):
            for i, v in enumerate(views):
                if call in ("right", "left"):
                    paste(v, f"cv{call}{k % 2}{nm}", chev(v.W, v.H, call == "right", k, x if k % 4 < 2 else WHITE, y), p, q, z=10)
                    continue
                who = (("green", "red"), ("pink", "white"))[nm in STAGE][i]
                live = call or (k // 4 + i) % 2 == 0 or nm in C.LOUD
                w = min(v.W, 14)
                person(v, p, q, v.W / 2, v.H, w, min(v.H, 20), pose if live else "in", who, flip=flip ^ (i == 1 and not call), back=back, z=20, **fd(nm, p, q))
    s.windows = [(0.0, c.duration)]


def build(s):
    m = MODEL.lower()
    (rests if "1l" in m else floor if "2r" in m else speakers if "upper-1" in m else dusk if "upper-3" in m else rooster if "seeds" in m
     else columns if "col" in m else cars)(s)

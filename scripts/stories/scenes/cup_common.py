"""Shared timing, colours and pixel art for 'Cupid Shuffle' (2026) V2.

Idea: THE WHOLE YARD DOES THE LINE DANCE. On the calls every prop sweeps right / left, kicks and walks; the drawn dancers
wear the outfits of the video's crew. Colours follow the video: a sunny street party (green, blue, red, mustard), then the
dark stage with white-pink lamps (violet, magenta, white).
Tempo: a fixed grid, 143.6 BPM (0.41782 s a beat), a refrain is exactly 8 bars: right x4, left x4, kick x4, walk x4,
one call every 2 beats. A hook line is one bar: eight even syllables.
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from adv_common import dim, rgba, star_pts  # noqa: E402,F401
from rawm_common import sky, steps, title, vtext  # noqa: E402,F401

GREEN, BLUE, RED, MUSTARD = (20, 191, 20), (65, 100, 217), (235, 44, 56), (232, 172, 38)
VIOLET, MAGENTA, WHITE, LAMP = (142, 57, 191), (222, 0, 150), (255, 255, 255), (255, 205, 230)
SKIN, SKIN2, JEAN, GREY, HAIR = (176, 108, 64), (214, 150, 104), (92, 128, 205), (150, 156, 176), (150, 84, 40)
BEAT = 0.41782
G0 = 63.09                                                     # a downbeat (the first 'right')
END, FADE = 225.65, 1.2


def g(bar, beat=0):
    """Grid time of a bar counted from the first refrain."""
    return round(G0 + (bar * 4 + beat) * BEAT, 3)


REFS = [g(0), g(16), g(24), g(56), g(64)]
PARTS = [("intro", (0.0, g(-28))), ("crowd", (g(-28), g(-24))), ("hook1", (g(-24), g(-16))), ("verse1", (g(-16), g(0))), ("ref1", (g(0), g(8))),
         ("hook2", (g(8), g(16))), ("ref2", (g(16), g(24))), ("ref3", (g(24), g(32))), ("verse2", (g(32), g(40))), ("hook3", (g(40), g(56))),
         ("ref4", (g(56), g(64))), ("ref5", (g(64), g(72))), ("bridge", (g(72), g(80))), ("hook4", (g(80), g(90))), ("outro", (g(90), END))]
P = dict(PARTS)
LOUD = tuple(n for n, _ in PARTS if n[:3] in ("hoo", "ref")) + ("outro",)
HOOKS = [(g(-24), g(-16)), (g(0), g(32)), (g(40), g(72)), (g(80), END)]
CH = ";".join(f"{a}-{b}" for a, b in HOOKS)
CALLS = [(round(r + (4 * j + i) * 2 * BEAT, 3), kind, i) for r in REFS for j, kind in enumerate(("right", "left", "kick", "walk")) for i in range(4)]
COLS = {"intro": (BLUE, MUSTARD), "crowd": (GREEN, MUSTARD), "hook1": (GREEN, BLUE), "verse1": (BLUE, RED), "ref1": (RED, BLUE),
        "hook2": (MUSTARD, BLUE), "ref2": (GREEN, MUSTARD), "ref3": (BLUE, MUSTARD), "verse2": (VIOLET, MUSTARD), "hook3": (MAGENTA, VIOLET),
        "ref4": (VIOLET, LAMP), "ref5": (MAGENTA, BLUE), "bridge": (BLUE, VIOLET), "hook4": (MAGENTA, MUSTARD), "outro": (LAMP, MAGENTA)}
STAGE = ("verse2", "hook3", "ref4", "ref5", "bridge", "hook4", "outro")

# outfits: shirt, sleeves, trousers, cap (None = hair), brim, skin, shoes
OUTFITS = {"green": (GREEN, GREEN, JEAN, GREEN, WHITE, SKIN, WHITE), "blue": (BLUE, BLUE, GREY, GREY, WHITE, SKIN, WHITE),
           "red": (RED, RED, JEAN, None, HAIR, SKIN2, WHITE), "white": (WHITE, WHITE, JEAN, VIOLET, MUSTARD, SKIN, RED),
           "mustard": (MUSTARD, MUSTARD, JEAN, RED, WHITE, SKIN, WHITE), "pink": (MAGENTA, SKIN2, JEAN, None, (110, 66, 40), SKIN2, WHITE)}
STREET_CREW, STAGE_CREW = ("green", "red", "blue"), ("mustard", "white", "pink")

# pose: hip shift, crouch, (hand L, hand R), (knee L, foot L), (knee R, foot R); x from the middle, y down in a 16 x 24 box
POSES = {
    "bop0": (-.5, 0, ((-5, 13), (5.4, 11)), ((-2.4, 18), (-2.6, 22.4)), ((2.4, 18), (2.6, 22.4))),
    "bop1": (.5, .8, ((-5.4, 11), (5, 13)), ((-3, 18.2), (-2.6, 22.4)), ((3, 18.2), (2.6, 22.4))),
    "out": (1.2, .6, ((-6.4, 10), (6.6, 8)), ((-3, 18), (-5, 22.4)), ((3.4, 17.6), (5.4, 22.4))),       # step out, to the right
    "in": (0, 0, ((-4.6, 12), (4.6, 12)), ((-1.8, 18), (-1.6, 22.4)), ((1.8, 18), (1.6, 22.4))),
    "kick": (-1, 0, ((-6.6, 9), (6, 13)), ((-1.6, 18), (-1.6, 22.4)), ((4, 15.4), (7, 18.6))),
    "walk0": (0, 0, ((-4.4, 13), (4.8, 10)), ((-3, 18), (-4.4, 22)), ((3, 17.4), (3.4, 22.4))),
    "walk1": (0, .6, ((-4.8, 10), (4.4, 13)), ((-1.4, 18), (-.4, 22.4)), ((1.6, 18), (.8, 22.4))),
    "down": (0, 4.4, ((-5.4, 15), (5.4, 15)), ((-4.6, 18.4), (-3.2, 22.4)), ((4.6, 18.4), (3.2, 22.4))),
    "wave": (.8, 0, ((-6, 3), (6, 12)), ((-2.6, 18), (-3.4, 22.4)), ((2.8, 18), (3.4, 22.4))),
    "cheer": (0, 0, ((-6.2, 2.4), (6.2, 2.4)), ((-2.6, 18), (-3.4, 22.4)), ((2.6, 18), (3.4, 22.4))),
}


def dancer_im(w, h, pose="bop0", outfit="green", flip=False, back=False):
    """A dancer filling w x h pixels (any stretch: the mega trees need tall, thin figures)."""
    shirt, sleeve, pants, cap, brim, skin, shoe = OUTFITS[outfit]
    hip, low, hands, left, right = POSES[pose]
    q = 20
    im = Image.new("RGBA", (16 * q, 24 * q), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)

    def pt(x, y):
        return (8 + x) * q, y * q

    def line(pts, c, wd):
        pts = [pt(*p) for p in pts]
        d.line(pts, fill=rgba(c), width=round(wd * q), joint="curve")
        for x, y in (pts[0], pts[-1]):
            d.ellipse([x - wd * q / 2, y - wd * q / 2, x + wd * q / 2, y + wd * q / 2], fill=rgba(c))

    def box(x0, y0, x1, y1, c, r=0.0):
        d.rounded_rectangle([*pt(x0, y0), *pt(x1, y1)], radius=r * q, fill=rgba(c))

    def dot(x, y, r, c):
        d.ellipse([*pt(x - r, y - r), *pt(x + r, y + r)], fill=rgba(c))
    hy = 14 + low * .8
    for sg, (knee, foot) in ((-1, left), (1, right)):
        ky = max(knee[1], hy + 1.5) if low > 2 else knee[1]
        line([(hip * .6 + sg * 1.5, hy), (knee[0], ky), foot], dim(pants, .82 if sg < 0 else 1), 2.3)
        box(foot[0] - (1.7 if sg < 0 else .9), foot[1] - .4, foot[0] + (.9 if sg < 0 else 1.7), foot[1] + 1.6, shoe, .5)
    top = 7.4 + low
    for sg, hand in ((-1, hands[0]), (1, hands[1])):
        hx, y1 = hand
        y1 += low * .4
        sx, sy = hip + sg * 2.9, top + 1.2
        mx, my = (sx + hx) / 2 + sg * .8, (sy + y1) / 2 + .4
        line([(sx, sy), (mx, my)], dim(sleeve, .85), 2.2)
        line([(mx, my), (hx, y1)], skin, 1.6)
        dot(hx, y1, 1.1, skin)
    box(hip - 3.3, top, hip + 3.3, hy + .8, shirt, 1.1)
    if outfit == "white":                                      # the open jacket, gold letters on the tee
        box(hip - 1.2, top + .6, hip + 1.2, hy + .8, GREY)
        box(hip - .9, top + 2.2, hip + .9, top + 3.2, MUSTARD)
    cx, cy = hip * 1.2, 4.4 + low
    if cap is None:                                            # curly hair round the face
        for x, y in ((-2.6, -1.4), (2.6, -1.4), (-1, -2.3), (1, -2.3), (-3.2, .8), (3.2, .8), (-2.8, 2.6), (2.8, 2.6)):
            dot(cx + x, cy + y, 1.7, brim)
    if back:
        dot(cx, cy, 2.8, brim if cap is None else skin)
    else:
        dot(cx, cy, 2.7, skin)
        for sg in (-1, 1):
            dot(cx + sg * 1.1, cy + .1, .55, WHITE)
            dot(cx + sg * 1.1 + .15, cy + .1, .3, (60, 30, 20))
        d.chord([*pt(cx - 1, cy + .7), *pt(cx + 1, cy + 2)], 0, 180, fill=rgba(WHITE if cap else (225, 60, 90)))
    if cap is not None:
        d.rounded_rectangle([*pt(cx - 2.9, cy - 3.5), *pt(cx + 2.9, cy - .7)], radius=1.3 * q, fill=rgba(cap))
        if not back:
            box(cx - .5, cy - 1.4, cx + 4, cy - .6, brim, .3)
    if flip:
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
    a = im.getchannel("A").resize((w, h), Image.BOX)
    small = im.convert("RGBa").resize((w, h), Image.BOX).convert("RGBA")
    small.putalpha(a.point(lambda v: 255 if v >= 110 else 0))
    return small


def paste(s, name, im, t0, t1, *, at=None, to=None, z=10, **kw):
    """Place an image by its top-left corner (kept where drawn although the engine crops it)."""
    bb = im.getchannel("A").getbbox()
    if not bb or t1 <= t0:
        return None
    key = s._key(f"cup_{name}")
    if key not in s.images:
        s.image(f"cup_{name}", im)
    x0, y0 = at or (0, 0)
    cx, cy = (bb[0] + bb[2]) / 2, (bb[1] + bb[3]) / 2
    s.pic(key, t0, t1, x0 + cx, y0 + cy, to=(to[0] + cx, to[1] + cy) if to else None, z=z, **kw)
    return key


def person(s, t0, t1, x, foot, w, h, pose, outfit, flip=False, back=False, z=20, to=None, **kw):
    im = dancer_im(w, h, pose, outfit, flip, back)
    paste(s, f"d{w}x{h}_{pose}_{outfit}{int(flip)}{int(back)}", im, t0, t1, at=(x - w / 2, foot - h),
          to=None if to is None else (to - w / 2, foot - h), z=z, **kw)


def moves(nm, c):
    """[(t0, t1, dx in steps, pose, flip, back, call)] for a part: the choreography every drawn dancer shares."""
    a, b = P[nm]
    a = max(a, .5)
    out, x = [], 0
    st = steps(c, a, b, 1)
    if nm.startswith("ref"):
        for t, kind, i in [k for k in CALLS if a - .05 <= k[0] < b - .05]:
            m, e = t + BEAT, min(t + 2 * BEAT, b)
            if kind in ("right", "left"):
                sg = 1 if kind == "right" else -1
                out += [(t, m, x + sg * .5, "out", sg < 0, False, kind), (m, e, x + sg, "in", sg < 0, False, kind)]
                x += sg
            elif kind == "kick":
                out += [(t, m, x, "kick", i % 2 == 1, False, kind), (m, e, x, "in", False, False, kind)]
            else:
                out += [(t, m, x, "walk0", i > 1, i in (1, 2), kind), (m, e, x, "walk1", i > 1, i in (1, 2), kind)]
        return out
    for k, (p, q) in enumerate(st):
        if nm.startswith("hook"):                              # down, down, then two dance moves
            pose, flip = (("down", False), ("down", True), ("wave", False), ("wave", True))[k % 4]
        elif nm == "outro":
            pose, flip = (("cheer", False), ("bop1", False), ("cheer", True), ("bop0", True))[k % 4]
        else:
            pose, flip = (("bop0", False), ("bop1", False), ("bop0", True), ("bop1", True))[k % 4]
        out.append((p, q, 0, pose, flip, False, ""))
    return out


def fd(nm, p, q):
    """Fades for the song's first and last pictures."""
    return dict(fade_in=1.0 if nm == "intro" and p < .6 else 0, fade_out=min(1.0, q - p) if q >= END - .05 else 0)


def street_im(w, h, night=0.0, k=0):
    """Sunny street: sky, sun, houses, a tree, the road; night 0-1 lets the sun sink."""
    top = tuple(int(u + (v - u) * night) for u, v in zip((36, 96, 190), (24, 10, 70)))
    bot = tuple(int(u + (v - u) * night) for u, v in zip((130, 180, 210), (150, 50, 110)))
    im = Image.new("RGBA", (w, h), (0, 0, 0, 255))
    d = ImageDraw.Draw(im)
    road = round(h * .8)
    for y in range(road):
        u = y / road
        d.line([(0, y), (w, y)], fill=rgba([a + (b - a) * u for a, b in zip(top, bot)]))
    r = max(3, round(h * .11))
    sx, sy = round(w * .82), round(h * (.16 + .5 * night))
    d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=rgba((255, 214, 70)))
    base = [(0.0, .3, .42, (150, 74, 60)), (.3, .5, .55, (176, 150, 110)), (.66, 1.0, .5, (90, 100, 150))]
    for j, (x0, x1, top_, col) in enumerate(base):
        a, b, y = round(x0 * w), round(x1 * w) - 1, round(h * top_)
        d.rectangle([a, y, b, road], fill=rgba(dim(col, .75)))
        for yy in range(y + 2, road - 3, 5):
            for xx in range(a + 2, b - 2, 5):
                d.rectangle([xx, yy, xx + 1, yy + 2], fill=rgba((255, 224, 130) if (xx + yy + j + k) % 3 else (110, 160, 210)))
    tx = round(w * .58)
    d.rectangle([tx - 1, round(h * .55), tx + 1, road], fill=rgba((130, 80, 40)))
    d.ellipse([tx - r * 1.3, h * .3, tx + r * 1.3, h * .3 + r * 2.8], fill=rgba((24, 130, 40)))
    d.rectangle([0, road, w, h], fill=rgba((84, 84, 104)))
    for x in range(-2 + (k % 2) * 3, w, 6):
        d.line([(x, h - 2), (x + 2, h - 2)], fill=rgba((210, 190, 90)))
    return im


def stage_im(w, h, k=0, rows=2):
    """The dark stage: rows of white-pink lamps that swap brightness on the beat, a lit floor."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 255))
    d = ImageDraw.Draw(im)
    fl = round(h * .84)
    for y in range(h):
        u = y / h
        d.line([(0, y), (w, y)], fill=rgba([a + (b - a) * u for a, b in zip((26, 12, 66), (84, 20, 104))]) if y < fl else rgba((120, 40, 130)))
    gap = max(7, w // 7)
    for r in range(rows):
        y = round(h * (.1 + .2 * r))
        for i, x in enumerate(range(gap // 2 + (r % 2) * gap // 2, w, gap)):
            hot = (i + r + k) % 2 == 0
            rr = 2 if hot else 1
            if hot:
                d.line([(x - 4, y), (x + 4, y)], fill=rgba((170, 90, 150)))
                d.line([(x, y - 3), (x, y + 3)], fill=rgba((170, 90, 150)))
            d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=rgba(WHITE if hot else (230, 140, 190)))
    for x in range((k % 2) * 4, w, 8):
        d.rectangle([x, fl + 1, x + 3, h], fill=rgba((180, 60, 170)))
    return im


def scene(s, nm, c, z=1, every=2, dark=1.0):
    """The part's background: the street until verse 2 (the sun sinking), then the stage."""
    a, b = P[nm]
    a = max(a, .3)
    st = steps(c, a, b, 1)[::every]
    for k, (p, _) in enumerate(st):
        q = st[k + 1][0] if k + 1 < len(st) else b
        if nm in STAGE:
            im, key = stage_im(s.W, s.H, k), f"stg{s.W}x{s.H}_{k % 2}"
        else:
            n = min(8, int(8 * p / P["verse2"][0]))
            im, key = street_im(s.W, s.H, n / 10, k), f"str{s.W}x{s.H}_{n}_{k % 6}"
        if dark < 1:
            im = Image.fromarray((__import__("numpy").array(im) * [dark, dark, dark, 1]).astype("uint8"), "RGBA")
            key += f"d{round(dark * 10)}"
        paste(s, key, im, p, q, z=z, **fd(nm, p, q))


def arrow_im(w, h, right=True, col=WHITE):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    m = h / 2
    d.rectangle([0, round(h * .3), round(w * .5), round(h * .7) - 1], fill=rgba(col))
    d.polygon([(round(w * .45), 0), (w - 1, m - .5), (round(w * .45), h - 1)], fill=rgba(col))
    return im if right else im.transpose(Image.FLIP_LEFT_RIGHT)

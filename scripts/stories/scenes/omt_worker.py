"""One More Time - the dancing construction worker (hard hat, hi-vis vest), drawn as pixel art at LED size.

A pose is a skeleton on a 24-unit-tall figure (feet at y=24); `worker(pose, h, vest)` draws it h pixels tall,
no anti-aliasing, so it reads on a 23-px garage door and a 38-px one alike. The gag: on the hook he rips off his
vest and throws it - there is always one more underneath (VESTS in order, the last one gold sequins).

    python stories/scenes/omt_worker.py OUT.png [--h 38]     # contact sheet of every pose
"""

from __future__ import annotations

import math
import sys

from PIL import Image, ImageDraw

SKIN = (236, 186, 150)
SKIN_D = (196, 140, 106)
HAT = (255, 128, 0)
HAT_D = (200, 88, 0)
SHIRT = (48, 96, 200)
SHIRT_D = (30, 62, 140)
PANTS = (176, 132, 80)
PANTS_D = (130, 94, 54)
BOOT = (90, 52, 24)
STRIPE = (220, 228, 236)
EYE = (30, 20, 20)

VESTS = {            # body colour, edge colour
    "lime": ((205, 255, 20), (140, 190, 0)),
    "orange": ((255, 100, 0), (190, 60, 0)),
    "yellow": ((255, 230, 0), (200, 170, 0)),
    "pink": ((255, 60, 160), (190, 20, 110)),
    "green": ((40, 220, 80), (10, 150, 40)),
    "red": ((235, 20, 40), (160, 0, 20)),
    "gold": ((255, 196, 50), (170, 120, 10)),   # sequins: sparkles per frame
    "sweater": ((210, 16, 30), (24, 150, 60)),  # the last layer: a red Christmas sweater, green / white bands
}
SWEATER_W = (250, 250, 250)

# skeleton (units, figure 24 tall, x=0 is the centre): shoulder y=7.5, hip y=14
# each pose: arm L/R = (elbow, hand) relative to the shoulder; leg L/R = (knee, foot) relative to the hip
# 'L' is the figure's screen-left side.  dy = whole-body drop (crouch), lean = torso x shift at the shoulders.
P = {
    "stand":    dict(al=((-1.5, 4), (-1.8, 8)), ar=((1.5, 4), (1.8, 8)), ll=((-1, 5), (-1.3, 10)), lr=((1, 5), (1.3, 10))),
    "bounce":   dict(al=((-2, 3.5), (-1, 6.5)), ar=((2, 3.5), (1, 6.5)), ll=((-1.8, 4.5), (-1.3, 9)), lr=((1.8, 4.5), (1.3, 9)), dy=1),
    "pumpL":    dict(al=((-2.5, -3), (-2.5, -7)), ar=((2, 3), (0.5, 5)), ll=((-1.5, 5), (-1.6, 10)), lr=((1.6, 4.5), (1.5, 9.4)), dy=0.5),
    "pumpR":    dict(al=((-2, 3), (-0.5, 5)), ar=((2.5, -3), (2.5, -7)), ll=((-1.6, 4.5), (-1.5, 9.4)), lr=((1.5, 5), (1.6, 10)), dy=0.5),
    "hands_up": dict(al=((-3, -3), (-4, -7)), ar=((3, -3), (4, -7)), ll=((-1.2, 5), (-1.5, 10)), lr=((1.2, 5), (1.5, 10))),
    "hands_up2": dict(al=((-3, -2.5), (-3, -6.5)), ar=((3, -2.5), (3, -6.5)), ll=((-2, 4.4), (-1.8, 9)), lr=((2, 4.4), (1.8, 9)), dy=1),
    "pointUR":  dict(al=((-2.5, 2.5), (-1, 5)), ar=((3, -3), (6, -6)), ll=((-1.5, 5), (-2.5, 10)), lr=((1.5, 5), (1.8, 10)), lean=0.6),
    "pointDL":  dict(al=((-3, 3), (-6, 6)), ar=((2.5, 2.5), (1, 5)), ll=((-1.8, 4.5), (-2.8, 9)), lr=((1.5, 5), (1.5, 9.5)), lean=-0.6, dy=0.5),
    "run1":     dict(al=((-2.5, 1), (-4, -1.5)), ar=((2, 3.5), (3.5, 5)), ll=((-1, 3), (-3.5, 6)), lr=((1, 5), (1.2, 10))),
    "run2":     dict(al=((-2, 3.5), (-3.5, 5)), ar=((2.5, 1), (4, -1.5)), ll=((-1, 5), (-1.2, 10)), lr=((1, 3), (3.5, 6))),
    "kickR":    dict(al=((-3, 0), (-5.5, -1)), ar=((3, 0), (5.5, -1)), ll=((-0.8, 5), (-0.8, 10)), lr=((3.5, 2), (7, 3))),
    "kickL":    dict(al=((-3, 0), (-5.5, -1)), ar=((3, 0), (5.5, -1)), ll=((-3.5, 2), (-7, 3)), lr=((0.8, 5), (0.8, 10))),
    "star":     dict(al=((-3.5, -2), (-6.5, -4.5)), ar=((3.5, -2), (6.5, -4.5)), ll=((-2.5, 4), (-4.5, 8.5)), lr=((2.5, 4), (4.5, 8.5)), dy=-1.5),
    "hips1":    dict(al=((-3, 1), (-1.5, 3.5)), ar=((3, 1), (1.5, 3.5)), ll=((-0.5, 5), (-1.5, 10)), lr=((2, 4.6), (2, 9.6)), lean=-0.8),
    "hips2":    dict(al=((-3, 1), (-1.5, 3.5)), ar=((3, 1), (1.5, 3.5)), ll=((-2, 4.6), (-2, 9.6)), lr=((0.5, 5), (1.5, 10)), lean=0.8),
    "rip":      dict(al=((2, 2), (3, -1)), ar=((-2, 2), (-3, -1)), ll=((-1.5, 4.6), (-1.6, 9.6)), lr=((1.5, 4.6), (1.6, 9.6)), dy=0.5),
    "throw":    dict(al=((-2.5, 3), (-1.5, 6)), ar=((3, -3.5), (5, -7.5)), ll=((-1.4, 5), (-2, 10)), lr=((1.6, 5), (2.2, 10)), lean=0.4),
    "wave1":    dict(al=((-2, 3.5), (-1.8, 7.5)), ar=((3, -2), (4.5, -6)), ll=((-1, 5), (-1.3, 10)), lr=((1, 5), (1.3, 10))),
    "wave2":    dict(al=((-2, 3.5), (-1.8, 7.5)), ar=((3, -2), (2, -6.5)), ll=((-1, 5), (-1.3, 10)), lr=((1, 5), (1.3, 10))),
    # sitting on the vest pile with a coffee: thighs forward, shins down; right hand at the chest (the cup)
    "sit":      dict(al=((-2.5, 3), (-3.5, 5.5)), ar=((2.5, 3.5), (1.2, 2.5)), ll=((-4.5, 0.5), (-5, 5.5)),
                     lr=((4.5, 0.5), (5, 5.5)), dy=4.5),
    "sit2":     dict(al=((-2.5, 3), (-3.5, 5.5)), ar=((2.5, 3.0), (1.2, 1.8)), ll=((-4.5, 0.5), (-5, 5.5)),
                     lr=((4.5, 0.5), (5, 5.5)), dy=5.0),
    "bow":      dict(al=((-1.8, 3.5), (-1, 7)), ar=((1.8, 3.5), (1, 7)), ll=((-1, 5), (-1.3, 10)), lr=((1, 5), (1.3, 10)), dy=2.5),
}

# dance moves = pose cycles, one pose per half beat
MOVES = {
    "bounce": ["stand", "bounce"],
    "pump": ["pumpL", "bounce", "pumpR", "bounce"],
    "hands_up": ["hands_up", "hands_up2"],
    "disco": ["pointUR", "pointUR", "pointDL", "pointDL"],
    "running": ["run1", "run2"],
    "kicks": ["kickR", "bounce", "kickL", "bounce"],
    "star": ["bounce", "star"],
    "hips": ["hips1", "hips2"],
    "wave": ["wave1", "wave2"],
}

W_UNITS = 16.0       # sprite width in units (arms out reach +-7)


def sprite_size(h: int) -> tuple[int, int]:
    return max(8, round(h * W_UNITS / 24) | 1), h


def worker(pose: str, h: int, vest: str = "lime", frame: int = 0, flip: bool = False,
           hat: bool = True) -> Image.Image:
    p = P[pose]
    w, _ = sprite_size(h)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    s = h / 24.0
    cx = (w - 1) / 2
    dy = p.get("dy", 0.0)
    lean = p.get("lean", 0.0)
    fx = -1 if flip else 1

    def X(u):
        return cx + fx * u * s

    def Y(u):
        return u * s

    lw = max(1, round(1.6 * s))          # limb width
    body, edge = VESTS[vest]

    sh_y, hip_y = 7.5 + dy, 14 + dy
    shL, shR = (-2.2 + lean, sh_y), (2.2 + lean, sh_y)
    hipL, hipR = (-1.2, hip_y), (1.2, hip_y)

    def seg(a, b, col):
        d.line([X(a[0]), Y(a[1]), X(b[0]), Y(b[1])], fill=col, width=lw)

    def limb(root, pts, col, col_end, end_px):
        e = (root[0] + pts[0][0], root[1] + pts[0][1])
        f = (root[0] + pts[1][0], root[1] + pts[1][1])
        seg(root, e, col)
        seg(e, f, col)
        r = max(0, end_px)
        d.rectangle([X(f[0]) - r / 2, Y(f[1]) - r / 2, X(f[0]) + r / 2, Y(f[1]) + r / 2], fill=col_end)
        return f

    # legs (behind), boots
    for root, key in ((hipL, "ll"), (hipR, "lr")):
        foot = limb(root, p[key], PANTS, BOOT, max(1, round(1.4 * s)))
        bx, by = X(foot[0]), Y(foot[1])
        side = -1 if root is hipL else 1
        d.rectangle([min(bx, bx + side * fx * 1.6 * s), by - 0.7 * s, max(bx, bx + side * fx * 1.6 * s), by + 0.4 * s],
                    fill=BOOT)
    # torso: shirt, then vest panels over it
    torso = [X(shL[0] - 0.4), Y(sh_y), X(shR[0] + 0.4), Y(sh_y), X(hipR[0] + 0.6), Y(hip_y + 0.6),
             X(hipL[0] - 0.6), Y(hip_y + 0.6)]
    sweater = vest == "sweater"
    shirt = body if sweater else SHIRT
    d.polygon(torso, fill=shirt)
    belt_y = Y(hip_y - 0.2)
    d.line([X(hipL[0] - 0.6), belt_y, X(hipR[0] + 0.6), belt_y], fill=PANTS_D, width=max(1, round(0.6 * s)))
    vest_poly = [X(shL[0] - 0.4), Y(sh_y), X(lean - 0.5), Y(sh_y), X(-0.3), Y(hip_y - 0.6),
                 X(hipL[0] - 0.6), Y(hip_y - 0.6)]
    vest_poly2 = [X(lean + 0.5), Y(sh_y), X(shR[0] + 0.4), Y(sh_y), X(hipR[0] + 0.6), Y(hip_y - 0.6),
                  X(0.3), Y(hip_y - 0.6)]
    if not sweater:
        for poly in (vest_poly, vest_poly2):
            d.polygon(poly, fill=body, outline=edge if h >= 30 else None)
    else:     # sweater: a white zig-zag band between two green bands, a green collar
        yb = sh_y + 3.4
        x0, x1 = X(shL[0] - 0.2), X(shR[0] + 0.2)
        lo, hi = min(x0, x1), max(x0, x1)
        lw_ = max(1, round(0.5 * s))
        d.line([lo, Y(yb - 1.2), hi, Y(yb - 1.2)], fill=edge, width=lw_)
        d.line([lo, Y(yb + 1.2), hi, Y(yb + 1.2)], fill=edge, width=lw_)
        xx = lo
        while xx < hi:
            d.point((round(xx), round(Y(yb) + (1 if int(xx) % 2 else -1) * (0 if h < 30 else 1))), fill=SWEATER_W)
            xx += 1
        d.line([X(lean - 1), Y(sh_y), X(lean + 1), Y(sh_y)], fill=edge, width=lw_)
    # reflective stripes: one band across the middle (two on tall sprites)
    bands = () if sweater else ((sh_y + 3.6, sh_y + 5.2) if h >= 30 else (sh_y + 4.0,))
    for by in bands:
        d.line([X(shL[0] - 0.3 + lean * (1 - (by - sh_y) / 6.5)), Y(by), X(-0.4), Y(by)], fill=STRIPE,
               width=max(1, round(0.6 * s)))
        d.line([X(0.4), Y(by), X(shR[0] + 0.3 + lean * (1 - (by - sh_y) / 6.5)), Y(by)], fill=STRIPE,
               width=max(1, round(0.6 * s)))
    if vest == "gold":       # sequins sparkle: a few white points that move with the frame number
        pts = [(x, y) for x in range(w) for y in range(h) if im.getpixel((x, y))[:3] == body]
        for i, (x, y) in enumerate(pts):
            if (x * 7 + y * 13 + frame * 5) % 11 == 0:
                im.putpixel((x, y), (255, 255, 230, 255))
            elif (x * 3 + y * 5 + frame) % 9 == 0:
                im.putpixel((x, y), edge + (255,))
    # arms (in front): shirt sleeves, hands
    for root, key in ((shL, "al"), (shR, "ar")):
        limb(root, p[key], shirt, SKIN, max(1, round(1.4 * s)))
    # neck + head
    head_c = (lean * 1.1, sh_y - 3.2)
    hr = 2.3
    d.rectangle([X(lean) - 0.5 * s, Y(sh_y - 1.2), X(lean) + 0.5 * s, Y(sh_y)], fill=SKIN_D)
    d.ellipse([X(head_c[0]) - hr * s, Y(head_c[1] - hr), X(head_c[0]) + hr * s, Y(head_c[1] + hr)], fill=SKIN)
    # eyes + smile on tall sprites
    if h >= 30:
        ey = Y(head_c[1] + 0.1)
        for ex in (-0.9, 0.9):
            d.point((round(X(head_c[0] + ex)), round(ey)), fill=EYE)
        my = round(Y(head_c[1] + 1.4))
        d.line([X(head_c[0] - 0.5), my, X(head_c[0] + 0.5), my], fill=(200, 80, 70))
    else:
        d.point((round(X(head_c[0] + 0.8)), round(Y(head_c[1] + 0.2))), fill=EYE)
        d.point((round(X(head_c[0] - 0.8)), round(Y(head_c[1] + 0.2))), fill=EYE)
    if hat:      # hard hat: dome + brim, a ridge highlight
        top = head_c[1] - hr - 0.9
        d.pieslice([X(head_c[0]) - (hr + 0.3) * s, Y(top), X(head_c[0]) + (hr + 0.3) * s,
                    Y(top + 2 * (hr + 0.3))], 180, 360, fill=HAT)
        bry = Y(top + hr + 0.3)
        brim = hr + (1.2 if h >= 30 else 0.5)
        d.rectangle([X(head_c[0]) - brim * s, bry, X(head_c[0]) + brim * s,
                     bry + max(0, round(0.5 * s) - 1)], fill=HAT_D)
        if h >= 30:
            d.line([X(head_c[0]), Y(top + 0.3), X(head_c[0]), bry - 1], fill=(255, 190, 80))
    # pin the full box (matrix_scenes crops to the visible pixels; alpha 1 is dropped as 'off' after the crop),
    # so every pose shares one centre and the figure doesn't jump between poses
    for xy in ((0, 0), (w - 1, h - 1)):
        if im.getpixel(xy)[3] == 0:
            im.putpixel(xy, (0, 0, 0, 1))
    return im


def pin(im):
    """Keep a drawing's full box through matrix_scenes' crop (alpha-1 corners turn 'off' after the crop)."""
    for xy in ((0, 0), (im.width - 1, im.height - 1)):
        if im.getpixel(xy)[3] == 0:
            im.putpixel(xy, (0, 0, 0, 1))


def coffee(h: int, frame: int = 0) -> Image.Image:
    """A white coffee cup with a wisp of steam (frame 0/1 = the steam sways), sized for an h-tall worker."""
    s = h / 24.0
    cw, ch = max(3, round(2.8 * s)), max(3, round(2.6 * s))
    sh = max(3, round(3 * s))
    im = Image.new("RGBA", (cw + 2, ch + sh), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rectangle([0, sh, cw - 1, sh + ch - 1], fill=(240, 240, 240, 255))
    d.point((cw, sh + 1), fill=(240, 240, 240, 255))                  # handle
    d.line([0, sh, cw - 1, sh], fill=(110, 60, 30, 255))              # coffee
    for i in range(sh - 1):
        x = cw // 2 + ((i + frame) % 2 if sh > 3 else 0) - (1 if (i // 2 + frame) % 2 else 0)
        d.point((max(0, min(cw, x)), i), fill=(170, 170, 185, 255))
    pin(im)
    return im


def vest_icon(h: int, vest: str, frame: int = 0) -> Image.Image:
    """A thrown vest (crumpled, flying): a V shape with the stripe."""
    w = max(5, round(h * 1.2)) | 1
    body, edge = VESTS[vest]
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.polygon([(0, 0), (w // 2 - 1, h - 1), (w // 2 + 1, h - 1), (w - 1, 0), (w - 1, h - 1), (0, h - 1)], fill=body)
    if h >= 4:
        d.line([0, h * 0.6, w - 1, h * 0.6], fill=STRIPE)
    if vest == "sweater":
        d.line([0, h * 0.5, w - 1, h * 0.5], fill=SWEATER_W)
    if vest == "gold":
        for x in range(w):
            if (x + frame) % 3 == 0:
                im.putpixel((x, min(h - 1, (x * 5 + frame) % h)), (255, 255, 230, 255))
    return im


if __name__ == "__main__":
    out = sys.argv[1]
    h = int(sys.argv[sys.argv.index("--h") + 1]) if "--h" in sys.argv else 38
    names = list(P)
    w, _ = sprite_size(h)
    vests = list(VESTS)
    cols = 7
    rows = math.ceil(len(names) / cols)
    sheet = Image.new("RGB", (cols * (w + 2), rows * (h + 2)), (10, 10, 30))
    for i, n in enumerate(names):
        sheet.paste(worker(n, h, vests[i % len(vests)], frame=i), ((i % cols) * (w + 2), (i // cols) * (h + 2)),
                    worker(n, h, vests[i % len(vests)], frame=i))
    sheet = sheet.resize((sheet.width * 8, sheet.height * 8), Image.NEAREST)
    sheet.save(out)
    print(out, sheet.size)

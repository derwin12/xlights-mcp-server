"""The five-piece 8-bit band for Aerosmith 'Dream On' (v4, user 2026-12-23: animated versions of the 8-bit band pictures).

Our own drawings, posed limb by limb; the user's reference pictures only gave the outfits. Black clothes are lifted to
slate / plum (black is an unlit LED) and every figure has a dark outline so it stands off the neon bands.

    singer  long brown hair with gold streaks, violet shades, white suit with gold trim, dark waistcoat, violet beads;
            mic stand with scarves that swing from side to side
    lead    black hair, red sleeveless shirt, single-cut guitar          rhythm  short sandy hair, brown jacket, offset guitar
    bass    long blond hair, red shirt, dark jacket, long-neck bass      drums   spiky dark hair, goatee, vest, sticks (kit apart)

    member_im(who, pose, way)   34x36 figure (drummer behind the kit: 44x34); way None = own outfit, 0.. = pop-art colours
"""

from PIL import Image, ImageDraw
import numpy as np

from dream_common import ACID, AQUA, FUCH, HOT, INK, PURP, SUN, TANG, VIO, WHITE, drum_steps, steps

SKIN, SKIN_D = (250, 190, 158), (222, 146, 112)
GOLD, SILVER, SHADE, RED, SLATE, PLUM = (240, 176, 40), (222, 224, 236), (110, 90, 190), (240, 28, 36), (92, 92, 140), (84, 62, 120)
LOOK = {
    "singer": dict(hair=(122, 72, 46), lite=GOLD, top=SILVER, vest=PLUM, sleeve=SILVER, trs=(236, 236, 244), boot=PLUM, gtr=None),
    "lead": dict(hair=(74, 70, 116), lite=(226, 228, 240), top=RED, vest=(255, 70, 70), sleeve=None, trs=SLATE, boot=(140, 140, 180), gtr=(74, 58, 138)),
    "bass": dict(hair=(255, 190, 50), lite=(255, 226, 120), top=RED, vest=SLATE, sleeve=SLATE, trs=(80, 80, 130), boot=(140, 140, 180), gtr=(255, 150, 40)),
    "drums": dict(hair=(130, 92, 76), lite=(176, 130, 104), top=(84, 90, 140), vest=(84, 90, 140), sleeve=None, trs=(110, 120, 150), boot=SLATE, gtr=None),
    "rhythm": dict(hair=(240, 160, 50), lite=(255, 200, 90), top=(90, 84, 120), vest=(150, 84, 40), sleeve=(150, 84, 40), trs=(210, 150, 80), boot=(150, 84, 40), gtr=(196, 160, 255)),
}
BAND = ("singer", "lead", "bass", "rhythm", "drums")
# pop-art: hair, light, top, waistcoat / sleeves, trousers, boots, guitar, skin
POP = [(VIO, WHITE, ACID, FUCH, SUN, AQUA, TANG, (255, 160, 215)), (TANG, SUN, FUCH, AQUA, ACID, WHITE, HOT, (160, 240, 255)),
       (FUCH, WHITE, AQUA, VIO, HOT, SUN, ACID, (255, 240, 130)), (ACID, SUN, HOT, TANG, VIO, AQUA, PURP, (255, 196, 140))]
FW, FH = 34, 36
KW, KH = 44, 34


def _look(who, way):
    c = dict(LOOK[who], skin=SKIN, skin_d=SKIN_D)
    if way == "old":                                                # the mirror shows the years
        c.update(hair=(206, 210, 226), lite=WHITE)
    elif way is not None:
        h, l, t, v, r, b, g, s = POP[way % len(POP)]
        c.update(hair=h, lite=l, top=t, vest=v, trs=r, boot=b, skin=s, skin_d=tuple(int(x * 0.8) for x in s))
        c["sleeve"] = v if c["sleeve"] else None
        c["gtr"] = g if c["gtr"] else None
    return c


def _outline(im):
    a = np.array(im)
    on = np.pad(a[..., 3] > 0, 1)
    grow = on.copy()
    for dx in (-1, 0, 1):
        for dy in (-1, 0, 1):
            grow |= np.roll(np.roll(on, dy, 0), dx, 1)
    a[(grow & ~on)[1:-1, 1:-1]] = INK + (255,)
    return Image.fromarray(a)


class _Pen:
    def __init__(self, w, h):
        self.im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        self.d = ImageDraw.Draw(self.im)

    def r(self, x0, y0, x1, y1, c):
        self.d.rectangle([x0, y0, x1, y1], fill=tuple(c) + (255,))

    def ln(self, pts, c, w=1):
        self.d.line(pts, fill=tuple(c) + (255,), width=w)

    def limb(self, pts, c, w=2):
        """A blocky arm or leg: square steps along the line, no thin diagonals."""
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            n = max(abs(x1 - x0), abs(y1 - y0), 1)
            for k in range(n + 1):
                x, y = round(x0 + (x1 - x0) * k / n), round(y0 + (y1 - y0) * k / n)
                self.r(x, y, x + w - 1, y + w - 1 if w < 3 else y + 1, c)


def head(p, who, c, x, y, sing=0, blink=False):
    """x, y = top left of the 7-wide face. sing 0 closed / 1 open / 2 shout."""
    H, L, S, D = c["hair"], c["lite"], c["skin"], c["skin_d"]
    long_ = who in ("singer", "lead", "bass")
    if long_:
        n = {"singer": 12, "lead": 10, "bass": 11}[who]
        p.r(x - 1, y + 1, x + 7, y + n - 1, H)
        p.r(x - 2, y + 4, x - 1, y + n - 2, H)
        p.r(x + 7, y + 4, x + 8, y + n - 2, H)
    p.r(x, y - 1, x + 6, y + 2, H)
    p.r(x + 1, y - 2, x + 5, y - 2, H)
    p.r(x + 1, y + 2, x + 5, y + 8, S)
    p.r(x, y + 3, x + 6, y + 6, S)
    p.r(x + 4, y + 2, x + 5, y + 8, D)
    p.r(x + 6, y + 3, x + 6, y + 6, D)
    p.r(x + 2, y + 9, x + 4, y + 9, D)
    eye = (40, 24, 70)
    if who == "singer":
        for q in ((x + 1, y - 1), (x + 5, y - 2), (x - 1, y + 3), (x - 2, y + 7), (x + 7, y + 6), (x + 8, y + 9), (x - 1, y + 9)):
            p.r(*q, *q, L)
        p.r(x + 3, y - 2, x + 3, y + 1, L)
        p.r(x, y + 3, x + 2, y + 4, SHADE)
        p.r(x + 4, y + 3, x + 6, y + 4, SHADE)
        p.r(x + 3, y + 3, x + 3, y + 3, GOLD)
    else:
        if who == "lead":
            p.r(x, y + 1, x + 2, y + 3, H)
            p.r(x + 6, y + 1, x + 6, y + 4, H)
            p.r(x + 1, y - 1, x + 2, y + 1, L)                       # the silver streak
            p.r(x, y + 1, x + 1, y + 3, L)
        elif who == "bass":
            p.r(x, y + 2, x + 1, y + 7, H)
            p.r(x + 5, y + 2, x + 6, y + 7, H)
            p.r(x + 2, y - 2, x + 3, y - 1, L)
        elif who == "drums":
            for q in (0, 2, 4, 6):
                p.r(x + q, y - 3, x + q, y - 1, H)
            p.r(x + 2, y + 8, x + 4, y + 8, H)
        else:
            p.r(x, y + 1, x + 1, y + 3, H)
            p.r(x + 3, y - 2, x + 5, y - 1, L)
        if not blink:
            p.r(x + 1 + (who == "bass"), y + 4, x + 1 + (who == "bass"), y + 4, eye)
            p.r(x + 5 - (who == "bass"), y + 4, x + 5 - (who == "bass"), y + 4, eye)
    if sing:
        p.r(x + 2, y + 6, x + 4, y + 6 + sing - 1 + (sing == 2), (190, 24, 60))
        if sing == 2:
            p.r(x + 2, y + 6, x + 4, y + 6, WHITE)


def body(p, who, c, x, y, h=11):
    """Torso, 9 wide, top left x, y."""
    p.r(x, y, x + 8, y + h - 1, c["top"])
    if who == "singer":
        p.r(x, y, x + 1, y + h - 1, c["vest"])
        p.r(x + 7, y, x + 8, y + h - 1, c["vest"])
        for q in ((2, 1), (3, 2), (4, 4), (5, 2), (6, 1), (3, 4), (5, 4)):
            p.r(x + q[0], y + q[1], x + q[0], y + q[1], PURP if q[1] < 3 else VIO)
        p.r(x + 2, y + h - 1, x + 6, y + h - 1, GOLD)
    elif who == "lead":
        p.r(x + 5, y, x + 8, y + h - 1, tuple(int(v * 0.8) for v in c["top"]))
        p.r(x + 3, y, x + 5, y + 3, c["skin"])
        p.r(x + 4, y + 3, x + 4, y + 3, GOLD)
    elif who in ("bass", "rhythm"):
        p.r(x, y, x + 1 + (who == "rhythm"), y + h - 1, c["vest"])
        p.r(x + 7 - (who == "rhythm"), y, x + 8, y + h - 1, c["vest"])
        p.r(x + 3, y + h - 1, x + 5, y + h - 1, (200, 200, 220))
    else:
        p.r(x + 3, y, x + 5, y + 1, c["skin"])
        p.r(x + 4, y + 2, x + 4, y + 2, SILVER)


def legs(p, who, c, pose, x, y):
    """Hips at x (9 wide), y; feet on row FH-2 unless jumping."""
    T, B = c["trs"], c["boot"]
    f = FH - 3
    if pose == "jump":
        p.limb([(x, y), (x - 5, y + 4), (x - 7, y + 6)], T, 4)
        p.limb([(x + 5, y), (x + 10, y + 3), (x + 13, y + 2)], T, 4)
        p.r(x - 9, y + 7, x - 4, y + 8, B)
        p.r(x + 16, y + 1, x + 18, y + 5, B)
        return
    l, r = {"lunge": (-8, 8), "wide": (-4, 4), "lean": (-3, 5), "up": (-1, 1), "kick": (0, 9)}.get(pose, (-2, 2))
    p.limb([(x, y), (x + l, f - 1)], T, 4)
    if pose == "kick":
        p.limb([(x + 5, y), (x + 9, y + 3), (x + 14, y + 2)], T, 4)
        p.r(x + 17, y - 1, x + 19, y + 3, B)
    else:
        p.limb([(x + 5, y), (x + 5 + r, f - 1)], T, 4)
        p.r(x + 5 + r, f, x + 10 + r, f + 1, B)
    p.r(x + l - 1, f, x + l + 4, f + 1, B)
    if who == "singer":                                             # gold knee bands and flared hems
        k = (y + f) // 2
        p.r(x + round(l * 0.5), k, x + round(l * 0.5) + 3, k + 1, GOLD)
        p.r(x + l - 1, f - 2, x + l + 4, f - 1, T)
        p.r(x + l + 3, f - 3, x + l + 3, f - 1, GOLD)
        if pose != "kick":
            p.r(x + 5 + round(r * 0.5), k, x + 8 + round(r * 0.5), k + 1, GOLD)
            p.r(x + 5 + r, f - 2, x + 10 + r, f - 1, T)
            p.r(x + 6 + r, f - 3, x + 6 + r, f - 1, GOLD)


SCARF = (TANG, GOLD, FUCH)                                         # gold and orange, as in the band photo
CREAM, MAPLE, PICKUP = (255, 236, 180), (255, 190, 96), (120, 110, 150)


def mic_stand(p, x0, y0, x1, y1, sway):
    """The stand from the foot x0,y0 to the mic x1,y1; three scarves blow to the side of sway (-2..2)."""
    p.ln([(x0, y0), (x1, y1)], SILVER, 1)
    if y0 >= FH - 4:
        p.r(x0 - 2, y0, x0 + 2, y0, SILVER)
    for k, col in enumerate(SCARF):
        ax, ay = x1 + (x0 - x1) * (0.16 + 0.05 * k), y1 + (y0 - y1) * (0.16 + 0.05 * k)
        n = 16 - 2 * k
        for i in range(n):
            u = i / n
            px = round(ax + (abs(x1 - x0) > 9) * 3 + sway * 2.6 * u + (k - 1) * 1.4 * u + (0.8 if (i // 2 + k) % 2 else 0))
            py = round(ay + i * (1 - 0.13 * abs(sway)))
            p.r(px, py, px + (i > 2), py, col)
    p.r(x1 - 1, y1 - 1, x1 + 1, y1 + 1, (200, 200, 230))


def guitar(p, who, c, gx, gy, nx, ny):
    """Body centre gx, gy; head nx, ny."""
    edge = CREAM if who == "lead" else INK
    p.ln([(gx, gy), (nx, ny)], (150, 84, 66), 2)
    p.ln([(gx, gy - 1), (nx, ny - 1)], (240, 230, 200), 1)
    p.r(nx - 1, ny - 2, nx + 1 + (who == "bass"), ny, MAPLE if who == "rhythm" else c["gtr"])
    if who == "rhythm":                                             # two horns, white guard, three pick-ups
        p.d.ellipse([gx - 8, gy - 3, gx, gy + 5], fill=c["gtr"] + (255,))
        p.r(gx - 4, gy - 2, gx + 3, gy + 3, c["gtr"])
        p.r(gx + 2, gy - 4, gx + 5, gy - 3, c["gtr"])
        p.r(gx + 2, gy + 3, gx + 5, gy + 4, c["gtr"])
        p.r(gx - 4, gy, gx + 3, gy + 2, WHITE)
        for x in (gx - 3, gx - 1, gx + 1):
            p.r(x, gy, x, gy + 1, PICKUP)
        return
    p.d.ellipse([gx - 9, gy - 4, gx + 1, gy + 6], fill=edge + (255,))
    p.d.ellipse([gx - 4, gy - 5, gx + 5, gy + 4], fill=edge + (255,))
    p.d.ellipse([gx - 8, gy - 3, gx, gy + 5], fill=c["gtr"] + (255,))
    p.d.ellipse([gx - 3, gy - 4, gx + 4, gy + 3], fill=c["gtr"] + (255,))
    if who == "bass":                                               # sunburst: a light middle, dark waist
        p.r(gx - 6, gy, gx - 2, gy + 2, (255, 214, 90))
        p.r(gx, gy - 2, gx + 2, gy, (255, 214, 90))
        p.r(gx - 3, gy, gx - 3, gy + 2, INK)
        p.r(gx + 1, gy - 1, gx + 1, gy + 1, INK)
    else:
        p.r(gx - 2, gy + 1, gx, gy + 2, CREAM)
        p.r(gx - 4, gy - 1, gx - 4, gy + 1, SILVER)
        p.r(gx + 1, gy - 2, gx + 1, gy, SILVER)
        p.r(gx - 7, gy + 2, gx - 6, gy + 3, GOLD)


def arm(p, c, pts):
    """Shoulder .. hand: sleeve or bare, the last two pixels are the hand."""
    p.limb(pts, c["sleeve"] or c["skin"], 2)
    x, y = pts[-1]
    p.r(x, y, x + 1, y + 1, c["skin"])


def member_im(who, pose, way=None, sing=0, sway=0):
    """singer: sing / point / tilt (stand lifted sideways) / arms / kick / scream;
    guitars: dn / up / wind / lean / jump / walk; drums: see drummer_im."""
    if who == "drums":
        return drummer_im(pose, way)
    c = _look(who, way)
    p = _Pen(FW, FH)
    if who == "singer":
        bx, by = 12, 13
        hx, hy = {"scream": (11, 5), "lunge": (11, 5), "tilt": (14, 4)}.get(pose, (13, 4))
        if pose == "scream":
            bx = 12
        legs(p, who, c, {"scream": "lunge", "lunge": "lunge", "point": "wide", "arms": "wide", "tilt": "lean", "kick": "kick"}.get(pose, "stand"), bx, by + 10)
        body(p, who, c, bx, by)
        head(p, who, c, hx, hy, sing)
        L, R = (bx - 2, by + 1), (bx + 9, by + 1)                    # shoulders
        if pose == "tilt":                                           # the stand swung up over his shoulder
            mic_stand(p, 31, 3, 9, 12, sway)
            arm(p, c, [L, (bx - 5, by + 3), (bx - 3, by - 1)])
            arm(p, c, [R, (bx + 11, by + 2), (bx + 12, by - 5)])
        elif pose == "arms":
            mic_stand(p, 16, FH - 3, 16, 14, sway)
            arm(p, c, [L, (bx - 7, by - 1), (bx - 10, by - 7)])
            arm(p, c, [R, (bx + 14, by - 1), (bx + 17, by - 7)])
        elif pose == "point":
            mic_stand(p, 7, FH - 3, 12, 13, sway)
            arm(p, c, [L, (bx - 5, by + 5), (bx - 2, by + 3)])
            arm(p, c, [R, (bx + 14, by - 2), (bx + 18, by - 7)])
        elif pose in ("scream", "lunge"):
            mic_stand(p, 2, FH - 3, 14, 15, sway / 3)
            arm(p, c, [L, (bx - 5, by + 5), (bx - 1, by + 3)])
            arm(p, c, [R, (bx + 12, by + 4), (bx + 4, by + 3)])
        else:
            mic_stand(p, 11, FH - 3, 16, 14, sway)
            arm(p, c, [L, (bx - 5, by + 6), (bx, by + 5)])
            arm(p, c, [R, (bx + 11, by + 6), (bx + 3, by + 5)])
        return _outline(p.im)
    dy = {"jump": -3, "up": 0}.get(pose, 0)
    bx, by = 12 - (pose == "lean"), 13 + dy
    hx, hy = {"lean": (9, 5), "jump": (13, 2)}.get(pose, (13, 4 + dy))
    if pose == "nod":
        hy += 1
    legs(p, who, c, {"wind": "wide", "dn": "wide", "wind2": "wide", "lean": "lean", "jump": "jump"}.get(pose, "stand"), bx, by + 10)
    body(p, who, c, bx, by)
    head(p, who, c, hx, hy, 1 if pose in ("wind", "jump", "lean") and not sing else sing, blink=pose == "lean")
    gx, gy = bx + 3, by + 10
    nx, ny = {"lean": (27, 4), "jump": (30, 6), "up": (31, 13), "nod": (31, 14), "wind2": (31, 12)}.get(pose, (29, 9))
    guitar(p, who, c, gx, gy, nx, ny)
    mx, my = (gx * 2 + nx * 3) // 5, (gy * 2 + ny * 3) // 5
    arm(p, c, [(bx + 9, by + 1), (bx + 11, by + 3), (mx, my)])
    L = (bx - 2, by + 1)
    if pose == "wind":
        arm(p, c, [L, (bx - 6, by - 4), (bx - 7, by - 11)])
    elif pose == "wind2":
        arm(p, c, [L, (bx - 7, by + 2), (bx - 11, by + 3)])
    elif pose in ("up", "nod"):
        arm(p, c, [L, (bx - 4, by + 4), (gx - 3, gy - 3)])
    else:
        arm(p, c, [L, (bx - 5, by + 6), (gx - 3, gy + 3)])
    return _outline(p.im)


def drummer_im(hit, way=None):
    """hit = letters of what sounds now: l / r stick down (left / right), k kick, c cymbal crash; '' = sticks up."""
    c = _look("drums", way)
    p = _Pen(KW, KH)
    kit, rim, skin = (RED, SILVER, (244, 240, 230)) if way is None else (POP[way % 4][6], WHITE, (244, 240, 230))
    bx, by = 18, 12
    body(p, "drums", c, bx, by, 9)
    head(p, "drums", c, bx + 1, 3 + ("k" in hit or "c" in hit), 1 if "c" in hit else 0)
    # cymbals on stands
    for x, side in ((5, "l"), (38, "r")):
        y = 9 + (2 if "c" in hit and side == "r" else 0)
        p.r(x, y, x, KH - 2, SILVER)
        col = WHITE if "c" in hit else GOLD
        p.r(x - 5, y, x + 5, y, col)
        p.r(x - 2, y - 1, x + 2, y - 1, col)
        if "c" in hit:
            for dx in (-5, 0, 5):
                p.r(x + dx, y - 4, x + dx, y - 3, SUN)
    # arms and sticks
    for side, sx, ex, tx in (("l", bx - 2, 11, 10), ("r", bx + 9, 30, 33)):
        if side in hit or ("c" in hit and side == "r"):
            ty = 11 if ("c" in hit and side == "r") else 19
            arm(p, c, [(sx, by + 1), (ex, by + 5)])
            p.ln([(ex + (side == "r"), by + 5), (tx + (3 if side == "r" else -2), ty)], (255, 220, 150), 1)
        else:
            arm(p, c, [(sx, by + 1), (ex, by - 4)])
            p.ln([(ex + (side == "r"), by - 5), (tx + (3 if side == "r" else -2), 0)], (255, 220, 150), 1)
    # snare, tom, bass drum
    for x0, x1, on in ((6, 15, "l" in hit), (28, 37, "r" in hit)):
        p.r(x0, 21, x1, 28, kit)
        p.r(x0, 20, x1, 21, WHITE if on else rim)
        p.r(x0, 28, x1, 28, rim)
    p.r(8, 29, 8, 32, SILVER)
    p.r(35, 29, 35, 32, SILVER)
    r = 9 if "k" in hit else 8
    p.d.ellipse([22 - r, 24 - r, 22 + r - 1, 24 + r - 1], fill=kit + (255,))
    p.d.ellipse([22 - r + 2, 24 - r + 2, 22 + r - 3, 24 + r - 3], fill=(SUN if "k" in hit else skin) + (255,))
    p.d.ellipse([20, 22, 23, 25], fill=(HOT if "k" in hit else kit) + (255,))
    return _outline(p.im)


def tall_im(who, k, way=None, sing=0, strung=True):
    """Slim upright 18x40 figures for the mega trees (half a tree wide): the singer at the mic / a guitarist, neck up."""
    c = _look(who, way)
    p = _Pen(18, 40)
    p.d.rectangle([0, 0, 0, 0], fill=(0, 0, 0, 0))
    b = k % 2
    y = 4 + b
    sp = (0, 1, 0, 2)[k % 4]
    p.limb([(4, 25), (3 - sp, 35)], c["trs"], 4)
    p.limb([(9, 25), (10 + sp, 35)], c["trs"], 4)
    p.r(2 - sp, 37, 7 - sp, 38, c["boot"])
    p.r(10 + sp, 37, 15 + sp, 38, c["boot"])
    if who == "singer":
        for x in (3 - sp // 2, 10 + sp // 2):
            p.r(x, 30, x + 3, 31, GOLD)
    body(p, who, c, 4, y + 10, 26 - y - 10)
    head(p, who, c, 5, y, sing if who == "singer" else int(k % 4 == 3))
    if who == "singer":
        s = (-1, 1)[b]
        p.ln([(8, 38), (8, y + 12)], SILVER, 1)
        for j, col in enumerate(SCARF):
            for i in range(14 - 2 * j):
                x = round(8 + s * (i * 0.42) + (j - 1) * 0.12 * i)
                p.r(x, y + 14 + j + i, x + 1, y + 14 + j + i, col)
        p.r(7, y + 10, 9, y + 12, (200, 200, 230))
        if k % 4 == 2:
            arm(p, c, [(13, y + 11), (15, y + 6), (15, 1)])
        else:
            arm(p, c, [(13, y + 11), (14, y + 15), (10, y + 14)])
        arm(p, c, [(2, y + 11), (1, y + 15), (6, y + 14)])
    elif not strung:                                                # the arms only: tree_im draws the guitar at LED size
        arm(p, c, [(13, y + 11), (14, y + 14), (13, y + 11)])
        if k % 4 == 0:
            arm(p, c, [(2, y + 11), (0, y + 5), (0, 1)])
        else:
            arm(p, c, [(2, y + 11), (0, 21), (1, 24)])
    else:
        p.ln([(8, 24), (15, 7)], (190, 116, 56), 2)
        p.r(14, 3, 16, 6, MAPLE if who == "rhythm" else c["gtr"])
        if who == "lead":
            p.d.ellipse([0, 20, 10, 31], fill=CREAM + (255,))
            p.d.ellipse([4, 18, 13, 27], fill=CREAM + (255,))
        p.d.ellipse([1, 21, 9, 30], fill=c["gtr"] + (255,))
        p.d.ellipse([5, 19, 12, 26], fill=c["gtr"] + (255,))
        if who == "rhythm":
            p.r(3, 18, 5, 20, c["gtr"])                              # the two horns
            p.r(11, 22, 13, 24, c["gtr"])
            p.d.polygon([(6, 21), (10, 22), (9, 27), (5, 27)], fill=WHITE + (255,))
            for v in (22, 24, 26):
                p.r(6, v, 8, v, PICKUP)
        elif who == "bass":
            p.r(3, 24, 6, 27, (255, 214, 90))
            p.r(7, 21, 9, 23, (255, 214, 90))
            p.r(5, 24, 7, 24, INK)
            p.r(8, 22, 9, 22, INK)
        else:
            p.r(8, 23, 9, 25, CREAM)
            p.r(4, 25, 6, 25, SILVER)
            p.r(7, 21, 9, 21, SILVER)
            p.r(3, 27, 4, 28, GOLD)
        arm(p, c, [(13, y + 11), (15, y + 14), (13, y + 9)])
        if k % 4 == 0:
            arm(p, c, [(2, y + 11), (0, y + 5), (0, 1)])
        else:
            arm(p, c, [(2, y + 11), (0, 22), (4, 25 + 2 * b)])
    return _outline(p.im)


# ---------------------------------------------------------------- putting them in a story
def put(s, im, name, f=1.0, fy=1.0, flip=False):
    """Register a figure as a picture of the story; returns its key."""
    if flip:
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
    w, h = max(1, round(im.width * f)), max(1, round(im.height * f * fy))
    return s.drawn(f"dream_{name}_{w}x{h}{'f' if flip else ''}", w, h,
                   lambda d, cv: cv.paste(im.resize((w, h), Image.NEAREST), (0, 0)))


def member(s, who, pose, way=None, f=1.0, sing=0, sway=0, flip=False):
    return put(s, member_im(who, pose, way, sing, sway), f"bd_{who}_{pose or 'rest'}{'' if way is None else way if way == 'old' else way % len(POP)}_{sing}{sway + 2}", f, 1.0, flip)


def sung(s, t):
    """How wide the singer's mouth is at t: 0 closed, 1 singing, 2 a held or shouted word."""
    for _, a, e in s.cues.words:
        if a - 0.05 <= t < (e or a + 0.3):
            return 2 if (e or a) - a > 0.9 else 1
    return 0


GTR = ("dn", "up", "nod", "up")                                     # playing quietly
ROCK = ("wind", "dn", "lean", "up", "jump", "dn", "wind2", "nod")    # the loud parts
MIC = ("sing", "point", "lunge", "tilt")
FRONT = ("lunge", "point", "lunge", "tilt", "arms", "lunge", "kick", "tilt")


def act(s, a, b, who, x, poses=None, ways=(None,), div=1, f=1.0, top=None, z=20, flip=False, every=1, fade=0.0, start=0):
    """One member on stage from a to b. top = y of the figure's top edge (default: feet on the floor). ways = outfits in
    turn, a new one every `every` steps. The singer's mouth follows the sung words, the drummer the drum stem."""
    if who == "drums":
        st = drum_steps(s.cues, a, b, 4)
    else:
        poses = poses or (MIC if who == "singer" else GTR)
        st = [(p, q, poses[(k + start) % len(poses)]) for k, (p, q) in enumerate(steps(s.cues, a, b, div))]
    for k, (p, q, pose) in enumerate(st):
        n = k // every if who != "drums" else int((p - a) / 0.754) // every
        way = ways[n % len(ways)]
        key = member(s, who, pose, way, f, sung(s, (p + q) / 2) if who == "singer" else 0,
                     (-2, 1, 2, -1)[k % 4] if who == "singer" else 0, flip)
        h = s.size(key)[1]
        s.pic(key, p, q, x, (s.H - h if top is None else top) + h / 2, z=z, fade_in=fade if fade and k == 0 else 0,
              fade_out=fade if fade and k == len(st) - 1 else 0)


def leave(s, who, x, t, secs=4.0, pose="dn", f=1.0, top=None, z=20, flip=False):
    """The last chord: he holds the pose and melts away (user 2026-12-23: "fade away the guitarists as we go to the outro")."""
    key = member(s, who, pose, None, f, 0, 0, flip)
    h = s.size(key)[1]
    s.pic(key, t, t + secs, x, (s.H - h if top is None else top) + h / 2, z=z, fade_out=secs - 0.4)


def stage(s, a, b, ways=(None,), div=2, z=20, hot=True, every=8, only=5):
    """The whole band on a 66-wide door: the drummer on his riser at the back, the others in front, cropped at the knee."""
    W = s.W
    if only > 4:
        act(s, a, b, "drums", W / 2, ways=ways, top=-1, z=z, every=every)
    for j, (who, x) in enumerate((("singer", 0.37), ("lead", 0.11), ("bass", 0.86), ("rhythm", 0.62))[:only]):
        act(s, a, b, who, W * x + 1, (FRONT if who == "singer" else ROCK) if hot else None, ways, div if who != "singer" else 1,
            top=13 + (who != "singer"), z=z + 2 + j, every=every, start=2 * j)


def bust(s, who, way=None, sing=0, f=1.0, bob=0):
    """Head and shoulders, 17x17, for the small screens."""
    im = member_im(who, "" if who == "drums" else "sing" if who == "singer" else "dn", way, sing)
    x0 = 14 if who == "drums" else 8
    im = im.crop((x0, 0, x0 + 17, 17))
    return put(s, im, f"bust_{who}{'' if way is None else way}_{sing}", f)


def art_note(s, col):
    """A small music note in one colour."""
    p = _Pen(6, 7)
    p.r(3, 0, 3, 5, col)
    p.r(4, 0, 5, 1, col)
    p.r(1, 4, 3, 6, col)
    return put(s, _outline(p.im), f"nt{col[0]}-{col[1]}-{col[2]}")


def tree_guitar(im, who, k, way):
    """The guitar on a full-height tree figure, drawn at LED size (user 2026-12-23: the stretched one "seems broken"): a wide
    bright body at the hip and one unbroken neck up to the shoulder. The lead plays the user's red guitar here: his dark one
    looks unlit on a tree."""
    from dream_common import GTR_RED
    c = _look(who, way)
    col = GTR_RED if who == "lead" and way is None else c["gtr"]
    w, h = im.size
    d = ImageDraw.Draw(im)
    X = lambda v: w / 2 + v                                          # noqa: E731  columns from the middle
    Y = lambda v: v * h                                              # noqa: E731
    dip = 0.055 + (0, 0.006, 0, 0.012)[k % 4]                       # slung low

    def blob(x, y, rx, ry, f):
        d.ellipse([X(x - rx), Y(y + dip - ry), X(x + rx) - 1, Y(y + dip + ry)], fill=tuple(f) + (255,))
    edge = CREAM if who == "lead" else INK
    for g, f in ((2, INK), (1, edge), (0, col)):
        blob(-3.0, 0.605, 4.8 + g, 0.088 + g * 0.017, f)
        blob(2.0, 0.555, 3.8 + g, 0.072 + g * 0.017, f)
    if who == "bass":
        blob(-3.0, 0.605, 2.4, 0.048, (255, 220, 100))
        blob(2.0, 0.555, 1.6, 0.034, (255, 220, 100))
    else:                                                            # one small white guard under the strings
        d.polygon([(X(-1.5), Y(0.615 + dip)), (X(3.6), Y(0.575 + dip)), (X(3), Y(0.61 + dip)), (X(-0.5), Y(0.65 + dip))], fill=WHITE + (255,))
    # The neck: ONE solid bar from the middle of the body to the headstock, same wood all the way. No frets across it and no hand
    # over it: on a tree they cut it in pieces (user 2026-12-23: "it looks like the neck of the guitar is broken").
    wood = (214, 104, 40)
    n0, n1 = (-1.0, 0.60 + dip), (3.6, 0.33)
    top = 0.50 + dip                                                 # above this it has left the body: dark rim on both sides
    steps_ = round((n0[1] - n1[1]) * h)
    bar = [(round(X(n0[0] + (n1[0] - n0[0]) * q / steps_)), round(Y(n0[1]) - q)) for q in range(steps_ + 1)]
    for x, yy in bar:
        if yy < Y(top):
            d.line([(x - 2, yy), (x + 3, yy)], fill=INK + (255,))
    hx = bar[-1][0]
    d.rectangle([hx - 3, round(Y(0.235)), hx + 3, bar[-1][1]], fill=INK + (255,))
    for x, yy in bar:
        d.line([(x - 1, yy), (x + 1, yy)], fill=wood + (255,))
    d.rectangle([hx - 1, round(Y(0.25)), hx + 1, bar[-1][1]], fill=wood + (255,))
    d.rectangle([hx - 2, round(Y(0.25)), hx + 2, round(Y(0.315))], fill=wood + (255,))                 # headstock, a little wider
    for v in (0.262, 0.30):
        for x in (hx - 2, hx + 2):
            d.point((x, round(Y(v))), fill=WHITE + (255,))           # tuners
    if k % 4:                                                        # the strumming hand, beside the end of the neck
        hy = Y(0.61 + dip + (0.02 if k % 2 else -0.01))
        d.rectangle([X(-5), hy - 1, X(-3), hy + 2], fill=c["skin"] + (255,))
    fx, fy = bar[round(steps_ * 0.72)]                               # the fretting hand holds it from the outside
    d.rectangle([fx + 2, fy, fx + 3, fy + max(2, h // 25)], fill=c["skin"] + (255,))


def tree_im(who, k, way, w, h, sing=0, front=16):
    """The upright figure over the full height of a mega tree, w x h LEDs. The cone gets narrow towards the top, which would
    shrink the head: each row is widened to make up for it, up to the `front` LEDs that face the street."""
    im = tall_im(who, k % 4, way, sing, strung=False)
    a = np.array(im.resize((im.width, h), Image.NEAREST))
    out = np.zeros((h, w, 4), "uint8")
    for y in range(h):
        g = min(front / 13, max(1.0, 0.62 / (0.1 + 0.9 * (y + 2) / h))) * front / 18
        x = np.floor((np.arange(w) + 0.5 - w / 2) / g + im.width / 2).astype(int)
        ok = (x >= 0) & (x < im.width)
        out[y, ok] = a[y, x[ok]]
    im = Image.fromarray(out)
    if who != "singer":
        tree_guitar(im, who, k, way)
    return im


def tall(s, who, k, way, w, h, sing=0):
    im = tree_im(who, k, way, w, h, sing, s.W // 2)
    return s.drawn(f"dream_bt_{who}{k % 4}{'' if way is None else way % len(POP)}_{sing}_{w}x{h}", w, h,
                   lambda d, cv: cv.paste(im, (0, 0)))


if __name__ == "__main__":
    import sys
    rows = [[member_im("singer", q, None, g, v) for q, g, v in (("sing", 1, 1), ("lunge", 1, 1), ("point", 1, 2), ("tilt", 1, -2), ("arms", 2, 1), ("kick", 1, -1), ("scream", 2, 2))]]
    rows += [[member_im(w, q) for q in ("dn", "up", "wind", "wind2", "lean", "jump", "nod")] for w in ("lead", "bass", "rhythm")]
    rows += [[drummer_im(q) for q in ("", "l", "r", "k", "kl", "c")]]
    rows += [[tall_im(w, k) for w, k in (("singer", 1), ("lead", 0), ("lead", 1), ("bass", 1), ("rhythm", 1), ("rhythm", 0))]]
    rows += [[member_im(w, "sing" if w == "singer" else "dn", k) for k, w in enumerate(("singer", "lead", "bass", "rhythm"))] + [drummer_im("k", 1)]]
    out = Image.new("RGB", (330, 40 * len(rows)), (40, 24, 90))
    for j, row in enumerate(rows):
        for k, im in enumerate(row):
            out.paste(im, (k * 46 + 3, j * 40 + 1), im)
    out.resize((out.width * 5, out.height * 5), Image.NEAREST).save(sys.argv[1])

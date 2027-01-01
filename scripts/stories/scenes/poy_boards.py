"""The Cure 'Pictures of You' - the smaller matrices (the story is picked by --model).

  "Matrix - 2R" 48x32              THE TV STUDIO (the video's neon chevron set): chevrons scroll, the mirror ball turns;
                                   in the countdown the ball DROPS down its pole and lands at midnight: 2027 lights up
  "Matrix - 1L" 48x32 --overlay    the singing face; where nobody sings (>= 3 s) a party close-up: mirror ball, two
                                   glasses clinking, party hats bouncing, CHEERS at midnight
  "Window Frame-Upper-1 Matrix" 13x27   a champagne flute filling all song, bubbles rising; it overflows at midnight
  "Window Frame-Upper-3 Matrix" 17x27   a grandfather clock creeping from 11:00 to midnight, the pendulum on the beat;
                                   it strikes twelve
  "Matrix Seeds" 28x41             a winter city at night: snow, the moon, windows lighting one by one; fireworks
                                   over the roofs at midnight
  "Matrix - ColL,Matrix - ColR"    ColL: the month's picture; ColR: hook words stacked; the countdown on both, 2027
  "Matrix-mini-left,Matrix-mini-right"  THE PHOTO BOOTH: the woman with the bun and a friend pose a new way each part, the flash
                                   goes, their photo flies across the wall; party hats and a jump at midnight
"""

import math
import random
import sys
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))
import poy_bun as bun  # noqa: E402
import poy_common as C  # noqa: E402
from poy_common import (AMY, CHAMP, COLS, COUNT, FROST, INDI, LOUD, MIDNIGHT, MONTH_AT, MONTHS, P, PARTS,  # noqa: E402
                        ROSE, RUBY, SKY, WHITE, YEAR, art, clock_im, dim, discoball, fireworks, flash, fx, polaroid,
                        put, steps, times, vtext)

MODEL = sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else ""
PREFIX = "poy_" + "".join(ch for ch in MODEL.split(",")[0].lower() if ch.isalnum())[:22]
Y27 = YEAR.replace("0", "O")                       # the 6-row font's zero is slashed


def month_at(t):
    cur = "JAN"
    for m, a in MONTH_AT.items():
        if a <= t:
            cur = m
    return cur


# ------------------------------------------------------------------------------- 2R: the TV studio
def chevrons_im(w, h, k, hot, cols):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for row, y in enumerate(range(2, h - 2, 7)):
        for j, x in enumerate(range(-8 + (k * 2) % 8, w, 8)):
            c = cols[(row + j + k) % len(cols)]
            if not hot and (row + j + k) % 3:
                c = dim(c, 0.35)
            d.line([(x, y), (x + 3, y + 2), (x, y + 4)], fill=c + (255,), width=1)
            d.line([(x + 1, y), (x + 4, y + 2), (x + 1, y + 4)], fill=dim(c, 0.6) + (255,), width=1)
    return im


def studio(s):
    c = s.cues
    W, H = s.W, s.H
    for nm, (a, b) in PARTS:
        a = max(a, 0.3)
        hot = nm in LOUD
        s.wash(a, b, dim(COLS[nm][0], 0.08), z=0, fade_in=1.5 if nm == "intro" else 0)
        cols = (ROSE, SKY, CHAMP, AMY) if hot else COLS[nm]
        for k, (p, q) in enumerate(steps(c, a, b, 2 if hot else 1)):
            if nm in ("count", "newyear"):
                break
            key = put(s, f"poy_chev_{k % 4}_{int(hot)}_{nm}", chevrons_im(W, H, k % 4, hot, cols))
            s.pic(key, p, q, W / 2, H / 2, z=2, fade_in=1.5 if (nm == "intro" and k == 0) else 0)
        if nm in ("count", "newyear"):
            continue
        # the mirror ball, turning: a new phase per beat (faster in the loud parts)
        for k, (p, q) in enumerate(steps(c, a, b, 2 if hot else 1)):
            s.pic(discoball(s, 7, k), p, q, W / 2, 9, z=20)
        s.pic(s.drawn("poy_wire", 1, 2, lambda d, im: d.line([(0, 0), (0, 1)], fill=SILVER_ + (255,))), a, b, W / 2, 1, z=19)
        if hot:
            s.twinkle(a, b, (WHITE, ROSE, SKY), count=10, z=4)
            for t in c.bars_in(a, b):
                s.ring(t, W / 2, 9, CHAMP, r=26, width=2, dur=0.7, z=8)
    # the ball drop: down its pole through the countdown, 2027 lights up at midnight
    a = P["count"][0]
    s.wash(a, C.END, (8, 4, 22), z=0, fade_out=1.0)
    pole = s.drawn("poy_pole", 3, H, lambda d, im: (d.rectangle([1, 0, 1, H - 1], fill=(150, 150, 175, 255)),
                                                  d.rectangle([0, H - 3, 2, H - 1], fill=(110, 110, 130, 255))))
    s.pic(pole, a, C.END, W / 2, H / 2, z=6, fade_in=0.6, fade_out=1.0)
    beats = [a] + [t for t in c.beats_in(a, MIDNIGHT)] + [MIDNIGHT]
    y0, y1 = 6, H - 9
    for k, (p, q) in enumerate(zip(beats, beats[1:])):
        f0, f1 = max(0, (p - COUNT[0]) / (MIDNIGHT - COUNT[0])), max(0, (q - COUNT[0]) / (MIDNIGHT - COUNT[0]))
        s.pic(discoball(s, 5, k), p, q, W / 2, y0 + (y1 - y0) * f0, to=(W / 2, y0 + (y1 - y0) * f1), z=20)
    for k, t in enumerate(COUNT):
        n = str(10 - k).replace("0", "O")
        nxt = COUNT[k + 1] if k + 1 < len(COUNT) else MIDNIGHT
        key = s.word(n, (CHAMP, WHITE, ROSE, SKY)[k % 4], shade=RUBY, font=6, off=(1, 0))
        for x in (9, W - 9):
            s.pic(key, t, nxt - 0.05, x, 8, z=30)
    flash(s, MIDNIGHT, dur=0.5)
    s.pic(discoball(s, 5, 0), MIDNIGHT, C.END, W / 2, y1, z=20, fade_out=1.0)
    for k, (p, q) in enumerate(steps(c, MIDNIGHT, C.END, 1)):
        col = ((CHAMP, ROSE), (WHITE, SKY), (CHAMP, AMY))[k % 3]
        key = s.word(Y27, col[0], scale=1, shade=col[1], font=6, off=(1, 0))
        s.pic(key, p, q, W / 2, 8, z=30, fade_out=0.8 if q >= C.END - 0.01 else 0)
    fireworks(s, MIDNIGHT + 0.2, C.END - 0.4, (CHAMP, ROSE, SKY, WHITE), n=40, ex=14, z=10)
    s.windows = [(0.0, c.duration)]


SILVER_ = (170, 172, 196)


# ------------------------------------------------------------------------------- 1L: party close-ups in the gaps
def sung_gaps(c, min_gap=3.0):
    ts = sorted((t, max(e or 0, t + 0.2)) for _, t, e in c.words)
    out, last = [], 0.1
    for a, b in ts + [(C.END, C.END)]:
        if a - last >= min_gap:
            out.append((last + 0.3, a - 0.3 if a < C.END else C.END))
        last = max(last, b)
    return out


def closeup(s):
    c = s.cues
    W, H = s.W, s.H
    gaps = sung_gaps(c)
    glass = art(s, "glass", 2)
    glass_f = art(s, "glass", 2, flip=True)
    hat = art(s, "hat", 2)
    for k, (a, b) in enumerate(gaps):
        nm = C.part_of((a + b) / 2)
        hot = nm in LOUD
        s.wash(a, b, dim(COLS[nm][1], 0.12), z=1, fade_in=0.3, fade_out=0.3)
        kind = "final" if a >= P["count"][0] - 0.5 else ("ball", "clink", "hats")[k % 3]
        if a < 1.0:
            kind = "sketch"                 # the intro: 'The Cure' is written here by poy_sketch.py from 5 s
            s.twinkle(a, b, (ROSE, AMY), count=4, z=3)
        if kind == "ball":
            for i, (p, q) in enumerate(steps(c, a, b, 1)):
                s.pic(discoball(s, 11, i), p, q, W / 2, H / 2, z=12, fade_in=0.3 if i == 0 else 0, fade_out=0.3 if q >= b else 0)
            s.twinkle(a, b, (WHITE, ROSE, SKY), count=8, z=3)
        elif kind == "clink":
            gw = s.size(glass)[0]
            for i, (p, q) in enumerate(steps(c, a, b, 1)):
                d = 0 if i % 2 else 5
                s.pic(glass, p, q, W / 2 - gw / 2 - d, H - 11, z=12)
                s.pic(glass_f, p, q, W / 2 + gw / 2 + d, H - 11, z=12)
                if i % 2:
                    s.ring(p, W / 2, H - 18, CHAMP, r=10, width=1, dur=0.4, z=14)
        elif kind == "hats":
            hw = s.size(hat)[0]
            for i, (p, q) in enumerate(steps(c, a, b, 1)):
                for j, x in enumerate((W / 2 - hw - 2, W / 2, W / 2 + hw + 2)):
                    up = 3 if (i + j) % 2 else 0
                    s.pic(hat, p, q, x, H - 11 - up, z=12)
            s.twinkle(a, b, (CHAMP, ROSE, AMY), count=10, z=3)
        if kind == "final":
            gw = s.size(glass)[0]
            s.pic(glass, a, MIDNIGHT, W / 2 - gw - 4, H - 11, to=(W / 2 - gw / 2, H - 11), z=12)
            s.pic(glass_f, a, MIDNIGHT, W / 2 + gw + 4, H - 11, to=(W / 2 + gw / 2, H - 11), z=12)
            s.pic(glass, MIDNIGHT, b, W / 2 - gw / 2, H - 11, z=12, fade_out=1.0)
            s.pic(glass_f, MIDNIGHT, b, W / 2 + gw / 2, H - 11, z=12, fade_out=1.0)
            s.ring(MIDNIGHT, W / 2, H - 18, WHITE, r=30, width=2, dur=0.8, z=14)
            key = s.word("CHEERS", CHAMP, shade=RUBY, font=6, off=(1, 0))
            s.show(key, MIDNIGHT + 0.4, b - 0.4, W / 2, 6, enter="pop", exit="fade", exit_s=0.8, z=30)
            fireworks(s, MIDNIGHT, b - 0.3, (CHAMP, ROSE, SKY), n=25, ex=10, z=4)
    s.windows = gaps


# ------------------------------------------------------------------------------- upper-1: the champagne flute
def flute_im(level, k, over=False):
    w, h = 13, 27
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    gl = (150, 160, 190, 255)
    top, bot = 2, 17                                   # bowl rows
    d.line([(3, top), (4, bot), (8, bot), (9, top)], fill=gl)
    d.line([(6, bot), (6, 23)], fill=gl)
    d.line([(3, 24), (9, 24)], fill=gl)
    fill_top = round(bot - 1 - (bot - top - 2) * level)
    for y in range(fill_top, bot):
        d.line([(4, y), (8, y)], fill=CHAMP + (255,))
    rnd = random.Random(k)
    for _ in range(3):
        y = rnd.randint(fill_top, bot - 1) if bot - 1 > fill_top else bot - 1
        d.point((rnd.randint(5, 7), y), fill=WHITE + (255,))
    if over:
        for x, y in ((2, 1), (10, 0), (1, 4), (11, 3), (6, 0)):
            d.point((x, y), fill=(CHAMP if (x + k) % 2 else WHITE) + (255,))
    return im


def flute(s):
    c = s.cues
    W, H = s.W, s.H
    for nm, (a, b) in PARTS:
        s.wash(max(a, 0.3), b, dim(COLS[nm][0], 0.07), z=0, fade_in=1.0 if nm == "intro" else 0)
    for k, (p, q) in enumerate(steps(c, 0.5, C.END, 1)):
        lev = min(1.0, max(0.05, p / MIDNIGHT))
        over = p >= MIDNIGHT
        key = put(s, f"poy_flute_{round(lev * 20)}_{k % 5}_{int(over)}", flute_im(lev, k % 5, over))
        s.pic(key, p, q, W / 2, H / 2, z=10, fade_in=1.0 if k == 0 else 0, fade_out=1.0 if q >= C.END - 0.01 else 0)
    s.twinkle(MIDNIGHT, C.END, (CHAMP, WHITE), count=10, z=4)
    s.windows = [(0.0, c.duration)]


# ------------------------------------------------------------------------------- upper-3: the grandfather clock
def gclock_im(minutes, swing):
    w, h = 17, 27
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    wood, wood_d = (150, 92, 52, 255), (110, 66, 36, 255)
    d.rectangle([1, 0, 15, 26], fill=wood)
    d.rectangle([4, 15, 12, 24], fill=(40, 20, 12, 255))
    d.rectangle([1, 25, 15, 26], fill=wood_d)
    face = clock_im(6, minutes)
    im.alpha_composite(face, (2, 1))
    px = 8 + swing * 2
    d.line([(8, 15), (px, 21)], fill=CHAMP + (255,))
    d.ellipse([px - 1, 21, px + 1, 23], fill=CHAMP + (255,))
    return im


def grandfather(s):
    c = s.cues
    W, H = s.W, s.H
    for nm, (a, b) in PARTS:
        s.wash(max(a, 0.3), b, dim(COLS[nm][1], 0.07), z=0, fade_in=1.0 if nm == "intro" else 0)
    for k, (p, q) in enumerate(steps(c, 0.5, C.END, 1)):
        m = min(60, 60 * p / MIDNIGHT)
        m = math.floor(m * 2) / 2
        key = put(s, f"poy_gc_{m:g}_{k % 2}", gclock_im(m, (1, -1)[k % 2]))
        s.pic(key, p, q, W / 2, H / 2, z=10, fade_in=1.0 if k == 0 else 0, fade_out=1.0 if q >= C.END - 0.01 else 0)
    for k, t in enumerate(c.beats_in(MIDNIGHT, C.END)[:12]):          # it strikes twelve
        s.ring(t, W / 2, 7, (CHAMP, WHITE)[k % 2], r=12, width=2, dur=0.45, z=14)
    s.windows = [(0.0, c.duration)]


# ------------------------------------------------------------------------------- Seeds: the winter city
def city_im(w, h, lit):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    rnd = random.Random(7)
    x, n = 0, 0
    while x < w:
        bw, bh = rnd.randint(5, 8), rnd.randint(10, 20)
        d.rectangle([x, h - bh, x + bw - 1, h - 1], fill=(48, 40, 90, 255))
        d.line([(x, h - bh), (x + bw - 1, h - bh)], fill=(235, 235, 250, 255))          # snow on the roof
        for wy in range(h - bh + 2, h - 2, 3):
            for wx in range(x + 1, x + bw - 1, 2):
                n += 1
                on = (n * 37) % 100 < lit * 100
                d.point((wx, wy), fill=((CHAMP if n % 3 else ROSE) if on else (28, 24, 60)) + (255,))
        x += bw + 1
    return im


def seeds(s):
    c = s.cues
    W, H = s.W, s.H
    s.wash(0.3, C.END, (6, 6, 34), z=0, fade_in=1.5, fade_out=1.0)
    moon = s.drawn("poy_moon", 7, 7, lambda d, im: (d.ellipse([0, 0, 6, 6], fill=(250, 240, 200, 255)),
                                                 d.ellipse([2, -1, 8, 5], fill=(0, 0, 0, 0))))
    s.pic(moon, 0.5, C.END, W - 6, 6, to=(5, 4), fade_in=1.5, fade_out=1.0, z=6)
    s.snow(0.5, MIDNIGHT, count=5, speed=5, z=4)
    bars = [0.5] + c.bars_in(4, C.END - 0.5) + [C.END]
    for k, (p, q) in enumerate(zip(bars, bars[1:])):
        lit = min(1.0, 0.1 + 0.9 * p / MIDNIGHT)
        key = put(s, f"poy_city_{round(lit * 30)}", city_im(W, 22, lit))
        s.pic(key, p, q, W / 2, H - 11, z=20, fade_in=1.5 if k == 0 else 0, fade_out=1.0 if q >= C.END - 0.01 else 0)
    fireworks(s, MIDNIGHT, C.END - 0.4, (CHAMP, ROSE, SKY, WHITE, AMY), n=45, ex=14, z=10)
    for k, t in enumerate(c.bars_in(MIDNIGHT, C.END - 1)):
        s.ring(t, (8, 20, 14)[k % 3], 8 + (k % 2) * 5, (CHAMP, ROSE, SKY)[k % 3], r=9, width=1, dur=0.8, z=12)
    s.windows = [(0.0, c.duration)]


# ------------------------------------------------------------------------------- the columns
def columns(s):
    c = s.cues
    cl, cr = s.on("Matrix - ColL"), s.on("Matrix - ColR")
    sm, tall = (cl, cr) if cl.H < cr.H else (cr, cl)                 # production: ColL 16x20, ColR 8x40
    busy = []

    def pop(st, text, t0, t1, cols, shade):
        key = vtext(st, text, cols, shade)
        h = st.size(key)[1]
        if h <= st.H:
            st.show(key, t0, t1, st.W / 2, st.H / 2, enter="pop", enter_s=0.15, exit="fade", exit_s=0.2, z=30)
        else:
            st.glide(key, [(t0, st.W / 2, st.H + h / 2), (t0 + max(1.6, t1 - t0), st.W / 2, -h / 2)], z=30)
    for pre, word, col, shade in (("pictures", "PICS", (CHAMP, WHITE), RUBY), ("rain", "RAIN", (SKY,), INDI),
                                  ("heart", "LOVE", (ROSE,), RUBY), ("snow", "SNOW", (WHITE,), SKY), ("sky", "SKY", (CHAMP,), AMY),
                                  ("cry", "CRY", (SKY,), AMY), ("dark", "DARK", (AMY,), INDI)):
        for t in times(s, pre, 0, P["count"][0]):
            if busy and t < busy[-1] + 0.3:
                continue
            pop(tall, word, t, t + 1.8, col, shade)
            busy.append(t + 1.8)
    for nm, (a, b) in PARTS:
        a = max(a, 0.3)
        hot = nm in LOUD
        for j, st in enumerate((cl, cr)):
            if nm in ("count", "newyear"):
                continue
            st.wash(a, b, dim(COLS[nm][j], 0.10), z=0)
            fx(st, "Meteors", a, b, "E_CHECKBOX_Meteors_UseMusic=0,E_CHOICE_Meteors_Effect=Up,E_CHOICE_Meteors_Type=Palette,"
               f"E_SLIDER_Meteors_Count={8 if hot else 3},E_SLIDER_Meteors_Length=30,E_SLIDER_Meteors_Speed={20 if hot else 8},"
               "E_SLIDER_Meteors_Swirl_Intensity=0", (CHAMP, WHITE) if j else (ROSE, SKY), z=2, fade=(0.5, 0.5))
    # the short column: this month's picture, hopping on the bars
    for i, (mon, t0) in enumerate(MONTH_AT.items()):
        t1 = list(MONTH_AT.values())[i + 1] if i + 1 < 12 else P["bridge"][1]
        name = next(m[1] for m in MONTHS if m[0] == mon)
        key = C.fit(sm, name, sm.W - 2, sm.H - 4, fmax=2)
        sm.show(key, t0, t1, sm.W / 2, sm.H / 2, enter="top", exit="fade", hits=c.bars_in(t0 + 1, t1 - 1), amp=1, z=20)
    # the countdown on both, then 2027 / the stacked year
    for k, t in enumerate(COUNT):
        n = str(10 - k).replace("0", "O")
        nxt = COUNT[k + 1] if k + 1 < len(COUNT) else MIDNIGHT
        for st in (cl, cr):
            key = vtext(st, n, ((CHAMP, ROSE, SKY, WHITE)[k % 4],), RUBY)
            st.pic(key, t, nxt - 0.05, st.W / 2, st.H / 2, z=30)
    for st in (cl, cr):
        st.wash(P["count"][0], MIDNIGHT, (6, 4, 18), z=0)
        flash(st, MIDNIGHT, dur=0.5)
        key = vtext(st, Y27 if st is tall else "27", (CHAMP, WHITE), ROSE)
        st.show(key, MIDNIGHT + 0.3, C.END - 0.2, st.W / 2, st.H / 2, enter="pop", exit="fade", exit_s=1.0, z=30)
        fireworks(st, MIDNIGHT, C.END - 0.4, (CHAMP, ROSE, SKY), n=20, ex=8, z=4)
    s.windows = [(0.0, c.duration)]


# ------------------------------------------------------------------------------- minis: the photo booth
POSES = ("stand", "wave", "arms", "heart", "lean", "jump")


def friend_im(pose, way, hat=False, glass=False):
    """way 0 = the woman with the brown bun, sunglasses pushed up, teal top (user 2026-12-21: "I like that you had 2 people
    tossing photos ... just change the one character"); way 1 = her friend."""
    w, h = 13, 20
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    skin = (bun.SKIN, (210, 150, 110))[way]
    hair = (bun.HAIRS["brown"][0], (230, 150, 60))[way]
    top = ((bun.TOP, bun.SKIN), (CHAMP, AMY))[way]
    up = -2 if pose == "jump" else 0
    hx = 4
    d.rectangle([hx, 2 + up, hx + 4, 6 + up], fill=skin + (255,))           # head
    d.rectangle([hx - 1, 1 + up, hx + 5, 2 + up], fill=hair + (255,))
    d.rectangle([hx - 1, 2 + up, hx - 1, 5 + up], fill=hair + (255,))
    if way == 0:
        d.rectangle([hx + 5, 2 + up, hx + 5, 4 + up], fill=hair + (255,))
        d.rectangle([hx - 3, 4 + up, hx - 2, 6 + up], fill=hair + (255,))   # the low bun
        d.point((hx - 3, 4 + up), fill=bun.HAIRS["brown"][2] + (255,))
        if not hat:
            for x in (hx, hx + 3):                                          # sunglasses on her head
                d.line([(x, up + 1), (x + 1, up + 1)], fill=SKY + (255,))
    d.point((hx + 1, 4 + up), fill=(60, 50, 90, 255))
    d.point((hx + 3, 4 + up), fill=(60, 50, 90, 255))
    d.rectangle([hx - 1, 7 + up, hx + 5, 13 + up], fill=top[0] + (255,))    # top
    d.rectangle([hx, 14 + up, hx + 1, 18 + up], fill=(70, 70, 150, 255))   # legs
    d.rectangle([hx + 3, 14 + up, hx + 4, 18 + up], fill=(70, 70, 150, 255))
    arm = top[1] + (255,)
    if pose in ("arms", "jump"):
        d.line([(hx - 1, 8 + up), (hx - 3, 2 + up)], fill=arm)
        d.line([(hx + 5, 8 + up), (hx + 7, 2 + up)], fill=arm)
    elif pose == "wave":
        d.line([(hx - 1, 8), (hx - 2, 13)], fill=arm)
        d.line([(hx + 5, 8), (hx + 7, 3)], fill=arm)
    elif pose == "heart":
        d.line([(hx - 1, 8), (hx + 2, 6)], fill=arm)
        d.line([(hx + 5, 8), (hx + 2, 6)], fill=arm)
        d.point((hx + 2, 0), fill=RUBY + (255,))
    elif pose == "lean":
        d.line([(hx - 1, 8), (hx - 3, 12)], fill=arm)
        d.line([(hx + 5, 8), (hx + 8, 10)], fill=arm)
    else:
        d.line([(hx - 1, 8), (hx - 2, 13)], fill=arm)
        d.line([(hx + 5, 8), (hx + 6, 13)], fill=arm)
    if hat:
        d.polygon([(hx, 1 + up), (hx + 4, 1 + up), (hx + 2, -3 + up)], fill=AMY + (255,))
        d.point((hx + 2, -3 + up), fill=CHAMP + (255,))
    if glass:
        gx = hx + 8 if pose != "arms" else hx + 7
        d.rectangle([gx, 3 + up, gx + 1, 5 + up], fill=CHAMP + (255,))
    return im


def minis(s):
    c = s.cues
    L, R = "Matrix-mini-left", "Matrix-mini-right"
    sl, sr = s.on(L), s.on(R)
    W, H = sl.W, sl.H
    xl, xr = s.center(L)[0], s.center(R)[0]
    y0 = s.center(L)[1] - H / 2

    def friend(st, pose, way, hat=False, glass=False):
        im = friend_im(pose, way, hat, glass)
        if way:
            im = im.transpose(Image.FLIP_LEFT_RIGHT)
        return put(st, f"poy_friend_{pose}_{way}_{int(hat)}_{int(glass)}", im)

    booth = (dim(SKY, 0.25), dim(ROSE, 0.25))
    for i, (nm, (a, b)) in enumerate(PARTS):
        a = max(a, 0.3)
        hot = nm in LOUD
        party = nm in ("count", "newyear")
        for j, st in enumerate((sl, sr)):
            st.wash(a, b, dim(COLS[nm][j], 0.18) if not party else booth[j], z=0, fade_in=1.0 if nm == "intro" else 0)
        poses = (POSES[i % 6], POSES[(i + 2) % 6])
        for k, (p, q) in enumerate(steps(c, a, b, 1 if hot else 0.25)):
            for j, st in enumerate((sl, sr)):
                if party and p >= MIDNIGHT:
                    pose = ("jump", "arms")[(k + j) % 2]
                else:
                    pose = poses[j] if k % 2 == 0 else "stand"
                key = friend(st, pose, j, hat=party, glass=nm == "count")
                st.pic(key, p, q, W / 2 + (3 if j == 0 else -3), H - 10, z=14,
                       fade_out=0.8 if q >= C.END - 0.01 else 0)
        # the flash, and their photo flying over the wall to the other side
        if not party:
            for k, t in enumerate(c.bars_in(a + 0.5, b - 1.6)[::2 if hot else 3]):
                side = (sl, sr)[k % 2]
                flash(side, t, dur=0.25)
                mon = month_at(t)
                key = polaroid(s, mon, 9, 11, label=False)
                x0, x1 = (xl, xr) if k % 2 == 0 else (xr, xl)
                s.glide(key, [(t + 0.2, x0, y0 + 6), (t + 0.8, (x0 + x1) / 2, y0 + 2), (t + 1.4, x1, y0 + 6)], z=18)
    flash(sl, MIDNIGHT, dur=0.5)
    flash(sr, MIDNIGHT, dur=0.5)
    for st in (sl, sr):
        fireworks(st, MIDNIGHT, C.END - 0.4, (CHAMP, ROSE, SKY), n=20, ex=8, z=4)
        st.twinkle(MIDNIGHT, C.END, (CHAMP, ROSE, WHITE), count=10, z=6)
    s.windows = [(0.0, c.duration)]


def build(s):
    m = MODEL.lower()
    (studio if "2r" in m else closeup if "1l" in m else flute if "upper-1" in m else grandfather if "upper-3" in m
     else seeds if "seeds" in m else columns if "col" in m else minis)(s)
    _ = FROST

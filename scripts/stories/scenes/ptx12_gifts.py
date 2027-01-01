"""Pentatonix 12 Days: the twelve gifts drawn for Matrix Garage Left (48x27), one picture per sung gift line.

    python scripts/stories/scenes/ptx12_gifts.py SEQ.xsq OUT.mov [--size 48x27] [--preview P.mp4] [--sheet S.png]

Each gift phrase of the "Lyrics" track shows its gift: the count big on the left, the picture on the right (pops in
with a small bounce, sparkles in the gift's colour). An "On the Nth day" line shows a wrapped present whose lid
lifts off as the day's number comes out. Objects only (no people): a crown leaps for the lords, ballet slippers dance
for the ladies, a milk pail for the maids. Drawn with shapes at 8x and box-downsampled (the singers' style).
"""
from __future__ import annotations

import argparse
import math
import re
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ptx12_singers import FPS, read_lyrics  # noqa: E402

SS = 8
GOLD, GOLD_D, WHITE = (255, 196, 40), (170, 110, 10), (255, 255, 255)
RED, GREEN, BLUE = (210, 20, 35), (0, 160, 80), (40, 90, 230)

GIFTS = [  # (n, keywords, bg)
    (1, ("partridge", "pear"), (10, 40, 18)),
    (2, ("turtle", "doves"), (30, 20, 50)),
    (3, ("french", "hens"), (20, 24, 60)),
    (4, ("calling", "birds"), (8, 40, 60)),
    (5, ("golden", "rings"), (50, 8, 12)),
    (6, ("geese", "laying"), (12, 36, 24)),
    (7, ("swans", "swimming"), (6, 20, 60)),
    (8, ("maids", "milking"), (40, 22, 10)),
    (9, ("drummers", "drumming"), (50, 10, 10)),
    (10, ("pipers", "piping"), (10, 40, 30)),
    (11, ("ladies", "dancing"), (50, 12, 40)),
    (12, ("lords", "leaping"), (36, 10, 50)),
]
ORD = {"first": 1, "second": 2, "third": 3, "fourth": 4, "fifth": 5, "sixth": 6, "seventh": 7, "eighth": 8,
       "ninth": 9, "tenth": 10, "eleventh": 11, "twelfth": 12}


class Pen:
    """Design space 27 units tall; x from 0 at the picture's left."""

    def __init__(self, im, s, ox, oy):
        self.d, self.s, self.ox, self.oy = ImageDraw.Draw(im), s, ox, oy

    def P(self, x, y):
        return (self.ox + x * self.s, self.oy + y * self.s)

    def ell(self, cx, cy, rx, ry, fill, outline=None, w=0):
        a, b = self.P(cx - rx, cy - ry), self.P(cx + rx, cy + ry)
        self.d.ellipse([a, b], fill=fill, outline=outline, width=int(w * self.s) if w else 0)

    def rect(self, x0, y0, x1, y1, fill):
        self.d.rectangle([self.P(x0, y0), self.P(x1, y1)], fill=fill)

    def poly(self, pts, fill):
        self.d.polygon([self.P(x, y) for x, y in pts], fill=fill)

    def line(self, pts, fill, w):
        self.d.line([self.P(x, y) for x, y in pts], fill=fill, width=max(1, int(w * self.s)))

    def ring(self, cx, cy, r, fill, w):
        self.d.ellipse([self.P(cx - r, cy - r), self.P(cx + r, cy + r)], outline=fill, width=max(1, int(w * self.s)))


def bird(p, x, y, body, wing, face_left=False, k=1.0):
    sg = -1 if face_left else 1
    p.ell(x, y, 3.2 * k, 2.4 * k, body)
    p.ell(x + sg * 2.8 * k, y - 1.8 * k, 1.6 * k, 1.5 * k, body)
    p.poly([(x + sg * 4.2 * k, y - 2.0 * k), (x + sg * 5.6 * k, y - 1.6 * k), (x + sg * 4.2 * k, y - 1.2 * k)], GOLD)
    p.ell(x + sg * 3.1 * k, y - 2.1 * k, 0.4 * k, 0.4 * k, (10, 10, 10))
    p.poly([(x - sg * 3 * k, y - 0.5 * k), (x - sg * 5.5 * k, y - 2.2 * k), (x - sg * 4.8 * k, y + 0.6 * k)], wing)
    p.ell(x - sg * 0.3 * k, y + 0.1 * k, 1.9 * k, 1.2 * k, wing)


def draw_gift(n, p, t):
    """Picture n in a 26 x 27 unit box; t = seconds since it appeared (for the motion)."""
    bounce = max(0.0, 1.0 - t * 3) * math.sin(t * 20) * 1.2
    if n == 1:      # pear tree + partridge
        p.rect(12, 17, 14, 26, (110, 70, 35))
        p.ell(13, 11, 9, 8, (30, 140, 50))
        p.ell(9, 8, 4, 3.5, (60, 170, 70))
        for (x, y) in ((8, 12), (15, 7), (18, 13), (11, 15)):
            p.ell(x, y + 0.6, 1.3, 1.7, (210, 200, 60))
            p.ell(x, y - 0.3, 0.9, 1.1, (230, 220, 90))
        bird(p, 13, 4.5 + bounce, (165, 105, 55), (115, 70, 35), k=1.35)
    elif n == 2:    # two doves + heart
        bird(p, 6, 14 + bounce, (225, 225, 240), (170, 170, 200))
        bird(p, 20, 14 - bounce, (225, 225, 240), (170, 170, 200), face_left=True)
        p.ell(12, 6, 2, 2, (230, 40, 80)); p.ell(15, 6, 2, 2, (230, 40, 80))
        p.poly([(10.1, 6.6), (16.9, 6.6), (13.5, 11)], (230, 40, 80))
        p.line([(2, 19), (24, 19)], (110, 70, 35), 1.2)
    elif n == 3:    # three hens (one with a beret)
        for j, x in enumerate((5, 13, 21)):
            y = 16 + (bounce if j == 1 else -bounce * 0.5)
            p.ell(x, y, 3.6, 3.2, (235, 230, 220))
            p.ell(x + 2.4, y - 3, 1.8, 1.8, (235, 230, 220))
            p.poly([(x + 1.6, y - 4.6), (x + 2.4, y - 6), (x + 3.2, y - 4.6)], RED)
            p.poly([(x + 4, y - 3.2), (x + 5.2, y - 2.8), (x + 4, y - 2.4)], GOLD)
            p.ell(x + 2.8, y - 3.2, 0.4, 0.4, (10, 10, 10))
            p.poly([(x - 3.4, y - 1), (x - 5.4, y - 3.5), (x - 4.5, y + 0.5)], (200, 195, 185))
            p.line([(x - 0.8, y + 3), (x - 0.8, y + 5.2)], GOLD, 0.6)
            p.line([(x + 0.8, y + 3), (x + 0.8, y + 5.2)], GOLD, 0.6)
        p.ell(13 + 2.4, 16 + bounce - 4.6, 2, 0.8, (30, 40, 120))        # beret
        p.rect(0, 22.5, 26, 23.3, (90, 60, 30))
    elif n == 4:    # four calling birds, two branches, notes
        p.line([(0, 11), (26, 10)], (110, 70, 35), 1.0)
        p.line([(0, 23), (26, 22)], (110, 70, 35), 1.0)
        for j, (x, y) in enumerate(((6, 8), (19, 7.5), (6, 20), (19, 19.5))):
            bird(p, x, y + (bounce if j % 2 else -bounce), (40, 80, 230), (20, 40, 150), face_left=j % 2 == 1, k=0.95)
        for j, (x, y) in enumerate(((12.5, 4), (12.5, 16))):
            yy = y - (t * 3 + j) % 2.5
            p.ell(x, yy, 0.9, 0.7, WHITE)
            p.line([(x + 0.8, yy), (x + 0.8, yy - 2.6)], WHITE, 0.4)
    elif n == 5:    # five golden rings in a circle, turning
        for j in range(5):
            a = j * 2 * math.pi / 5 + t * 1.5 - math.pi / 2
            p.ring(13 + math.cos(a) * 6.5, 13.5 + math.sin(a) * 6.5, 3.6, GOLD, 1.2)
            p.ring(13 + math.cos(a) * 6.5, 13.5 + math.sin(a) * 6.5, 3.6, (255, 240, 160), 0.35)
        p.ell(13, 13.5, 1.2, 1.2, WHITE)
    elif n == 6:    # goose + eggs
        p.ell(9, 13, 6, 4.5, (245, 245, 245))
        p.line([(13, 11), (16, 5)], (245, 245, 245), 2.2)
        p.ell(16.5, 4.5, 2, 1.8, (245, 245, 245))
        p.poly([(18, 4), (21, 4.8), (18, 5.6)], (250, 150, 20))
        p.ell(16.8, 4, 0.4, 0.4, (10, 10, 10))
        p.ell(6, 12.5, 4, 2.6, (210, 210, 215))
        k = min(6, int(t * 6) + 1)
        for j in range(k):
            x = 4 + j * 3.4
            p.ell(x, 22.5, 1.5, 2, (250, 240, 215))
        p.rect(0, 24.5, 26, 26, (60, 120, 40))
    elif n == 7:    # swan on water
        w = (40, 120, 230)
        for j in range(4):
            y = 19 + j * 2
            p.line([(x0, y + math.sin(x0 / 2 + t * 6 + j) * 0.6) for x0 in range(0, 27, 1)], w, 0.8)
        y0 = 15 + bounce * 0.5
        p.ell(12, y0, 7, 3.6, WHITE)
        p.poly([(6, y0 - 1), (3, y0 - 5), (8, y0 - 2)], (230, 230, 240))
        p.line([(17, y0 - 1), (18.5, y0 - 6), (17.5, y0 - 9.5)], WHITE, 1.4)
        p.ell(18.2, y0 - 10, 1.6, 1.3, WHITE)
        p.poly([(19.4, y0 - 10.4), (21.5, y0 - 9.6), (19.4, y0 - 9.2)], (250, 120, 20))
    elif n == 8:    # milk pail, milk splashing up in the middle (no handle / side drops: they read as a face)
        p.poly([(6, 11), (20, 11), (18, 25), (8, 25)], (190, 200, 215))
        p.rect(6.5, 14, 19.5, 15.2, (130, 140, 160)); p.rect(7.4, 21, 18.6, 22.2, (130, 140, 160))
        p.ell(13, 11, 7, 1.6, WHITE)
        h = 3 + 2 * abs(math.sin(t * 5))
        p.poly([(11, 11), (13, 11 - h - 2), (15, 11)], WHITE)
        p.ell(13, 11 - h - 3, 1.0, 1.0, WHITE)
    elif n == 9:    # drum + sticks
        p.rect(4, 11, 22, 23, RED)
        p.ell(13, 23, 9, 2, (150, 10, 20))
        for x0 in range(4, 23, 4):
            p.line([(x0, 12), (x0 + 2, 22)], GOLD, 0.6)
            p.line([(x0 + 4, 12), (x0 + 2, 22)], GOLD, 0.6)
        p.ell(13, 11, 9, 2, (240, 235, 220))
        hit = abs(math.sin(t * 12))
        p.line([(4, 2 + hit * 3), (11, 10)], (200, 160, 100), 0.9)
        p.line([(22, 2 + (1 - hit) * 3), (15, 10)], (200, 160, 100), 0.9)
    elif n == 10:   # recorder + notes
        p.line([(8, 25), (20, 3)], (130, 80, 35), 3.0)
        p.ell(20, 3, 1.6, 1.6, (150, 95, 45))
        for j in range(5):
            x, y = 10 + j * 1.9, 20.5 - j * 3.4
            p.ell(x, y, 0.55, 0.55, (40, 20, 10))
        for j in range(3):
            ph = (t * 1.2 + j / 3) % 1
            x, y = 16 - ph * 14, 6 + j * 4 - ph * 4
            p.ell(x, y, 1.2, 1.0, GOLD)
            p.line([(x + 1.1, y), (x + 1.1, y - 3.2)], GOLD, 0.5)
    elif n == 11:   # ballet slippers with ribbons, dancing
        for j, x in enumerate((7, 19)):
            y = 18 + (bounce if j else -bounce) + math.sin(t * 8 + j * 3) * 1.5
            p.line([(x, y - 2), (x - 4, y - 9), (x + 1, y - 15)], (255, 170, 200), 1.0)
            p.line([(x, y - 2), (x + 4, y - 9), (x - 1, y - 14)], (255, 170, 200), 1.0)
            p.ell(x, y, 5, 3.0, (255, 150, 185))
            p.ell(x + 0.8, y - 0.6, 2.8, 1.4, (190, 80, 125))
    elif n == 12:   # crown leaping
        y = 8 - abs(math.sin(t * 5)) * 5
        p.poly([(5, y + 13), (5, y + 3), (9, y + 8), (13, y + 1), (17, y + 8), (21, y + 3), (21, y + 13)], GOLD)
        p.rect(5, y + 11, 21, y + 13, GOLD_D)
        for x, c in ((9, RED), (13, BLUE), (17, GREEN)):
            p.ell(x, y + 9.5, 1, 1, c)
        p.ell(13, y + 1, 1, 1, WHITE)
        sh = 6 - (8 - y) * 0.6
        p.ell(13, 25, sh, 0.8, (20, 10, 30))


def draw_number(p, n, col):
    """The count, big, in the left box (design units 0..20)."""
    txt = str(n)
    size = 22 if n < 10 else 17
    try:
        font = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", int(size * p.s))
    except OSError:
        font = ImageFont.load_default()
    x0, y0 = p.P(10, 13.5)
    p.d.text((x0, y0), txt, font=font, fill=col, anchor="mm")


def draw_present(p, n, t):
    """A wrapped present; the lid lifts at ~0.4 s and the day's number rises out."""
    lift = min(1.0, max(0.0, (t - 0.35) * 2.5))
    p.rect(13, 14, 35, 26, RED)
    p.rect(22.5, 14, 25.5, 26, GOLD)
    ly = 10 - lift * 7
    p.rect(12, ly, 36, ly + 4, (230, 30, 45))
    p.rect(22.5, ly, 25.5, ly + 4, GOLD)
    p.ell(21, ly - 1, 2.4, 1.6, GOLD); p.ell(27, ly - 1, 2.4, 1.6, GOLD)
    if lift > 0:
        try:
            font = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", int((10 + 8 * lift) * p.s))
        except OSError:
            font = ImageFont.load_default()
        x, y = p.P(24, 13 - lift * 3)
        p.d.text((x, y), str(n), font=font, fill=WHITE, anchor="mm")


def frame_for(W, H, kind, n, t):
    big = Image.new("RGB", (W * SS, H * SS), (0, 0, 0))
    s = H * SS / 27.0
    if kind == "gift":
        bg = GIFTS[n - 1][2]
        d = ImageDraw.Draw(big)
        for i in range(0, H * SS, SS):
            k = 0.6 + 0.4 * (1 - i / (H * SS))
            d.rectangle([0, i, W * SS, i + SS], fill=tuple(int(v * k) for v in bg))
        pop = min(1.0, t * 6)
        p = Pen(big, s, 0, 0)
        draw_number(p, n, GOLD)
        gs = s * (0.6 + 0.4 * pop)
        gw = 26 * gs
        draw_gift(n, Pen(big, gs, W * SS - gw - 1 * s, (H * SS - 27 * gs) / 2), t)
    elif kind == "day":
        d = ImageDraw.Draw(big)
        for i in range(0, H * SS, SS):
            d.rectangle([0, i, W * SS, i + SS], fill=(int(8 + 20 * i / (H * SS)), 30, int(12 + 10 * i / (H * SS))))
        draw_present(Pen(big, s, 0, 0), n, t)
        for j in range(10):                    # sparkles around the present
            a = j * 0.63 + t * 2
            x = (24 + math.cos(a) * (15 + j % 3 * 3)) * s
            y = (14 + math.sin(a * 1.3) * 10) * s
            if (j + int(t * 10)) % 3 == 0:
                d.ellipse([x - s * 0.5, y - s * 0.5, x + s * 0.5, y + s * 0.5], fill=WHITE)
    return big.resize((W, H), Image.BOX)


def schedule(phrases, words, hold=True):
    """[(t0, t1, kind, n)] from the phrase/word layers."""
    out = []
    wl = [(a, b, re.sub(r"[^a-z]", "", lab.lower())) for a, b, lab in words]
    for a, b, lab in phrases:
        low = lab.lower()
        m = re.search(r"\b(" + "|".join(ORD) + r")\b", low)
        if m and "day" in low:
            # the day line ends at "... gave to me"; the gifts sung after it in the same phrase stay gifts
            end = b
            for wa, wb, w in wl:
                if a <= wa < b and w == "me":
                    end = wb
                    break
            out.append((a, end, "day", ORD[m.group(1)]))
    # gift lines can share a phrase (two gifts per phrase): cut by the gift's own words
    ws = [(a, b, re.sub(r"[^a-z]", "", lab.lower())) for a, b, lab in words]
    marks = []
    for i, (a, b, w) in enumerate(ws):
        for n, keys, _ in GIFTS:
            if w in keys and (not marks or marks[-1][2] != n or a - marks[-1][1] > 1.5):
                # start at the count word just before (e.g. "five" golden rings)
                st = a
                for j in range(max(0, i - 2), i):
                    if ws[j][2] in ("a", "and", "one", "two", "three", "four", "five", "six", "seven", "eight",
                                    "nine", "ten", "eleven", "twelve"):
                        st = min(st, ws[j][0])
                        break
                marks.append([st, b, n])
                break
            if w in keys and marks and marks[-1][2] == n:
                marks[-1][1] = b
                break
    for st, en, n in marks:
        if not any(k == "day" and a <= st < b - 0.05 for a, b, k, _ in out):
            out.append((st, en, "gift", n))
    out.sort()
    if not hold:
        return out
    # hold each picture until the next one (max 3 s)
    res = []
    for i, (a, b, k, n) in enumerate(out):
        nxt = out[i + 1][0] if i + 1 < len(out) else b + 2
        res.append((a, min(nxt, max(b, a + 0.8) + 3.0), k, n))
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("xsq")
    ap.add_argument("out")
    ap.add_argument("--size", default="48x27")
    ap.add_argument("--preview")
    ap.add_argument("--sheet")
    args = ap.parse_args()
    W, H = map(int, args.size.lower().split("x"))
    phrases, words, _ = read_lyrics(args.xsq)
    txt = Path(args.xsq).read_text(encoding="utf-8")
    dur = int(re.search(r"<sequenceDuration>([\d.]+)", txt).group(1).split(".")[0])
    sch = schedule(phrases, words)
    print(len(sch), "pictures;", sum(1 for x in sch if x[2] == "day"), "days")
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-c:v", "rawvideo", "-pix_fmt", "rgb24", args.out],
                          stdin=subprocess.PIPE)
    sheet = []
    for i in range(int(dur * FPS)):
        t = i / FPS
        cur = [x for x in sch if x[0] <= t < x[1]]
        if cur:
            a, b, k, n = cur[-1]
            fr = frame_for(W, H, k, n, t - a)
            if args.sheet and abs(t - a - 0.6) < 0.5 / FPS and len(sheet) < 24 and (k, n) not in [s[0] for s in sheet]:
                sheet.append(((k, n), fr))
        else:
            fr = Image.new("RGB", (W, H))
        ff.stdin.write(fr.tobytes())
    ff.stdin.close()
    ff.wait()
    print("wrote", args.out)
    if args.preview:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", args.out, "-i", str(Path(args.xsq).with_suffix(".mp3")),
                        "-vf", "scale=iw*10:ih*10:flags=neighbor", "-c:v", "libx264", "-pix_fmt", "yuv420p",
                        "-crf", "18", "-c:a", "aac", "-shortest", args.preview])
    if args.sheet and sheet:
        Z, cols = 5, 6
        rows = math.ceil(len(sheet) / cols)
        sh = Image.new("RGB", (cols * (W * Z + 6), rows * (H * Z + 6)), (60, 60, 60))
        for j, (_, fr) in enumerate(sheet):
            sh.paste(fr.resize((W * Z, H * Z), Image.NEAREST), ((j % cols) * (W * Z + 6), (j // cols) * (H * Z + 6)))
        sh.save(args.sheet)


if __name__ == "__main__":
    main()

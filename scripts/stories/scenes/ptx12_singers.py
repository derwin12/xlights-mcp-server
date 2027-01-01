"""Pentatonix 12 Days: the five singers drawn waist-up, in the music video's panel layouts, lip-synced.

Renders an uncompressed RGB .mov at the matrix size (default 66x44 for Matrix Garage Right):
  python scripts/stories/scenes/ptx12_singers.py SEQ.xsq OUT.mov [--size 66x44] [--video SRC.mp4]
      [--singers singers.json] [--preview PREVIEW.mp4] [--sheet SHEET.png]

Who is on screen when comes from singers.snapped.json ([[t, [names]], ...], one reading per sung line of the
video, on word starts). Layouts follow the video: 1 = full frame, 2 = side by side, 3 = three
columns, 4 = 2x2 grid, 5 = 3-over-2 grid or the 5-wide strip (strip on the 'golden rings' lines, like the video).
Mouths take the Lyrics phoneme layer; panel backgrounds take the video's background colour at that moment (dimmed).
Figures are drawn with shapes at 8x and box-downsampled, so one design fits every panel size.
"""
from __future__ import annotations

import argparse
import json
import math
import re
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

FPS = 20
SS = 8
ORDER = ["Mitch", "Kevin", "Scott", "Matt", "Kirstin"]      # left to right, as in the video's 5-wide strip

# ---------------------------------------------------------------- people
P = {
    "Mitch": dict(skin=(236, 188, 158), skin_d=(196, 140, 112), hair=(200, 40, 70), hair_d=(120, 20, 45),
                  lip=(190, 100, 95), iris=(70, 50, 35)),
    "Scott": dict(skin=(246, 204, 178), skin_d=(210, 158, 130), hair=(40, 190, 120), hair_d=(150, 130, 80),
                  lip=(196, 100, 92), iris=(80, 130, 170)),
    "Kirstin": dict(skin=(238, 192, 165), skin_d=(200, 146, 118), hair=(245, 215, 150), hair_d=(170, 120, 70),
                    lip=(205, 40, 60), iris=(90, 60, 40)),
    "Kevin": dict(skin=(110, 70, 45), skin_d=(80, 48, 30), hair=(25, 18, 14), hair_d=(15, 10, 8),
                  lip=(120, 66, 55), iris=(40, 25, 15)),
    "Matt": dict(skin=(98, 60, 38), skin_d=(70, 42, 26), hair=(22, 16, 12), hair_d=(12, 8, 6),
                 lip=(110, 60, 50), iris=(40, 25, 15)),
}

MOUTH = {  # (half width, open height) in design units (head is 14 wide)
    "rest": (2.6, 0.0), "MBP": (2.4, 0.0), "etc": (2.4, 0.9), "AI": (2.8, 2.6), "E": (3.0, 1.3),
    "O": (1.9, 2.2), "U": (1.4, 1.4), "WQ": (1.2, 1.2), "FV": (2.4, 0.8), "L": (2.4, 1.7),
}


def _poly(d, pts, s, ox, oy, fill):
    d.polygon([(ox + x * s, oy + y * s) for x, y in pts], fill=fill)


def _ell(d, cx, cy, rx, ry, s, ox, oy, fill):
    d.ellipse([ox + (cx - rx) * s, oy + (cy - ry) * s, ox + (cx + rx) * s, oy + (cy + ry) * s], fill=fill)


def _rect(d, x0, y0, x1, y1, s, ox, oy, fill):
    d.rectangle([ox + x0 * s, oy + y0 * s, ox + x1 * s, oy + y1 * s], fill=fill)


def draw_person(name: str, W: int, H: int, mouth: str, eyes_open: bool, bob: float, bg) -> Image.Image:
    """Waist-up figure in a W x H panel. Design space: 44 units tall, figure centred on x=0."""
    c = P[name]
    big = Image.new("RGB", (W * SS, H * SS), bg)
    d = ImageDraw.Draw(big)
    # scale: a 44-unit figure fills the panel height; narrow panels crop the shoulders (like the video)
    s = H * SS / 44.0
    lift = 0.0
    if W / H > 1.2 and H < 30:            # wide, short panel (2x2 grid cells): head and shoulders
        s, lift = H * SS / 31.0, -1.5
    elif W / H < 0.6:                     # tall, narrow panel (strip / thirds): a little closer
        s, lift = H * SS / 38.0, -1.0
    ox, oy = W * SS / 2.0, (bob + lift) * s

    # background gradient (darker at the bottom)
    for i in range(0, H * SS, SS):
        k = 1.0 - 0.35 * i / (H * SS)
        d.rectangle([0, i, W * SS, i + SS], fill=tuple(int(v * k) for v in bg))

    # long hair behind the body (Kirstin)
    if name == "Kirstin":
        _poly(d, [(-10, 12), (10, 12), (13, 44), (-13, 44)], s, ox, oy, c["hair"])

    # torso
    shoulder = [(-6, 27), (6, 27), (17, 33), (19, 44), (-19, 44), (-17, 33)]
    if name == "Mitch":                   # black coat, high collar / scarf
        _poly(d, shoulder, s, ox, oy, (52, 56, 78))
        _poly(d, [(-7, 25), (7, 25), (9, 33), (0, 36), (-9, 33)], s, ox, oy, (90, 96, 124))
        _poly(d, [(-1, 34), (1, 34), (1.5, 44), (-1.5, 44)], s, ox, oy, (24, 26, 36))
        _poly(d, [(-17, 33), (-16, 33), (-18, 44), (-19, 44)], s, ox, oy, (110, 116, 150))   # rim light
        _poly(d, [(17, 33), (16, 33), (18, 44), (19, 44)], s, ox, oy, (110, 116, 150))
    elif name == "Scott":                 # red / black plaid jacket
        _poly(d, shoulder, s, ox, oy, (170, 20, 30))
        for x in range(-18, 19, 5):
            _rect(d, x, 27, x + 1.6, 44, s, ox, oy, (25, 10, 12))
        for y in range(30, 44, 5):
            _rect(d, -19, y, 19, y + 1.6, s, ox, oy, (25, 10, 12))
        _poly(d, [(-4, 27), (4, 27), (2, 44), (-2, 44)], s, ox, oy, (30, 30, 36))   # dark shirt
        _poly(d, [(-6, 27), (-2, 27), (-4, 38)], s, ox, oy, (200, 40, 45))          # lapels
        _poly(d, [(6, 27), (2, 27), (4, 38)], s, ox, oy, (200, 40, 45))
    elif name == "Kevin":                 # black / white Fair Isle sweater
        _poly(d, shoulder, s, ox, oy, (235, 235, 235))
        for y, col in ((31, (20, 20, 24)), (36, (20, 20, 24)), (41, (20, 20, 24))):
            _rect(d, -19, y, 19, y + 1.4, s, ox, oy, col)
            for x in range(-18, 19, 3):          # zigzag band
                _poly(d, [(x, y + 1.4), (x + 1.5, y + 3.2), (x + 3, y + 1.4)], s, ox, oy, col)
        _ell(d, 0, 27.5, 4.5, 1.8, s, ox, oy, (20, 20, 24))                        # neckline
    elif name == "Matt":                  # mustard cable sweater + long bead necklace
        _poly(d, shoulder, s, ox, oy, (215, 170, 30))
        for x in (-12, -6, 6, 12):
            _rect(d, x, 30, x + 1.2, 44, s, ox, oy, (170, 125, 15))
        for i in range(14):
            a = math.pi * (i / 13.0)
            bx, by = -6.5 * math.cos(a), 28 + 12 * math.sin(a)
            _ell(d, bx, by, 0.9, 0.9, s, ox, oy, (90, 55, 30))
    elif name == "Kirstin":               # red satin top
        _poly(d, [(-6, 28), (6, 28), (15, 33), (17, 44), (-17, 44), (-15, 33)], s, ox, oy, (215, 40, 40))
        _poly(d, [(-10, 34), (-6, 34), (-8, 44), (-12, 44)], s, ox, oy, (250, 110, 90))   # sheen
        _poly(d, [(-4, 28), (4, 28), (0, 33)], s, ox, oy, c["skin"])                     # v neck
        _poly(d, [(-13, 22), (-9, 22), (-11, 40), (-15, 38)], s, ox, oy, c["hair"])       # hair over shoulders
        _poly(d, [(13, 22), (9, 22), (11, 40), (15, 38)], s, ox, oy, c["hair"])

    # neck + head
    _rect(d, -2.8, 22, 2.8, 28, s, ox, oy, c["skin_d"])
    _ell(d, 0, 16, 7, 8.5, s, ox, oy, c["skin"])
    _ell(d, -7, 17, 1.2, 1.8, s, ox, oy, c["skin_d"])
    _ell(d, 7, 17, 1.2, 1.8, s, ox, oy, c["skin_d"])

    # hair
    if name == "Mitch":                   # red swept-up quiff, dark sides
        _poly(d, [(-7, 13), (-7.5, 8), (-4, 4), (3, 2.5), (8, 5), (7.5, 12), (4, 8), (-3, 9)], s, ox, oy, c["hair"])
        _poly(d, [(-7.5, 14), (-7.5, 10), (-6, 10), (-6, 15)], s, ox, oy, c["hair_d"])
        _poly(d, [(7.5, 14), (7.5, 10), (6, 10), (6, 15)], s, ox, oy, c["hair_d"])
    elif name == "Scott":                 # green top, lighter short sides, stubble
        _poly(d, [(-7, 12), (-6, 6), (-1, 3), (5, 4), (7.5, 8), (7, 12), (3, 8.5), (-3, 9)], s, ox, oy, c["hair"])
        _rect(d, -7.3, 10, -6, 15, s, ox, oy, c["hair_d"])
        _rect(d, 6, 10, 7.3, 15, s, ox, oy, c["hair_d"])
        _poly(d, [(-3.5, 23.2), (0, 24.6), (3.5, 23.2), (2, 23.6), (-2, 23.6)], s, ox, oy, (190, 150, 105))
    elif name == "Kirstin":               # long blonde hair, centre part, dark roots
        _poly(d, [(-8, 18), (-8.5, 9), (-4, 5), (0, 4.5), (4, 5), (8.5, 9), (8, 18), (6, 10), (0, 7), (-6, 10)], s, ox, oy, c["hair"])
        _poly(d, [(-1, 4.6), (1, 4.6), (0.4, 7.5), (-0.4, 7.5)], s, ox, oy, c["hair_d"])
    elif name == "Kevin":                 # short black hair
        _poly(d, [(-7, 12), (-6.5, 7), (-2, 5), (3, 5), (6.8, 7.5), (7, 12), (4, 9), (-4, 9)], s, ox, oy, c["hair"])
    elif name == "Matt":                  # high-top, beard
        _poly(d, [(-6.5, 11), (-6, 3), (6, 3), (6.5, 11), (4, 8.5), (-4, 8.5)], s, ox, oy, c["hair"])
        _poly(d, [(-7, 15), (-6.5, 21), (-3, 24.5), (0, 25.2), (3, 24.5), (6.5, 21), (7, 15), (5, 20.5), (-5, 20.5)], s, ox, oy, c["hair"])

    # eyes + brows
    for ex in (-3, 3):
        if eyes_open:
            _ell(d, ex, 15.5, 1.5, 1.2, s, ox, oy, (250, 250, 250))
            _ell(d, ex, 15.6, 0.9, 1.0, s, ox, oy, c["iris"])
            _ell(d, ex + 0.3, 15.2, 0.3, 0.3, s, ox, oy, (255, 255, 255))
        else:
            _rect(d, ex - 1.5, 15.6, ex + 1.5, 16.2, s, ox, oy, c["skin_d"])
        _rect(d, ex - 1.7, 12.8, ex + 1.7, 13.5, s, ox, oy, c["hair_d"] if name != "Kirstin" else (110, 70, 40))
    if name == "Kirstin":                 # lashes
        for ex in (-3, 3):
            _rect(d, ex - 1.8, 14.2, ex + 1.8, 14.6, s, ox, oy, (30, 20, 15))
    # blush
    if name in ("Kirstin", "Scott", "Mitch"):
        _ell(d, -4.5, 19, 1.3, 0.7, s, ox, oy, tuple(min(255, int(v * 1.0)) for v in (236, 150, 135)))
        _ell(d, 4.5, 19, 1.3, 0.7, s, ox, oy, (236, 150, 135))

    # mouth
    hw, oh = MOUTH.get(mouth, MOUTH["etc"])
    my = 21.0
    if oh <= 0.05:
        _rect(d, -hw, my - 0.3, hw, my + 0.4, s, ox, oy, c["lip"])
    else:
        _ell(d, 0, my + oh / 2 - 0.3, hw + 0.4, oh / 2 + 0.5, s, ox, oy, c["lip"])
        _ell(d, 0, my + oh / 2 - 0.3, hw, oh / 2, s, ox, oy, (60, 15, 20))
        if mouth in ("AI", "E", "FV"):
            _rect(d, -hw * 0.7, my - 0.3, hw * 0.7, my + 0.3, s, ox, oy, (245, 245, 240))

    return big.resize((W, H), Image.BOX)


# ---------------------------------------------------------------- layouts
def layout(names, W, H, strip):
    """[(name, x, y, w, h)] panels; 1 px black gaps like the video's borders."""
    names = [n for n in ORDER if n in names]
    n = len(names)
    out = []
    if n == 0:
        return out

    def cols(row, y, h):
        k = len(row)
        for i, nm in enumerate(row):
            x0 = round(i * W / k)
            x1 = round((i + 1) * W / k)
            out.append((nm, x0, y, x1 - x0 - (1 if i < k - 1 else 0), h))

    if n <= 3 or (n == 5 and strip):
        cols(names, 0, H)
    elif n == 4:
        h = H // 2
        cols(names[:2], 0, h - 1)
        cols(names[2:], h, H - h)
    else:                                 # 5: three over two
        h = H // 2
        cols(names[:3], 0, h - 1)
        cols(names[3:], h, H - h)
    return out


# ---------------------------------------------------------------- timing
def read_lyrics(xsq):
    txt = Path(xsq).read_text(encoding="utf-8")
    m = re.search(r'<Element type="timing" name="Lyrics">(.*?)</Element>', txt, re.S)
    if not m:
        sys.exit("no Lyrics timing track")
    layers = re.findall(r"<EffectLayer>(.*?)</EffectLayer>", m.group(1), re.S)

    def eff(layer):
        return [(int(s) / 1000, int(e) / 1000, lab) for lab, s, e in
                re.findall(r'<Effect label="([^"]*)" startTime="(\d+)" endTime="(\d+)"', layer)]
    return eff(layers[0]), eff(layers[1]), (eff(layers[2]) if len(layers) > 2 else [])


def bg_colours(video, dur):
    """Per-second background colour of the video (bright top band, black letterbox ignored), dimmed for LEDs."""
    if not video:
        return None
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", video, "-vf", "fps=2,scale=64:36", "-f", "rawvideo",
                          "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    fr = np.frombuffer(raw, np.uint8).reshape(-1, 36, 64, 3).astype(float)
    out = []
    for f in fr:
        lum = f.mean(axis=2)
        rows = np.where(lum.mean(axis=1) > 25)[0]
        if len(rows) == 0:
            out.append((10, 10, 14))
            continue
        top = f[rows[0]:rows[0] + 3].reshape(-1, 3)
        col = np.median(top, axis=0)
        # dim (the video's grey-white walls would wash the LEDs) but keep the hue
        k = 0.42 if col.mean() > 150 else 0.65
        out.append(tuple(int(v * k) for v in col))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("xsq")
    ap.add_argument("out")
    ap.add_argument("--size", default="66x44")
    ap.add_argument("--singers", default="F:/ShowFolderAI/SongWork/Pentatonix-12-Days-Of-Christmas/singers.json")
    ap.add_argument("--video", default=str(Path.home() / "Downloads/ptx12/Pentatonix-12-Days-Of-Christmas.mp4"))
    ap.add_argument("--duration", type=float, default=None)
    ap.add_argument("--video-offset", type=float, default=0.0, help="video time = sequence time + this (a trimmed start)")
    ap.add_argument("--preview", help="also write a 10x nearest-neighbour preview mp4")
    ap.add_argument("--sheet", help="contact sheet PNG of one frame per layout change")
    args = ap.parse_args()
    W, H = map(int, args.size.lower().split("x"))

    phrases, words, phon = read_lyrics(args.xsq)
    txt = Path(args.xsq).read_text(encoding="utf-8")
    dur = args.duration or int(re.search(r"<sequenceDuration>([\d.]+)", txt).group(1).split(".")[0])
    seg = json.load(open(args.singers))

    # the times are already on word starts (ptx12_split_singers writes singers.snapped.json)
    snapped = [(t, who) for t, who in seg]
    snapped.sort(key=lambda x: x[0])

    def who_at(t):
        cur = []
        for s, w in snapped:
            if s <= t + 1e-6:
                cur = w
        return cur

    # strip layout on the golden-rings phrases
    gold = [(p[0], p[1]) for p in phrases if "golden" in p[2].lower() or "rings" in p[2].lower()]

    def strip_at(t):
        return any(a - 0.3 <= t <= b + 0.3 for a, b in gold)

    def mouth_at(t):
        for a, b, lab in phon:
            if a <= t < b:
                return lab if lab in MOUTH else "etc"
        for a, b, lab in words:
            if a <= t < b:
                return "etc"
        return "rest"

    bgs = bg_colours(args.video, dur)
    rng = np.random.default_rng(12)
    blink = {n: set() for n in ORDER}
    for n in ORDER:
        t = rng.uniform(1, 4)
        while t < dur:
            for k in range(3):
                blink[n].add(int(t * FPS) + k)
            t += rng.uniform(2.5, 5.5)

    nfr = int(dur * FPS)
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-c:v", "rawvideo", "-pix_fmt", "rgb24", args.out],
                          stdin=subprocess.PIPE)
    prev_key, sheet = None, []
    beat = 60 / 113.0
    for i in range(nfr):
        t = i / FPS
        who = who_at(t)
        frame = Image.new("RGB", (W, H), (0, 0, 0))
        if who:
            bg = bgs[min(len(bgs) - 1, int((t + args.video_offset) * 2))] if bgs else (40, 40, 48)
            m = mouth_at(t)
            for j, (nm, x, y, w, h) in enumerate(layout(who, W, H, strip_at(t))):
                bob = 0.35 * math.sin(2 * math.pi * (t / (2 * beat)) + j * 1.3) if m != "rest" else 0.0
                im = draw_person(nm, w, h, m, i not in blink[nm], bob, bg)
                frame.paste(im, (x, y))
        else:                             # title card: fade a dim gold glow
            pass
        ff.stdin.write(frame.tobytes())
        key = (tuple(who), strip_at(t))
        if args.sheet and key != prev_key and who:
            sheet.append(frame)
        prev_key = key
    ff.stdin.close()
    ff.wait()
    print(f"wrote {args.out}: {nfr} frames {W}x{H}, {len(snapped)} singer changes")

    if args.preview:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", args.out, "-i", str(Path(args.xsq).with_suffix(".mp3")),
                        "-vf", "scale=iw*10:ih*10:flags=neighbor", "-c:v", "libx264", "-pix_fmt", "yuv420p",
                        "-crf", "18", "-c:a", "aac", "-shortest", args.preview])
        print("preview", args.preview)
    if args.sheet and sheet:
        k = min(len(sheet), 24)
        cols = 6
        rows = math.ceil(k / cols)
        S = 4
        sh = Image.new("RGB", (cols * (W * S + 6), rows * (H * S + 6)), (60, 60, 60))
        for n, fr in enumerate(sheet[:k]):
            sh.paste(fr.resize((W * S, H * S), Image.NEAREST), ((n % cols) * (W * S + 6), (n // cols) * (H * S + 6)))
        sh.save(args.sheet)
        print("sheet", args.sheet)


if __name__ == "__main__":
    main()

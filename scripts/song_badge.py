"""Song version of the round channel badge: song_badge.py BASE OUT.png [--song scripts/badges/<name>.json]

Without --song: only the wider gap before the last letter of the name. With it: the music notes come off, the ring lights take the
song's palette, the ribbon carries the title and the song's art (an SVG fragment beside the json, same name) goes on top.
json: {"title": "...", "palette": ["#rrggbb", ...]}. Art is drawn on the 1024 x 1024 badge; gradients / filters are in DEFS.
Keep the character inside x 400-640, y 350-622 (star above, words below). Needs Chrome, OpenCV and Segoe UI Black."""
import argparse
import base64
import json
import subprocess
import tempfile
from pathlib import Path

import cv2
import numpy as np

CHROME = "C:/Program Files/Google/Chrome/Application/chrome.exe"
LIGHTS = [(205, 296), (181, 335), (161, 376), (147, 420), (139, 466), (135, 513), (139, 560), (147, 606), (162, 651), (182, 694), (207, 733), (237, 769)]
BOTTOM = [(374, 862), (418, 877), (464, 886), (511, 888), (558, 886), (604, 877), (649, 862)]
DEFS = Path(__file__).parent / "badges" / "defs.svg"
GLOW = 'filter="url(#b3)" opacity=".55"'


def name_gap(im):
    """Turn the last letter right and the others left round the badge centre; the frame of the name panel stays put."""
    h, w = im.shape[:2]
    yy, xx = np.mgrid[:h, :w].astype(np.float32)
    r = np.hypot(xx - 512, yy - 512)
    a = np.degrees(np.arctan2(xx - 512, 512 - yy))
    src = a.copy()
    for k in range(268, 394):
        q = (r >= k) & (r < k + 1) & (abs(a) < 54)
        letter = np.interp(k, [290, 378], [47.9, 46.2]) + .5             # end of the lettering at this radius
        rim = np.interp(k, [292, 398], [51.2, 47.3])                     # inside of the panel's slanted side
        rim = max(rim, letter + .9)
        out = [-54, -rim, -letter - .7, 30.4, 34.3, letter + .7, rim, 54]
        inn = [-54, -rim, -letter, 32.9, 33.3, letter, rim, 54]
        src[q] = np.interp(a[q], out, inn)
    t = np.radians(src)
    moved = cv2.remap(im, (512 + r * np.sin(t)).astype(np.float32), (512 - r * np.cos(t)).astype(np.float32), cv2.INTER_CUBIC)
    return np.where((abs(src - a) > 1e-3)[..., None], moved, im)


def clean(im, palette):
    """Notes off, ribbon blank, ring lights recoloured."""
    h, w = im.shape[:2]
    v = cv2.cvtColor(im, cv2.COLOR_BGR2HSV)[..., 2]
    mask = np.zeros((h, w), np.uint8)
    for x0, y0, x1, y1, grow in ((228, 350, 274, 418, 9), (742, 350, 794, 412, 9), (764, 450, 814, 508, 13)):
        m = np.zeros((h, w), np.uint8)
        m[y0:y1, x0:x1] = (v[y0:y1, x0:x1] > 75) * 255
        mask |= cv2.dilate(m, np.ones((grow, grow), np.uint8))
    rb = im.astype(float)
    for x in range(322, 703):
        k = ((x - 512) / 190) ** 2
        e0, e1 = 758 + 8.5 * k, 815 + 8.5 * k
        ys = np.arange(int(e0), int(e1) + 1)
        f = np.linspace(0, 1, len(ys))[:, None]
        wt = (np.clip(np.minimum((ys - e0) / 3, (e1 - ys) / 3), 0, 1) * min(1, (x - 321) / 12, (703 - x) / 12))[:, None]
        rb[ys, x] = rb[ys, x] * (1 - wt) + (np.array([57, 32, 16.]) * (1 - f) + np.array([54, 30, 18.]) * f) * wt
    im = cv2.inpaint(np.uint8(rb), mask, 5, cv2.INPAINT_TELEA)
    hsv, src, wa = cv2.cvtColor(im, cv2.COLOR_BGR2HSV), im.astype(float), np.zeros((h, w))
    yy, xx = np.mgrid[:h, :w]
    for group in (LIGHTS, [(1023 - x, y) for x, y in LIGHTS], BOTTOM):
        for i, (x, y) in enumerate(group):
            rgb = [int(palette[i % len(palette)][j:j + 2], 16) for j in (1, 3, 5)]
            c = cv2.cvtColor(np.uint8([[rgb]]), cv2.COLOR_RGB2HSV)[0, 0]
            wt = np.clip((27 - np.hypot(xx - x, yy - y)) / 13, 0, 1)
            wa = np.maximum(wa, wt * wt * (3 - 2 * wt))
            hsv[wt > 0, 0] = c[0]
            hsv[wt > 0, 1] = np.minimum(hsv[wt > 0, 1], c[1])
    new = cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)
    return np.uint8(np.clip(new * wa[..., None] + src * (1 - wa[..., None]), 0, 255))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("base")
    ap.add_argument("out", type=Path)
    ap.add_argument("--song", type=Path)
    a = ap.parse_args()
    if a.out.exists():
        raise SystemExit(f"{a.out} exists - pick a new name")
    im = name_gap(cv2.imread(a.base))
    if not a.song:
        cv2.imencode(".png", im)[1].tofile(str(a.out))
        return print("saved", a.out)
    song = json.loads(a.song.read_text(encoding="utf8"))
    b64 = base64.b64encode(cv2.imencode(".png", clean(im, song["palette"]))[1]).decode()
    title = song["title"].upper()
    fit = 'textLength="350" lengthAdjust="spacingAndGlyphs"' if len(title) > 17 else ""
    word = (f'<text font-family="Segoe UI Black" font-size="{33 if len(title) > 14 else 38}" letter-spacing=".8" fill="#7deef7" text-anchor="middle" %s>'
            f'<textPath href="#rib" startOffset="50%%" {fit}>{title.replace("&", "&amp;")}</textPath></text>')
    svg = (f'<body style="margin:0;background:#000"><svg xmlns="http://www.w3.org/2000/svg" width="1024" height="1024" viewBox="0 0 1024 1024">'
           f'{DEFS.read_text(encoding="utf8")}<image href="data:image/png;base64,{b64}" width="1024" height="1024"/>'
           f'{a.song.with_suffix(".svg").read_text(encoding="utf8")}{word % GLOW}{word % ""}</svg>')
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        page, shot = Path(tmp) / "badge.html", Path(tmp) / "badge.png"
        page.write_text(svg, encoding="utf8")
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--user-data-dir={tmp}/prof", "--force-device-scale-factor=1",
                        "--window-size=1024,1024", f"--screenshot={shot}", page.as_uri()], capture_output=True, timeout=60, check=True)
        a.out.write_bytes(shot.read_bytes())
    print("saved", a.out)


if __name__ == "__main__":
    main()

"""For a projector that cannot cover the whole house: cut a narrower piece out of a projection video, its mask or the aiming picture.

    python projection_crop.py video IN.mp4 OUT.mp4 [LEFT RIGHT]      an UNMASKED master, 1920x1080
    python projection_crop.py picture IN.png OUT.png [LEFT RIGHT]    the aiming picture or the mask
    python projection_crop.py words [LEFT RIGHT]                     value of PROJECTION_WORDS for drawing a song whose words fit the piece
LEFT and RIGHT are layout inches (-54 .. 337 is the wall). Default -11 278.5 (user 2026-12-31): between the
inside edges of the leftmost and the rightmost window, 24.1 feet.
The piece fills the 1920 pixels, so everything keeps its size on the house once the projector is aimed with the cut aiming picture.
"""
import subprocess
import sys

import dream_projection as D


def area(a=-11.0, b=278.5):
    """Filter that cuts inches a..b and stretches them to the full width, same factor in height."""
    w = round((b - a) * D.S / 2) * 2
    h = min(1080, round(w * D.OUT_H / D.OUT_W / 2) * 2)              # 16:9 around the middle of the strip
    x, y = round(D.SX(a)), round(D.TOP + D.H / 2 - h / 2)
    if x < 0 or x + w > D.OUT_W or h < D.H:
        raise SystemExit(f"{a} .. {b} does not fit: stay within the picture, at least {D.H * D.OUT_W / D.OUT_H / D.S:.0f} inches wide")
    return f"crop={w}:{h}:{x}:{y},scale={D.OUT_W}:{D.OUT_H}:flags=lanczos"


if __name__ == "__main__":
    cmd, *rest = sys.argv[1:]
    if cmd == "words":
        a, b = map(float, rest or (-11, 278.5))
        print(f"{a + 6:g},{b - 6:g}")
    else:
        src, out, *ab = rest
        enc = [*D.ENC[:2], "-preset", "medium", *D.ENC[6:], *D.RATE, "-an", "-movflags", "+faststart"] if cmd == "video" else ["-frames:v", "1"]
        subprocess.run(["ffmpeg", "-v", "error", "-n", "-i", src, "-vf", area(*map(float, ab)), *enc, out], check=True)

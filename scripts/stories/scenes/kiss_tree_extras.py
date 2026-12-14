"""KISS 'Rock And Roll All Nite' - extra mega-tree moments from the user's own picture library (the pictures their
older KISS sequence used on the trees), --overlay after kiss_tree.py, in the gaps it leaves:

    python matrix_scenes.py stories/scenes/kiss_tree_extras.py SEQ --model "AA Mega Super Tree" --size 32x75 --overlay --out SEQ
    python matrix_scenes.py stories/scenes/kiss_tree_extras.py SEQ --model "AA Mega Tree" --size 28x50 --overlay --out SEQ

  v1      the dancing couple (DancingGirlnBoy.gif), then a car drives across the tree on the last two 'drive's
  v2      the drummer (drums-animated.gif) bangs along on the beats
  pre2    Santa with his guitar (guitar-santa.png) rocks on the beats after the disco ball
  hooks   NIGHT stacked on the 'night' of every other hook (the ones kiss_tree gives a pyro column, not ROCK)
  party   balloons (balloons-transparent.png) float up through the fireworks on the last 'party' of each chorus

The clip art is scaled to at most ~half the tree wide (a 360 tree shows the street about half its strings).
"""
import sys
from pathlib import Path

from PIL import Image, ImageEnhance, ImageSequence

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kiss_common as C  # noqa: E402
from kiss_common import GOLD, ICE, RED, WHITE, part, times  # noqa: E402

PREFIX = "kiss_tree2"
IMAGES = Path("E:/2023/ShowFolder3D/Images")


def frames(path):
    """The picture's frames as RGBA (a GIF's frames composed), cropped to what all frames cover, and the frame time."""
    im = Image.open(path)
    out = [f.convert("RGBA") for f in ImageSequence.Iterator(im)]
    box = None
    for f in out:
        b = f.getchannel("A").getbbox()
        if b:
            box = b if box is None else (min(box[0], b[0]), min(box[1], b[1]), max(box[2], b[2]), max(box[3], b[3]))
    return [f.crop(box) for f in out], (im.info.get("duration") or 100) / 1000.0


def shrink(im, w, fy):
    """Scale to w LEDs wide (tree rows stretched by fy), alpha-correct."""
    h = max(1, round(im.height * w / im.width * fy))
    return im.convert("RGBa").resize((w, h), Image.LANCZOS).convert("RGBA")


def punch(im, light=1.0, sat=1.0):
    """Brighter / more saturated clip art (dull greys and pinks read as mud on LEDs); alpha kept."""
    a = im.getchannel("A")
    rgb = ImageEnhance.Color(ImageEnhance.Brightness(im.convert("RGB")).enhance(light)).enhance(sat)
    rgb.putalpha(a)
    return rgb


def build(s):
    c = s.cues
    W, H = s.W, s.H
    X = W / 2
    Y = lambda f: H * f                                   # noqa: E731
    FW = 16 if W >= 30 else 14
    FY = round(0.7 * H / W, 2)
    end = c.duration - 0.25
    cache = {}

    def sprite(fname, w, light=1.0, sat=1.0):
        """Frame keys of a library picture at w LEDs wide, and its frame time."""
        if fname not in cache:
            fr, dt = frames(IMAGES / fname)
            stem = Path(fname).stem.replace("-", "_")
            keys = [s.image(f"{stem}_{w}x{H}_{i}", punch(shrink(f, w, FY), light, sat)) for i, f in enumerate(fr)]
            cache[fname] = keys, dt
        return cache[fname]

    def size(key):
        return s.size(key)

    def animate(keys, dt, p, q, x, y, z=20, fade_out=0.3):
        C.spinner(s, lambda k: keys[k % len(keys)], p, q, x, y, step=max(0.08, dt), steps=len(keys),
                  fade_out=fade_out, z=z)

    # v1: the dancing couple, then a car drives across the tree
    a, b = part("v1")
    keys, dt = sprite("DancingGirlnBoy.gif", FW)
    animate(keys, dt, 24.0, 30.2, X, Y(0.6))
    s.twinkle(24.0, 30.2, (RED, WHITE), count=10, z=10)
    s.wash(24.0, 30.2, (24, 2, 8), z=1, fade_in=0.3, fade_out=0.3)
    keys, dt = sprite("car-animated.gif", FW, 1.5, 1.6)
    cw = size(keys[0])[0]
    dv = times(s, "drive", 30.0, b)                 # on the verse's last two 'drive's (user: it came in too early)
    t0, t1 = (dv[0] - 0.1, min(b - 0.05, dv[-1] + 0.6)) if dv else (31.0, 35.2)
    CAR = (t0, t1)
    for i in range(int((t1 - t0) / 0.1)):
        p, q = t0 + i * 0.1, t0 + (i + 1) * 0.1
        f = i / max(1, int((t1 - t0) / 0.1) - 1)
        s.pic(keys[i % len(keys)], p, q, -cw / 2 + f * (W + cw), Y(0.78), z=20)
    s.wash(t0, t1, (2, 4, 20), z=1, fade_in=0.3, fade_out=0.3)

    # v2: the drummer bangs along on the beats
    keys, dt = sprite("drums-animated.gif", FW, 1.4, 1.5)
    p, q = 84.0, 91.6
    animate(keys, 0.125, p, q, X, Y(0.55))
    for t in c.bars_in(p, q - 0.5):
        s.ring(t, X, Y(0.55), GOLD, r=W * 0.7, width=1, dur=0.4, z=12)
    s.wash(p, q, (16, 4, 24), z=1, fade_in=0.3, fade_out=0.3)

    # pre2: Santa with his guitar, after the disco ball and before the bolts
    a, b = part("pre2")
    keys, _ = sprite("guitar-santa.png", FW)
    p, q = a + 6.8, b - 2.4
    s.show(keys[0], p, q, X, Y(0.55), enter="bottom", exit="fade", hits=c.beats_in(p + 0.5, q - 0.3), amp=2, z=20)
    s.twinkle(p, q, (GOLD, WHITE, RED), count=12, z=10)
    s.wash(p, q, (4, 14, 6), z=1, fade_in=0.3, fade_out=0.3)

    # hooks: NIGHT stacked on the 'night' of every other hook (kiss_tree puts ROCK on the others)
    step = 8 if H >= 60 else 7
    for j, t in enumerate(C.hooks(s)):
        if j % 2 == 0:
            continue
        tn = [u for u in times(s, "night", t, t + 3.0)]
        if not tn:
            continue
        p, q = max(tn[0], t + 1.62), min(tn[0] + 2.1, end)
        col, shade = [(GOLD, RED), (WHITE, RED), (ICE, RED)][(j // 2) % 3]
        y0 = Y(0.5) - step * 4 / 2
        for i, ch in enumerate("NIGHT"):
            s.letters(ch, p + i * 0.06, q, X, y0 + i * step, color=col, shade=shade, font=6, enter="drop",
                      exit="fade", z=30)
        s.wash(p, q, (2, 2, 20), z=1, fade_in=0.1, fade_out=0.2)

    # party: balloons float up through the fireworks on the last 'party' of each chorus
    keys, _ = sprite("balloons-transparent.png", 12 if W >= 30 else 10)
    bh = size(keys[0])[1]
    for a, z in C.SPANS:
        pt = times(s, "party", a, z)
        if not pt:
            continue
        p = pt[-1] + 0.1
        q = min(p + 2.6, end)
        s.pic(keys[0], p, q, X + 3, H + bh / 2, to=(X - 3, -bh / 2), z=19)

    # only the scenes with a backdrop cut the shader; the balloons float over it
    s.windows = [(24.0, 30.2), CAR, (84.0, 91.6), (part("pre2")[0] + 6.8, part("pre2")[1] - 2.4)]

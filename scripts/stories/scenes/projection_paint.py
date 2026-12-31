"""Painted backgrounds that move, and what goes on top of them: shared by the projector videos made from AI paintings.

Ground(folder, specs): the horizon of every painting lies on the line between wall and roof; water ripples. rockets, fall, shots of light.
make(): draws the unmasked master of a song file and copies it to where it is wanted (the mask is laid over live in FPP).
"""
import os
import shutil
import subprocess

from projection_kit import *  # noqa: F403

YS, XS = np.mgrid[0:H, 0:W].astype(np.float32)


class Ground:
    """specs: name -> (horizon, top of what is shown, ripple 0..1, gain of the roof[, x in the painting, inches it stands at, zoom])."""

    def __init__(self, folder, specs, cut=None):
        self.folder, self.specs, self.done, self.cut = folder, specs, {}, cut or {}      # cut: name -> share of the height left off below

    def picture(self, name):
        if name not in self.done:
            im = cv2.imread(str(self.folder / f"{name}.png"))
            if im is None:
                raise SystemExit(f"no picture {self.folder / name}.png: run the song's *_projection_art.py")
            im = im[8:-8 - int(self.cut.get(name, 0) * im.shape[0]), 14:-14, ::-1].astype(np.float32) / 255      # without the painter's edge
            hor, top, _, gain, *at = self.specs[name]
            x, stand, zoom = at or (0.5, W / 2 / S + WALL[0] - D.MARGIN, 1.0)      # the middle in the middle
            h, n = 784, round(W * zoom)
            a, b = (cv2.resize(v, (n, k), interpolation=cv2.INTER_AREA) for v, k in ((im[int(top * h):int(hor * h)], SPLIT), (im[int(hor * h):], H - SPLIT)))
            self.done[name] = np.concatenate([a, b * gain]), x * n - SX(stand)
        return self.done[name]

    def __call__(self, name, t, drift_=0.0):
        a, off = self.picture(name)
        live, xs, ys = self.specs[name][2], XS + off + drift_, YS
        if live:
            d = np.clip((YS - SPLIT) / (H - SPLIT), 0, 1)
            xs = xs + live * np.sqrt(d) * (5 * np.sin(YS * 0.32 + t * 2.6) + 4 * np.sin(YS * 0.13 - t * 1.7 + XS * 0.008))
            ys = YS + live * d * 3 * np.sin(XS * 0.03 + t * 1.9)
        return cv2.remap(a, xs.astype(np.float32), ys.astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)


class Cast:
    """Characters painted on a plain green or magenta screen: cut out, sized, bent and pasted. size: name -> share of the given width."""

    def __init__(self, folder, size):
        self.folder, self.size, self.cuts, self.made = folder, size, {}, {}

    def cutout(self, name):
        if name not in self.cuts:
            a = cv2.imread(str(self.folder / f"{name}.png"))[..., ::-1].astype(np.float32) / 255
            r, g, b = a[..., 0], a[..., 1], a[..., 2]
            magenta = a[5, 5, 0] > a[5, 5, 1]
            ex = (np.minimum(r, b) - g) if magenta else (g - np.maximum(r, b))
            al = np.clip(1 - (ex / np.maximum(a.max(2), .05) - .16) / .14, 0, 1)
            _, lab, st, _ = cv2.connectedComponentsWithStats((al > .5).astype(np.uint8))
            keep = cv2.dilate((lab == 1 + int(np.argmax(st[1:, 4]))).astype(np.uint8), np.ones((3, 3), np.uint8))
            al = cv2.GaussianBlur(cv2.erode(al * keep, np.ones((3, 3), np.uint8)), (0, 0), .8)
            c = a.copy()
            if magenta:
                c[..., 2] = np.minimum(b, np.maximum(g, b * .6))
            else:
                c[..., 1] = np.minimum(g, np.maximum(r, b))
            ys, xs = np.nonzero(al > .3)
            self.cuts[name] = np.dstack([c, al])[max(0, ys.min() - 2):ys.max() + 3, max(0, xs.min() - 2):xs.max() + 3]
        return self.cuts[name]

    def __call__(self, im, name, x, y, tall, t, f=1.0, turn=0.0, sway=1.0):
        """Standing at x with its foot at y, tall inches high; the top sways."""
        if f <= .03:
            return
        if tall * self.size.get(name, 1.0) * S < 8:
            return
        key = name, round(tall, 1)
        if key not in self.made:
            a = self.cutout(name)
            h = round(tall * self.size.get(name, 1.0) * S)
            a = cv2.resize(a, (round(a.shape[1] * h / a.shape[0]), h), interpolation=cv2.INTER_AREA)
            m = round(h * .08)
            a = cv2.copyMakeBorder(a, 2, 2, m, m, cv2.BORDER_CONSTANT, value=(0, 0, 0, 0))
            self.made[key] = np.ascontiguousarray(a), *np.mgrid[0:a.shape[0], 0:a.shape[1]].astype(np.float32)
        a, yy, xx = self.made[key]
        h = a.shape[0]
        a = cv2.remap(a, (xx + h * .06 * sway * math.sin(t * 6.7) * (1 - yy / h)).astype(np.float32), yy, cv2.INTER_LINEAR)
        paste(im, a, x, y + h * f / S / 2, f / S, 1.0, turn)


def rockets(im, t, shots, life=1.9):
    """Fireworks with long tails and a glow; light only adds. shots = (time, x, y, colour, size in inches, seed)."""
    live = [s for s in shots if 0 <= t - s[0] < life]
    if not live:
        return
    q = np.zeros((H // 2, W // 2, 3), np.float32)
    at = lambda x, y: (int(SX(x) * 8), int(SY(y) * 8))                                                              # noqa: E731
    for s, x, y, c, size, seed in live:
        d, r, n = t - s, np.random.default_rng(seed), 54
        fade = (1 - d / life) ** 0.8
        a, v = np.arange(n) * math.tau / n + r.uniform(-.06, .06, n), np.where(np.arange(n) % 3, 1.0, 0.55) * r.uniform(0.9, 1.05, n)
        for j in range(n):
            pt = []
            for back in (0.0, 0.10, 0.22, 0.36):
                dd = max(0.0, d - back)
                k = size * v[j] * (1 - math.exp(-dd * 3.0))
                pt.append(at(x + math.cos(a[j]) * k, y + math.sin(a[j]) * k * 0.85 - 4 * dd * dd))
            for i, g in ((2, 0.35), (1, 0.65), (0, 1.0)):
                cv2.line(q, pt[i + 1], pt[i], tuple(float(m) for m in (rgb(c) * 0.8 + 0.2 * (i == 0)) * g * fade), 3 if i == 0 else 2, cv2.LINE_AA, 4)
        if d < 0.15:
            cv2.circle(q, at(x, y), int(5 * S * 8 * (1 - d / 0.15)) + 8, (1., 1., .9), -1, cv2.LINE_AA, 4)
    im += up(q + 0.9 * cv2.GaussianBlur(q, (0, 0), 5))


def fall(im, t, n, cols, size=(2.6, 1.3), speed=13.0):
    """Petals or leaves that turn as they come down."""
    for i, (x, y, v) in enumerate(DROPS[200:200 + int(n)]):
        px = -60 + (x * 500 + 7 * t * v + 7 * math.sin(t * 1.3 * v + i)) % 500
        py = 216 - (y * 108 + speed * v * t) % 108
        k = abs(math.sin(t * 2.1 * v + i))
        cv2.ellipse(im, (int(SX(px)), int(SY(py))), (int(size[0] * S), max(2, int(size[1] * S * (0.3 + 0.7 * k)))), math.degrees(t * v + i), 0, 360,
                    tuple(float(c) * (0.75 + 0.25 * k) for c in rgb(cols[i % len(cols)])), -1, cv2.LINE_AA)


def make(script, master, out):
    """Draw the unmasked master and put a copy at out; out only appears once it is complete."""
    if out.exists():
        raise SystemExit(f"{out} exists: move it away first")
    for p in (master, out):
        p.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run([sys.executable, script, "video", str(master), "--master"], check=True)
    part = out.with_suffix(".part")
    shutil.copyfile(master, part)
    os.replace(part, out)
    print(out)

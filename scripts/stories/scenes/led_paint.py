"""Paint lit, shaded pictures for small matrices: draw big, light it, then shrink to one sample per LED.

Shapes are signed distances (negative inside) in LED units, x right, y down. Paint.solid() turns a shape into a rounded
form lit by a key light, a rim light and any nearby lamps (a glowing heart, a window), so objects belong to their scene.
Paint.stamp() places exact single LEDs after the shrink: use it for eyes and glints, which blur if they are painted.
Colours are 0-255 LED values. Reference story: eotw_minis_v2.py.
"""
import math

import numpy as np
from PIL import Image


def col(c):
    return np.asarray(c, np.float32) / 255


def mix(a, b, u):
    return tuple(x + (y - x) * u for x, y in zip(a, b))


def ease(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


def smin(a, b, k):
    """Union of two shapes with a soft joint k LEDs wide (a neck, a wing root)."""
    h = np.clip(0.5 + 0.5 * (b - a) / k, 0, 1)
    return b + (a - b) * h - k * h * (1 - h)


class Paint:
    def __init__(self, W, H, ss=6):
        self.W, self.H, self.ss = W, H, ss
        self.X, self.Y = np.meshgrid((np.arange(W * ss, dtype=np.float32) + 0.5) / ss,
                                     (np.arange(H * ss, dtype=np.float32) + 0.5) / ss)
        self.start()

    def start(self):
        self.buf = np.zeros((self.H * self.ss, self.W * self.ss, 3), np.float32)
        self.stamps = []

    # ---- shapes
    def ell(self, x, y, rx, ry, rot=0.0):
        c, s = math.cos(rot), math.sin(rot)
        dx, dy = self.X - x, self.Y - y
        u, v = (dx * c + dy * s) / rx, (-dx * s + dy * c) / ry
        return (np.sqrt(u * u + v * v) - 1) * min(rx, ry)

    def cap(self, x0, y0, x1, y1, r0, r1=None):
        """A tapered stroke from (x0, y0) to (x1, y1)."""
        r1 = r0 if r1 is None else r1
        dx, dy = x1 - x0, y1 - y0
        u = np.clip(((self.X - x0) * dx + (self.Y - y0) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1)
        return np.hypot(self.X - x0 - u * dx, self.Y - y0 - u * dy) - (r0 + (r1 - r0) * u)

    def poly(self, pts):
        """Convex polygon."""
        a = sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(pts, pts[1:] + pts[:1]))
        sd = np.full_like(self.X, -1e9)
        for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]):
            n = math.hypot(x1 - x0, y1 - y0) * (1 if a > 0 else -1)
            sd = np.maximum(sd, ((self.X - x0) * (y1 - y0) - (self.Y - y0) * (x1 - x0)) / n)
        return sd

    def cover(self, sd, soft=0.0):
        return np.clip(0.5 - sd / max(1 / self.ss, soft), 0, 1)

    # ---- paint
    def over(self, mask, c, a=1.0):
        w = self.window(mask > 0.002)
        if w:
            m = (mask[w] * a)[..., None]
            self.buf[w] = self.buf[w] * (1 - m) + col(c) * m

    @staticmethod
    def window(on):
        """The box holding every True sample (small shapes then cost little), or None."""
        ys, xs = np.flatnonzero(on.any(1)), np.flatnonzero(on.any(0))
        return (slice(ys[0], ys[-1] + 1), slice(xs[0], xs[-1] + 1)) if len(ys) else None

    def dot(self, x, y, c, a=1.0):
        """One LED behind whatever is painted later (a star)."""
        w = np.s_[y * self.ss:(y + 1) * self.ss, x * self.ss:(x + 1) * self.ss]
        self.buf[w] = self.buf[w] * (1 - a) + col(c) * a

    def sky(self, stops):
        """Vertical gradient [(y, colour), ...]."""
        ys = [s[0] for s in stops]
        for k in range(3):
            self.buf[..., k] = np.interp(self.Y[:, :1], ys, [s[1][k] / 255 for s in stops])

    def glow(self, x, y, r, c, k=1.0):
        d2 = ((self.X - x) ** 2 + (self.Y - y) ** 2) / (r * r)
        self.buf += (np.exp(-d2) * k)[..., None] * col(c)

    def solid(self, sd, ramp, *, R=4.0, key=(-0.4, -0.7, 0.6), tint=(255, 255, 255), rim=None, rim_dir=(0.6, -0.7),
              lamps=(), a=1.0, paint=None):
        """A rounded form. ramp = (shadow, middle, light): shift the hue, not just the brightness. lamps =
        [(x, y, colour, strength, reach)]. paint = [(mask, ramp)] recolours parts (belly, wing) under the same light."""
        w = self.window(sd < 0.5 / self.ss)
        if not w or min(w[0].stop - w[0].start, w[1].stop - w[1].start) < 2:
            return
        sd, X, Y = sd[w], self.X[w], self.Y[w]
        d = np.clip(-sd, 0, R)
        gy, gx = np.gradient(np.sqrt(np.maximum(0, R * R - (R - d) ** 2)), 1 / self.ss)
        n = np.sqrt(gx * gx + gy * gy + 1)
        nx, ny, nz = -gx / n, -gy / n, 1 / n
        kl = math.sqrt(sum(v * v for v in key))
        lam = np.clip((nx * key[0] + ny * key[1] + nz * key[2]) / kl * 0.6 + 0.4, 0, 1)

        def shade(rp):
            return np.stack([np.interp(lam, (0.12, 0.55, 0.95), [c[k] / 255 for c in rp]) for k in range(3)], -1)
        img = shade(ramp)
        for m, rp in paint or ():
            img = img * (1 - m[w][..., None]) + shade(rp) * m[w][..., None]
        base = img
        img = img * col(tint)
        for x, y, c, s, reach in lamps:
            dx, dy = x - X, y - Y
            q = np.sqrt(dx * dx + dy * dy + 9)
            img = img + (np.clip((nx * dx + ny * dy + nz * 3) / q, 0, 1) * s / (1 + (q / reach) ** 2))[..., None] * \
                col(c) * (0.35 + base)
        if rim is not None:
            img = img + (np.clip(nx * rim_dir[0] + ny * rim_dir[1], 0, 1) ** 1.5)[..., None] * col(rim)
        m = (self.cover(sd) * a)[..., None]
        self.buf[w] = self.buf[w] * (1 - m) + img * m

    def stamp(self, x, y, c, a=1.0):
        """One exact LED, set after the shrink."""
        self.stamps.append((int(round(x)), int(round(y)), c, a))

    def out(self, sharpen=0.35, level=1.0):
        ss = self.ss
        b = np.clip(self.buf, 0, 1.25).reshape(self.H, ss, self.W, ss, 3).mean((1, 3))
        if sharpen:                                                      # brings edges back after the shrink
            p = np.pad(b, ((1, 1), (1, 1), (0, 0)), "edge")
            b = b + sharpen * (b - (p[:-2, 1:-1] + p[2:, 1:-1] + p[1:-1, :-2] + p[1:-1, 2:]) / 4)
        for x, y, c, a in self.stamps:
            if 0 <= x < self.W and 0 <= y < self.H:
                b[y, x] = b[y, x] * (1 - a) + col(c) * a
        return Image.fromarray((np.clip(b * level, 0, 1) * 255 + 0.5).astype(np.uint8), "RGB")

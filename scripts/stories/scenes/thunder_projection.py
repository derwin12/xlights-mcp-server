"""Garth Brooks 'The Thunder Rolls' - projection backdrop (user 2026-12-23): the storm, the drive and the waiting house.

Rain over a dark town; the roof is the road he drives, with the city passing on the wall; lamp light in every window
while she waits; THUNDER ROLLS on the roof with lightning; the storm at its worst; then the rain eases and the stars come out.
Objects and weather only. One soft flash per bolt, no strobe.
"""
from projection_kit import *  # noqa: F403
import thunder_common as T

setup("Garth Brooks - The Thunder Rolls", 225.4, "Garth-Brooks-The-Thunder-Rolls")
BEATS, BARS = SONG["beats"], SONG["bars"]
THUNDER = said("thunder")
STRIKES = sorted([*(THUNDER + 0.02), *said("strikes"), *said("storm", 90), 9.0, 14.5, *[b for b in BARS[::2] if 90 < b < 111 or 159 < b < 186], 193.0, 201.5, 209.0])
STRIKES = np.array([s for i, s in enumerate(STRIKES) if i == 0 or s - STRIKES[i - 1] > 1.2])
SPOT = [30, 238, 131, 20, 250, 48, 222]
R = np.random.default_rng(8)
AMBER, NEON = (255, 170, 60), T.NEON

# the city: two screens wide, so it can scroll past
CITY = np.zeros((HS, HW * 2, 4), np.float32)
x = 0
while x < HW * 2:
    w, h = int(R.uniform(28, 66)), int(R.uniform(0.35, 0.88) * HS)
    CITY[HS - h:, x:x + w] = (*(np.array((0.05, 0.06, 0.16)) * R.uniform(0.8, 1.6)), 1)
    for wy in range(HS - h + 6, HS - 6, 12):
        for wx in range(x + 5, min(x + w - 6, HW * 2 - 6), 11):
            if R.random() < 0.34:
                CITY[wy:wy + 6, wx:wx + 6, :3] = rgb([AMBER, (255, 214, 120), T.STEEL][int(R.integers(3))]) * R.uniform(0.6, 1.0)
    x += w + int(R.uniform(0, 10))


def clouds(t, k, speed):
    n = 0.6 * drift(CLOUD, t * speed, 0) + 0.4 * drift(CURL, t * speed * 1.7, math.sin(t * 0.3) * 6)
    return blend([(4, 3, 18), (26, 18, 74), (72, 76, 150), (150, 160, 215)], n * k)


def road(h, t, wet):
    """The lower roof as the road ahead: lines run towards the gutter."""
    z = 1 / (DOWN + 0.22)
    u = (RX - CX) / (0.30 + 0.70 * DOWN)
    c = np.zeros((*RX.shape, 3), np.float32) + rgb((26, 28, 56))
    c += drift(FINE, 0, -t * 60)[HS:, :, None] * wet * rgb((60, 80, 140)) * 0.5
    dash = (np.abs(u) < 8) & (np.mod(z * 1.3 + t * 2.6, 1) < 0.55)
    edge = np.abs(np.abs(u) - 215) < 7
    post = (np.abs(np.abs(u) - 262) < 12) & (np.mod(z * 1.3 + t * 2.6, 1) < 0.16)
    c[dash] = rgb((255, 236, 170))
    c[edge] = rgb((220, 226, 255)) * 0.85
    c[post] = rgb((255, 90, 30))
    c += (np.exp(-(np.abs(np.abs(u) - 75) / 60) ** 2) * (DOWN > 0.05) * (0.25 + 0.5 * DOWN) * 0.5)[..., None] * rgb((255, 240, 190))      # the headlights
    h[HS:] = c


def puddles(t, col, k):
    """Rain rings on the roof, one slice of time after another."""
    im = np.zeros((HH, HW, 3), np.float32)
    for j in range(16):
        s = t * 0.9 + j / 16
        n, d = int(s), s % 1
        r = np.random.default_rng(n * 16 + j)
        q = np.hypot(RX - r.uniform(-30, 400), (RY - r.uniform(120, 151)) * 2.4)
        im[HS:] += (np.exp(-((q - d * 34) / 3.2) ** 2) * (1 - d) * k)[..., None] * rgb(col)
    return im


def torrent(t):
    """Water rushing down the roof."""
    n = 0.5 * drift(TONGUE, 6 * math.sin(t), -t * 95) + 0.5 * drift(FINE, 0, -t * 150)
    return blend([(6, 6, 40), (30, 40, 130), (92, 142, 224), (225, 236, 255)], n * 1.15 - 0.1)


def frame(t):
    d, k = since(t, STRIKES)
    lit = math.exp(-d / 0.28)
    drive = on(t, *T.DRIVE, 1.5, 0.8)
    wait = max(on(t, 52.5, 76.0, 1.2, 0.8), on(t, 112.0, 143.0, 1.5, 0.6))
    storm = max(on(t, 40.5, 52.8, 0.4, 1), on(t, 76.0, 112.8, 0.4, 1.5), on(t, 142.8, 188, 0.4, 8))
    calm = ease((t - 196) / 14)
    h = clouds(t, 0.55 + 0.35 * storm + 0.7 * lit * (1 - drive) * (1 - wait), 14 + 40 * storm)
    h = h * (1 - 0.7 * calm)
    h[HS:] = h[HS:] * 0.5
    if storm > 0:
        h[HS:] = h[HS:] * (1 - storm) + torrent(t)[HS:] * storm * (0.65 + 0.35 * lit)
    if drive > 0:
        o = int(t * 34) % (HW * 2)
        c = np.roll(CITY, -o, 1)[:, :HW]
        g = h.copy()
        g[:HS] = h[:HS] * (1 - c[..., 3:]) + c[..., :3]
        road(g, t, 0.8)
        h = h * (1 - drive) + g * drive
    if wait > 0:
        lamp = 0.85 + 0.08 * math.sin(t * 7.3) * math.sin(t * 2.9)
        g = h * 0.35 + window_glow(AMBER, 19, 1.05 * lamp)
        g[HS:] = g[HS:] * 0.55 + rgb((10, 14, 50))
        g += puddles(t, (130, 170, 255), 0.95)
        if 112 < t < 122:                                            # his headlights sweep over the house
            g += shine(lerp(-90, 400, (t - 113.5) / 6.5), 180, 46, (255, 246, 210), 1.0) + shine(lerp(-130, 360, (t - 113.5) / 6.5), 132, 40, (255, 246, 210), 0.8)
        h = h * (1 - wait) + g * wait
    if t < 18:
        h += puddles(t, (110, 140, 230), 0.9 * on(t, 0, 18, 2, 1.5))
    if calm > 0:
        h += window_glow(AMBER, 14, 0.8 * calm)
        h += puddles(t, (110, 140, 230), 0.5 * calm * (1 - ease((t - 214) / 5)))
    im = up(np.clip(h, 0, 1).astype(np.float32))
    if calm > 0:
        D.stars(im, t, calm)
        D.moon(im, 236, 190, 11, ease((t - 203) / 5))
    if drive < 0.3 and wait < 0.5:
        bolt(im, d, 100 + k, SPOT[k % 7])
        if storm > 0.6 and k % 2:
            bolt(im, d - 0.12, 300 + k, SPOT[(k + 3) % 7])
        im = flash(im, d, 0.35, 0.30)
    rain = max(0.35, drive * 0.6, wait * 0.45, storm) * (1 - calm)
    streaks(im, t, 620 * rain, 150 + 90 * storm, 0.18 + 0.4 * storm, 8 + 6 * storm, (185, 205, 255), 3)
    for s in THUNDER:                                                # the title, word by word, shaking a little
        r = SONG_ROLLS[np.searchsorted(SONG_ROLLS, s)] if len(SONG_ROLLS) and s < SONG_ROLLS[-1] else s + 0.5
        if s <= t < r + 1.9:
            shake = math.sin(t * 41) * 1.2 * math.exp(-(t - s) / 0.5)
            roof_line(im, t, [("THUNDER", float(s)), ("ROLLS", float(r))], r + 1.9, ((255, 255, 255), T.NEONY), (10, 4, 50), a=round(4 + shake), b=round(318 + shake))
    shutters(im, t, 0.16 + 0.5 * storm + 0.25 * wait, [AMBER, (200, 110, 30)] if wait > 0.5 else [T.INDIGO, T.STEEL, T.VIOLET, NEON])
    return im * ease(t / 3.0) * (1 - ease((t - 217.5) / 7.0))


SONG_ROLLS = said("rolls")
use(frame)
if __name__ == "__main__":
    run([6, 14.6, 20, 30, 41.2, 42, 47.8, 56, 66, 78.2, 84.2, 90, 98.2, 105, 114.5, 117, 133, 144, 159, 170, 180, 195, 206, 214])

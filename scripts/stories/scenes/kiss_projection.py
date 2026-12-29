"""KISS 'Rock And Roll All Nite' (2026) - projection backdrop (user 2026-12-23): the house is the stage.

Speaker cones thump on the siding and stage lights sweep the roof; flames climb from the gutter before the hook; in the hook
the flames reach the eave and ROCK ROLL NITE lands on the roof word by word; confetti on 'party'; a last wall of sparks.
"""
from projection_kit import *  # noqa: F403
import kiss_common as K

setup("KISS - Rock And Roll All Nite (2026)", 164.2, "KISS-Rock-And-Roll-All-Nite")
BEATS, BARS = SONG["beats"], SONG["bars"]
ROCK, ROLL, NITE, PARTY, CRAZY = said("rock", 40), said("roll", 40), said("ni", 48), said("party"), said("crazy")
PRE = [(36.2, 46.2), (92.9, 109.0)]
HOOK = [(46.2, 75.6), (109.0, 153.4)]
COLS = [K.RED, K.GOLD, K.ICE, K.GREEN]
D.LUTS["kiss"] = D.lut([(40, 4, 10), K.RED, K.GOLD, K.RED, (60, 64, 90), K.ICE])
LAST = float(BEATS[BEATS < 158.6][-1])
SHOTS = [(float(b), [30, 236, 131, 300, 80, 190][k % 6], [196, 134][k % 2], COLS[k % 4], 32, k) for k, b in enumerate(BEATS[(BEATS > 146) & (BEATS < 159)][::2])]
X_CONES = [(31.5, 184, 24), (236.5, 184, 24)]
ROOF_CONES = [(8 + 76 * k, 134.5, 15.5) for k in range(5)]


def cone(im, x, y, r, hit, col):
    """A loudspeaker that jumps on the beat."""
    c = (int(SX(x)), int(SY(y)))
    for q, v in ((1.0, (0.16, 0.16, 0.22)), (0.90, (0.42, 0.42, 0.50)), (0.80 + 0.05 * hit, tuple(float(m) * (0.35 + 0.65 * hit) for m in rgb(col))),
                 (0.58 + 0.07 * hit, (0.12, 0.10, 0.16)), (0.30 + 0.10 * hit, tuple(float(m) for m in np.clip(rgb(col) * (0.5 + 0.5 * hit) + 0.35 * hit, 0, 1)))):
        cv2.circle(im, c, int(r * q * S), v, -1, cv2.LINE_AA)


def frame(t):
    beat, k = env(t, BEATS, 0.22), since(t, BEATS)[1]
    pre = max(on(t, a, b, 0.4, 0.3) * lerp(0.15, 1.0, (t - a) / (b - a)) for a, b in PRE)
    hook = max(on(t, a, b, 0.15, 0.5) for a, b in HOOK)
    talk = 1 - max(hook, 0)
    bar = max(0, since(t, BARS)[1])
    lamps = [(x, 118, 0.55 * math.sin(t * 1.3 + i * 1.1) + (0.25 if i < 3 else -0.25), COLS[(i + bar) % 4], 0.8 * talk + 0.35) for i, x in enumerate((-30, 50, 130, 210, 290, 380))]
    h = beams(t, lamps, 0.075, 95.0) + rgb((10, 6, 24))
    if hook > 0:
        h = h * (1 - hook) + fire(t, 0.62 + 0.16 * beat) * hook
        h += D.echo(t, BEATS[::2], 100, 5, 0.8, cols=[K.GOLD, (255, 255, 255)])[::2, ::2][:HH, :HW] * 0.45 * hook
    elif pre > 0:
        f = fire(t, 0.10 + 0.46 * pre + 0.10 * beat)
        h = np.maximum(h * (1 - 0.6 * pre), f)
    im = up(np.clip(h, 0, 1).astype(np.float32))
    show = t < 153.4
    if hook < 0.5 and pre < 0.5 and show:                            # the speakers of the verses
        kick = env(t, BEATS[::2], 0.2)
        for i, (x, y, r) in enumerate(X_CONES):
            cone(im, x, y, r, beat, COLS[(bar + i) % 4])
        for i, (x, y, r) in enumerate(ROOF_CONES):
            cone(im, x, y, r, kick if i % 2 else env(t, BEATS[1::2], 0.2), COLS[(bar + i) % 4])
    if hook >= 0.5:                                                  # bolts on the siding, one side after the other
        for i, g in enumerate(GAPS[:2]):
            on_ = 1.0 if k % 2 == i else 0.35
            m = (g[0] + g[1]) / 2
            z = np.array([(m + 10, 210), (m - 14, 184), (m + 1, 184), (m - 9, 160), (m + 17, 191), (m + 3, 191), (m + 17, 210)])
            q = np.array([(int(SX(a)), int(SY(b))) for a, b in z], np.int32)
            cv2.fillPoly(im, [q], tuple(float(v) * on_ for v in rgb((255, 255, 255) if on_ == 1 else (255, 60, 40))), cv2.LINE_AA)
            cv2.polylines(im, [q], True, (0.45, 0.0, 0.02), 7, cv2.LINE_AA)
    for s in ROCK:
        r = ROLL[np.searchsorted(ROLL, s)] if s < ROLL[-1] else s + 0.75
        n = NITE[np.searchsorted(NITE, r)] if len(NITE) and r < NITE[-1] and NITE[np.searchsorted(NITE, r)] - r < 1.5 else r + 0.7
        if s <= t < n + 1.0:
            roof_line(im, t, [("ROCK", float(s)), ("ROLL", float(r)), ("NITE", float(n))], n + 1.0, ((255, 255, 255), (255, 240, 120), (255, 255, 255)), (90, 0, 10), a=-8, b=330, gap=24)
    for s in PARTY:
        if s <= t < s + 1.5:
            roof_line(im, t, [("PARTY!", float(s))], s + 1.5, ((255, 255, 255),), (90, 0, 10), a=60, b=262)
        if s <= t < s + 2.6:
            confetti(im, t - s, 420, [K.GOLD, (255, 255, 255), K.RED, K.GREEN, K.ICE], on(t, s, s + 2.6, 0.1, 1.0))
    for s in CRAZY:
        im = np.clip(im + D.echo(t, np.array([s]), 90, 7, 1.2, cols=[K.RED]), 0, 1) if 0 <= t - s < 1.2 else im
    fireworks(im, t, SHOTS)
    if 153.4 < t:                                                    # riff out: a last flame and sparks
        im = np.clip(im + up(fire(t, lerp(0.75, 0.0, (t - 157.5) / 4))) * on(t, 153.4, 162.5, 0.1, 2), 0, 1)
        im = flash(im, t - LAST, 0.7, 0.7)
    shutters(im, t, 0.75, COLS)
    return im * ease(t / 0.6) * (1 - ease((t - 160.5) / 3.2))


use(frame)
if __name__ == "__main__":
    run([1, 6, 15, 23.2, 30, 37, 42, 45.8, 47, 49.8, 52.2, 58.7, 66, 80, 95, 106, 112.8, 121.8, 138, 141.6, 152.3, 155, 158.6, 161])

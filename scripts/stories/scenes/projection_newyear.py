"""U2 'New Year's Day' (2026): the projector video. The years run home to 2027, midnight goes round the world, the first sunrise.

    python projection_newyear.py stills OUT.png [t1,t2,..]
    python projection_newyear.py part OUT.mp4 FROM TO          a short piece, to judge the movement
    python projection_newyear.py make                          master (SongWork), copied unmasked for the Pi (Projection/For FPP); --masked cuts the windows out

Backgrounds are paintings (nyd_projection_art.py); their horizon lies on the line between wall and roof. A city is repeated every
205 inches, so that its landmark stands on both bare pieces of siding. Same parts, years and strikes as the sequence (nyd_common.py).
"""
import json
import os
import shutil
import subprocess
from pathlib import Path

from projection_kit import *  # noqa: F403
import nyd_common as N
import nyd_projection_art as A

NAME = "U2 - New Years Day (2026)"
setup(NAME, 252.0, "Projection-Playlist/newyear")
D.audio = lambda: None                                               # the beat comes from the sequence
BEATS, BARS = SONG["beats"], SONG["bars"]
CUES = D.MS.Cues.from_xsq(D.XSQ)
STRIKES = N.strikes(CUES)
STEP = 205.0 * S                                                     # from one bare piece of siding to the other
LEFT, RIGHT_ = (0.0, 63.0), (210.0, 263.5)
GOLD, WHITE = (255, 190, 50), (255, 255, 255)
SHUT = {"red": [(232, 18, 44), (255, 184, 30)], "cold": [(0, 200, 170), (128, 60, 235)], "gold": [(255, 184, 30), (128, 60, 235)]}

# name: (horizon, top of what is shown, x of the landmark (cities), how lively the ground is, gain of the roof)
ART = {"aurora": (.665, .20, None, .0, 1.0), "plain": (.555, .20, None, .0, .85), "village": (.672, .32, None, .0, 1.0), "violet": (.672, .28, None, 1, 1.35),
       "red": (.808, .40, None, .0, .8), "redgold": (.725, .30, None, .6, 1.1), "teal": (.675, .30, None, 1, 1.0),
       "sydney": (.600, .04, .345, 1, 1.7), "tokyo": (.670, .03, .507, 1, 1.7), "cairo": (.745, .14, .505, 1, 1.5), "paris": (.738, .02, .507, 1, 1.7),
       "london": (.710, .03, .508, 1, 1.5), "newyork": (.605, .03, .505, 1, 1.7), "lake": (.552, .16, None, 1, 1.35), "sunrise": (.562, .16, None, .4, 1.0)}
CITY = dict(zip([c for c, *_ in STRIKES], ("sydney", "tokyo", "cairo", "paris", "london", "newyork")))
P = N.P
PLAN = [(0.0, "aurora"), (23.04, "plain"), (37.48, "village"), (55.49, "plain"), (P["ch1"][0], "violet"), (P["v2"][0], "red"), (P["v3"][0], "redgold"),
        (P["ch2"][0], "teal"), (P["midnight"][0], "lake"), *[(a, CITY[c]) for c, a, _, _ in STRIKES], (P["final"][0], "lake"), (230.34, "violet"), (P["dawn"][0], "sunrise")]
STARTS = [s for s, _ in PLAN] + [D.SECS]
YS, XS = np.mgrid[0:H, 0:W].astype(np.float32)


@lru_cache(None)
def art_(name):
    """The painting, laid out once: horizon on the roof line, wider than the strip so that it can drift."""
    im = cv2.imread(str(A.ART / f"{name}.png"))
    if im is None:
        raise SystemExit(f"no picture {name}: run nyd_projection_art.py")
    im = im[..., ::-1].astype(np.float32) / 255
    im = im[:, 14:-14]                                               # the painter's edge would show as a line where it is mirrored
    h, w = im.shape[:2]
    hor, top, x, _, gain = ART[name]
    wall, roof = im[int(top * h):int(hor * h)], im[int(hor * h):]
    if x is None:
        a, b = (cv2.resize(v, (W, n), interpolation=cv2.INTER_AREA) for v, n in ((wall, SPLIT), (roof, H - SPLIT)))
        out = np.concatenate([a, b * gain])
        if name == "sunrise":                                        # the sun stands on the right bare piece of siding
            out = cv2.copyMakeBorder(out, 0, 0, 200, 0, cv2.BORDER_REFLECT)[:, :W + 40]
        return cv2.copyMakeBorder(np.ascontiguousarray(out), 0, 0, 120, 120, cv2.BORDER_REFLECT)
    n, lap = round(STEP), 70                                         # a tile of the city, its ends melted together
    a, b = (cv2.resize(v, (n + lap, k), interpolation=cv2.INTER_AREA) for v, k in ((wall, SPLIT), (roof, H - SPLIT)))
    t = np.concatenate([a, b * gain])
    f = np.linspace(0, 1, lap, dtype=np.float32)[None, :, None]
    tile = t[:, :n].copy()
    tile[:, :lap] = t[:, :lap] * f + t[:, n:] * (1 - f)
    shift = round(SX(31.5) + 120 - x * (n + lap))
    return np.roll(np.tile(tile, (1, 4, 1)), shift, 1)[:, :W + 240]


def ground(name, t):
    """The painting at t: water and northern lights move, open land drifts slowly past."""
    a, (_, _, x, live, _) = art_(name), ART[name]
    xs = XS + 120 + (0 if x or name == "sunrise" else 80 * math.sin(t * 0.07))
    ys = YS
    if live:                                                         # ripples, wider towards the gutter
        d = np.clip((YS - SPLIT) / (H - SPLIT), 0, 1)
        xs = xs + live * np.sqrt(d) * (5 * np.sin(YS * 0.32 + t * 2.6) + 4 * np.sin(YS * 0.13 - t * 1.7 + XS * 0.008))
        ys = YS + live * d * 3 * np.sin(XS * 0.03 + t * 1.9)
    if name == "aurora":
        u = np.clip(1 - YS / (SPLIT * 0.75), 0, 1)
        xs = xs + u * (34 * np.sin(XS * 0.006 + t * 0.8) + 16 * np.sin(XS * 0.017 - t * 1.1))
    im = cv2.remap(a, xs, ys, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    if name == "aurora":
        im[:SPLIT] *= (0.85 + 0.3 * np.sin(XS[:SPLIT] * 0.009 + t * 1.5))[..., None]
    return im


def flag(im, x, t, f):
    """A white flag on its pole, waving."""
    if f <= 0.02:
        return
    y1, n = 206.0, 26
    cv2.line(im, (int(SX(x - 24)), int(SY(157))), (int(SX(x - 24)), int(SY(157 + 53 * f))), (0.75, 0.6, 0.4), 9, cv2.LINE_AA)
    if f < 0.9:
        return
    w = lambda j: 3.4 * math.sin(j * 0.33 - t * 5) * min(1, j / 7)                                                  # noqa: E731
    for j in range(n):
        xa, xb, q = x - 23 + j * 1.8, x - 23 + (j + 1) * 1.8 + 0.2, 0.86 + 0.14 * math.cos(j * 0.33 - t * 5)
        p = np.array([(SX(xa), SY(y1 + w(j))), (SX(xb), SY(y1 + w(j + 1))), (SX(xb), SY(y1 - 29 + w(j + 1))), (SX(xa), SY(y1 - 29 + w(j)))]).round().astype(np.int32)
        cv2.fillConvexPoly(im, p, (q, q, min(1.0, q * 1.03)), cv2.LINE_AA)


def clock(im, x, t, strike):
    """A clock whose hands reach twelve at the strike."""
    c, r, left = (int(SX(x)), int(SY(184))), 25 * S, max(0.0, strike - t)
    cv2.circle(im, c, int(r), tuple(map(float, rgb(GOLD))), -1, cv2.LINE_AA)
    cv2.circle(im, c, int(r * .87), (0.05, 0.07, 0.36), -1, cv2.LINE_AA)
    for j in range(12):
        a = j * math.tau / 12
        cv2.circle(im, (int(c[0] + math.sin(a) * r * .72), int(c[1] - math.cos(a) * r * .72)), int(r * (.10 if j % 3 == 0 else .06)), (1., 1., 1.), -1, cv2.LINE_AA)
    for a, n, w in ((-left * math.tau / 14.4, .64, 9), (-left * math.tau / 14.4 / 12 - .0, .42, 14)):
        cv2.line(im, c, (int(c[0] + math.sin(a) * r * n), int(c[1] - math.cos(a) * r * n)), (1., 1., 1.), w, cv2.LINE_AA)


def rockets(im, t):
    """Fireworks with long tails and a glow; light only adds."""
    live = [s for s in SHOTS if 0 <= t - s[0] < 1.9]
    if not live:
        return
    q = np.zeros((H // 2, W // 2, 3), np.float32)
    at_ = lambda x, y: (int(SX(x) * 8), int(SY(y) * 8))                                                             # noqa: E731
    for s, x, y, c, size, seed in live:
        d, r = t - s, np.random.default_rng(seed)
        fade, n = (1 - d / 1.9) ** 0.8, 54
        a, v = np.arange(n) * math.tau / n * 1.0 + r.uniform(-.06, .06, n), np.where(np.arange(n) % 3, 1.0, 0.55) * r.uniform(0.9, 1.05, n)
        for j in range(n):
            pt = []
            for back in (0.0, 0.10, 0.22, 0.36):
                dd = max(0.0, d - back)
                k = size * v[j] * (1 - math.exp(-dd * 3.0))
                pt.append(at_(x + math.cos(a[j]) * k, y + math.sin(a[j]) * k * 0.85 - 4 * dd * dd))
            for i, g in ((2, 0.35), (1, 0.65), (0, 1.0)):
                cv2.line(q, pt[i + 1], pt[i], tuple(float(m) for m in (rgb(c) * 0.8 + 0.2 * (i == 0)) * g * fade), 3 if i == 0 else 2, cv2.LINE_AA, 4)
        if d < 0.15:
            cv2.circle(q, at_(x, y), int(5 * S * 8 * (1 - d / 0.15)) + 8, (1., 1., .9), -1, cv2.LINE_AA, 4)
    q = q + 0.9 * cv2.GaussianBlur(q, (0, 0), 5)
    im += up(q)


def shots():
    """Every firework: (time, x, y, colour, size, seed)."""
    cols, out, r = [(255, 190, 50), (255, 70, 120), (60, 230, 200), (170, 110, 255), (255, 255, 255)], [], np.random.default_rng(27)

    def burst(t, big=1.0):
        k = len(out)
        for i, x in enumerate((31.5, 236.5)):
            out.append((t + 0.12 * i, x + r.uniform(-9, 9), r.uniform(184, 196), cols[(k + i) % 5], r.uniform(25, 31) * big, k + i))
        out.append((t + 0.22, r.uniform(60, 260), r.uniform(132, 140), cols[(k + 3) % 5], 21 * big, k + 9))         # its light on the roof
    for v in BARS[(BARS > P["midnight"][0] - .1) & (BARS < P["midnight"][1] - .5)]:
        burst(v, 1.15)
    for _, _, s, e in STRIKES:
        for v in BEATS[(BEATS > s - .1) & (BEATS < min(e - 1.2, s + 5.2))][::3]:
            burst(v)
    for v in BEATS[(BEATS > P["final"][0] - .1) & (BEATS < P["final"][1] - .8)][::3]:
        burst(v, 1.1)
    return out


SHOTS = shots()
AGAIN = said("again", 210)


_kit = local_paths.WORK / "U2-New-Years-Day/drums.json"              # the record's own snare; without it every other beat
HITS = [v for v in json.loads(_kit.read_text())["snare"] if P["riff"][0] - .1 < v < P["riff"][1]] if _kit.exists() else [
    v for v in BEATS if P["riff"][0] - .1 < v < P["riff"][1]][1::2]


def drums(im, t):
    im += D.echo(t, HITS, speed=55.0, width=5.0, life=0.85, cols=[(150, 255, 235), (190, 150, 255)]) * 0.6


def years(im, t, where, v=1.0):
    y, d = str(N.year_at(t)), since(t, BEATS)[0]
    fill = tuple(int(a + (255 - a) * 0.5 * max(0.0, 1 - d / 0.3)) for a in GOLD)
    if where == "roof":
        word(im, y, 72.0, 250.0, 120.5, 151.0, v, fill)
    else:
        for a, b in (LEFT, RIGHT_):
            word(im, y, a, b, 168.0, 202.0, v, fill)


def scene(t, n):
    s, name = PLAN[n]
    e, d = STARTS[n + 1], t - s
    im = ground(name, t)
    beat = env(t, BEATS, 0.3)
    im += up(window_glow(GOLD if name not in ("red", "redgold") else (255, 90, 40), 5.0, 0.12 + 0.38 * beat).astype(np.float32))
    into = lambda a, z=1e9: on(t, a, z, 0.4, 0.4)                                                                  # noqa: E731
    if n == 0:
        if t > P["intro"][1] - .1:                                   # the drums come in: rings leave the windows
            drums(im, t)
        snow(im, t, 170, 1.2)
        years(im, t, "roof", into(2.0, P["intro"][1] + 3.6))
    elif n == 1:
        drums(im, t)
        snow(im, t, 240, 1.3, 16)
        for x in (33.0, 238.0):
            flag(im, x, t, ease(d / 0.8))
    elif name in ("village", "plain"):
        snow(im, t, 170, 1.2)
        years(im, t, "roof")
    elif n == 4:                                                     # first chorus: shooting stars on the bars
        for k, b in enumerate(BARS[(BARS > s - .1) & (BARS < e)]):
            q = (t - b) / 1.1
            if 0 <= q < 1:
                x, y = (-10 + 110 * (k % 3)) + 95 * q, 210 - 46 * q
                for j in range(8):
                    cv2.line(im, (int(SX(x - 4 * j)), int(SY(y + 1.94 * j))), (int(SX(x - 4 * j - 4)), int(SY(y + 1.94 * j + 1.94))),
                             tuple(float(v) for v in rgb((255, 240, 200)) * (1 - q * q)), 9 - j, cv2.LINE_AA)
        years(im, t, "wall")
    elif name == "red":
        snow(im, t, 150, 1.2, 14)
        for x in (33.0, 238.0):
            flag(im, x, t, ease(d / 0.8))
        years(im, t, "roof")
    elif name == "redgold":
        years(im, t, "wall")
    elif name == "teal":
        for x in (31.5, 236.5):
            clock(im, x, t, N.FLIP)
        years(im, t, "roof")
    elif name == "sunrise":
        im = np.clip((im - 0.25 * im.min(2, keepdims=True)) * np.float32((1.08, 0.9, 0.95)) * (0.75 + 0.5 * ease(d / 2.5)), 0, 1.2)          # purer colours, brighter as it rises
        im += up(shine(236.5, 160, 50 + 6 * math.sin(t), (255, 150, 20), 0.3 * ease(d / 3)).astype(np.float32))
        word(im, "2027", 72.0, 250.0, 120.5, 151.0, ease(d / 0.8), WHITE, (150, 40, 40))
    elif name in CITY.values():
        c, a, strike, _ = next(v for v in STRIKES if CITY[v[0]] == name)
        im *= 0.92 + 0.12 * beat
        rockets(im, t)
        w = 24.0 * len(c)
        word(im, c, 161 - w / 2, 161 + w / 2, 122.0, 149.0, into(a + 0.3, strike), WHITE)
        years(im, t, "roof", into(strike, strike + 3.6))
    else:                                                            # midnight and the last choruses
        im *= 0.85
        rockets(im, t)
        confetti(im, t, 150, [GOLD, WHITE, (0, 200, 170), (255, 104, 60)])
        if name == "lake" and n < 12:
            years(im, t, "roof")
        else:
            years(im, t, "wall" if name == "violet" else "roof", max([into(b - .1, b + 2.4) for b in AGAIN if b - .1 <= t < b + 2.4] or [0]) if t > P["final"][0] + 3.6 else 1.0)
    if n and t >= N.FLIP:
        im = flash(im, t - N.FLIP, 0.9, 0.7)
    return np.clip(im, 0, 1)


def frame(t):
    n = max(0, sum(t >= s for s in STARTS[:-1]) - 1)
    im, fade = scene(t, n), 0.12 if abs(STARTS[n] - N.FLIP) < .1 else 0.7
    if n and t - STARTS[n] < fade:
        f = ease((t - STARTS[n]) / fade)
        im = scene(t, n - 1) * (1 - f) + im * f
    name = PLAN[n][1]
    shutters(im, t, 0.7, SHUT["red" if name in ("red", "redgold", "sunrise") else "gold" if t >= N.FLIP else "cold"])
    return im * ease((t + 0.3) / 1.2) * (1 - ease((t - 246.5) / 5.2))


use(frame)


def make(masked=False):
    import projection_mask as M
    base = local_paths.WORK / "Projection-Playlist/masters"
    base.mkdir(parents=True, exist_ok=True)
    master, png, tmp, out = base / f"{NAME}.mp4", base / "newyear.mask.png", base / "newyear.cut.mp4", local_paths.FPP / f"{NAME}.mp4"
    if out.exists():
        raise SystemExit(f"{out} exists: move it away first")
    subprocess.run([sys.executable, __file__, "video", str(master), "--master"], check=True)
    if masked:                                                       # normally FPP lays the mask over live
        M.mask(str(png))
        M.apply(str(master), str(png), str(tmp))
    part = out.with_suffix(".part")                                  # the FPP folder only ever receives a finished file
    shutil.copyfile(tmp if masked else master, part)
    os.replace(part, out)
    tmp.unlink(missing_ok=True)
    print(out)


if __name__ == "__main__":
    cmd, *rest = [v for v in sys.argv[1:] if v not in ("--master", "--masked")]
    D.WORK.mkdir(parents=True, exist_ok=True)
    if cmd == "stills":
        D.stills(rest[0], [float(v) for v in rest[1].split(",")] if len(rest) > 1 else
                 [5, 16, 30, 46, 65, 74.2, 85, 105, 128, 145, 151, 153.5, *[a + 2 for _, a, _, _ in STRIKES], *[m + .8 for _, _, m, _ in STRIKES], 217, 226, 235, 246])
    elif cmd == "part":
        D.part_video((rest[0], round(float(rest[1]) * D.FPS), round(float(rest[2]) * D.FPS)))
    elif cmd == "video":
        D.video(rest[0])
    elif cmd == "make":
        make("--masked" in sys.argv)

"""Shared drawing and timing for SIENNA SPIRO 'The End Of The World' stories (2026).

The video is one singer in a dark ruffled dress on a round pale stage, strings around her, a harp, and a blue wall with
everyone in silhouette. The words give the rest: sun, sea, birds, stars, morning, heart, tears, goodbye.
T holds the section and word times (seconds), measured from the song's bars and the lyric track.
"""
import math


ICE, STEEL, NIGHT, DEEP = (200, 222, 255), (90, 130, 215), (3, 6, 26), (8, 22, 70)
GOLD, AMBER, ROSE, VIOLET = (255, 196, 60), (255, 130, 30), (255, 90, 130), (140, 100, 255)
WHITE, TEAL, SLATE, SKIN = (255, 255, 255), (30, 190, 210), (92, 96, 160), (250, 206, 180)
HAIR = (120, 74, 54)

T = dict(sun=9.06, sun_end=12.0, sea=16.06, shore=17.74, h1=21.2, love1=30.4, v2=33.8, birds=37.34, stars=44.04,
         h2=49.1, lost=57.96, h2z=61.25, wake=63.26, morning=64.98, same=68.8, cant=76.1, life=82.9, v3=89.6, heart=92.82,
         eyes=99.9, cry=101.46, h3=104.5, bye1=114.38, key=117.175, h4=132.7, bye2=143.4, hush=147.5, swell=149.825,
         outro=159.675)


def img(s, name, w, h, fn):
    return s.drawn(name, w, h, lambda d, im: fn(d, im))


def blob(d, box, c):
    d.ellipse(box, fill=tuple(c) + (255,))


def line(d, pts, c, w=1):
    d.line(pts, fill=tuple(c) + (255,), width=w)


def poly(d, pts, c):
    d.polygon(pts, fill=tuple(c) + (255,))


def washes(s, spans, end):
    """Background colours that melt into each other: each fades in over the one before."""
    for i, (t, c) in enumerate(spans):
        nxt = spans[i + 1][0] if i + 1 < len(spans) else end
        s.wash(t, min(end, nxt + 1.6), c, z=-20 + i, fade_in=1.5, fade_out=2.0 if i + 1 == len(spans) else 0)


def sun(s, r, c=GOLD, rays=True, rot=0.0, name="sun"):
    n = r * 2 + 1 + (8 if rays else 0)

    def f(d, im):
        m = n // 2
        if rays:
            for k in range(8):
                a = rot + k * math.pi / 4
                line(d, [(m + (r + 2) * math.cos(a), m + (r + 2) * math.sin(a)),
                         (m + (r + 4) * math.cos(a), m + (r + 4) * math.sin(a))], AMBER)
        blob(d, [m - r, m - r, m + r, m + r], AMBER)
        blob(d, [m - r + 1, m - r + 1, m + r - 1, m + r - 1], c)
    # image() crops to the picture, so both ray angles are drawn on a canvas with marked corners kept equal in size
    return img(s, f"{name}_{r}_{int(rays)}_{int(rot * 100)}", n, n, f)


def moon(s, r, phase=0.0):
    """phase 0 = full, towards 1 = thin crescent."""
    n = 2 * r + 1

    def f(d, im):
        blob(d, [0, 0, n - 1, n - 1], (225, 232, 255))
        if phase:
            off = round((1 - phase) * n)
            d.ellipse([off, -1, off + n, n - 2], fill=(0, 0, 0, 0))
        elif r > 2:
            d.point([(r - 1, r - 1), (r + 1, r + 1)], fill=(170, 185, 225, 255))
    return img(s, f"moon_{r}_{int(phase * 100)}", n, n, f)


def star(s, big=False, c=ICE):
    def f(d, im):
        if big:
            line(d, [(2, 0), (2, 4)], c)
            line(d, [(0, 2), (4, 2)], c)
            d.point((2, 2), fill=(255, 255, 255, 255))
        else:
            line(d, [(1, 0), (1, 2)], c)
            line(d, [(0, 1), (2, 1)], c)
    return img(s, f"star_{int(big)}_{'%02x%02x%02x' % tuple(c)}", 5 if big else 3, 5 if big else 3, f)


def bird(s, up, c=ICE, big=True):
    rows = {(True, True): ["#.......#", "##.....##", ".##...##.", "..##.##..", "...###...", "....#...."],
            (False, True): ["...###...", ".#######.", "##..#..##", "#...#...#"],
            (True, False): ["#...#", "##.##", "..#.."], (False, False): [".###.", "#.#.#"]}[(up, big)]
    return img(s, f"bird_{int(up)}_{int(big)}_{'%02x%02x%02x' % tuple(c)}", len(rows[0]), len(rows), lambda d, im: [
        d.point((x, y), fill=tuple(c) + (255,)) for y, r in enumerate(rows) for x, ch in enumerate(r) if ch == "#"])


def fly(s, t0, t1, a, b, c=ICE, big=True, z=20, step=0.3):
    """A bird flapping from a to b."""
    n = max(2, round((t1 - t0) / step))
    for k in range(n):
        u, v = k / n, (k + 1) / n
        p = [(a[0] + (b[0] - a[0]) * q, a[1] + (b[1] - a[1]) * q + 1.5 * math.sin(q * 9)) for q in (u, v)]
        s.pic(bird(s, k % 2 == 0, c, big), t0 + (t1 - t0) * u, t0 + (t1 - t0) * v, *p[0], to=p[1], z=z)


HEART = [".##...##.", "####.####", "#########", "#########", ".#######.", "..#####..", "...###...", "....#...."]


def heart(s, scale=1, side="", c=ROSE):
    """A heart; side 'l' / 'r' is one half with a jagged edge."""
    def f(d, im):
        for y, r in enumerate(HEART):
            for x, ch in enumerate(r):
                cut = 4 + (1 if (y // 1) % 2 else 0)
                if ch != "#" or (side == "l" and x >= cut) or (side == "r" and x < cut):
                    continue
                col = (255, 200, 215) if (x, y) in ((2, 1), (1, 1), (1, 2)) else c
                d.rectangle([x * scale, y * scale, (x + 1) * scale - 1, (y + 1) * scale - 1], fill=tuple(col) + (255,))
    return img(s, f"heart_{scale}{side}_{'%02x%02x%02x' % tuple(c)}", 9 * scale, 8 * scale, f)


def tear(s, big=False):
    rows = ["..#..", "..#..", ".###.", "#####", "#####", ".###."] if big else [".#.", "###", "###", ".#."]
    return img(s, f"tear_{int(big)}", len(rows[0]), len(rows), lambda d, im: [
        d.point((x, y), fill=((255, 255, 255, 255) if (x, y) == (1, len(rows) - 3) else (90, 180, 255, 255)))
        for y, r in enumerate(rows) for x, ch in enumerate(r) if ch == "#"])


def beatpulse(s, small, large, t0, t1, x, y, z=22):
    """Two sizes swapped like a heartbeat: large for 0.2 s on each beat."""
    bs = [b for b in s.cues.beats_in(t0 + 0.05, t1 - 0.3)]
    t = t0
    for b in bs:
        s.pic(small, t, b, x, y, z=z)
        s.pic(large, b, b + 0.2, x, y, z=z)
        t = b + 0.2
    s.pic(small, t, t1, x, y, fade_out=0.3, z=z)

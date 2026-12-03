"""Jason Mraz 'Snow in San Diego' - Matrix - 2R (48x32): the city across the bay.

    python matrix_scenes.py stories/scenes/sandiego_2r.py SEQ --model "Matrix - 2R" --size 48x32 --out SEQ

  stanza 1     daytime: the downtown skyline across the bay, the long blue bridge arching to the island, a sailboat
               with a lit mast-tree crossing, the sun in a Santa hat
  hook 1       grey sky, the first snow on the city, SAN DIEGO across the water on each hook word
  bridge       night: the windows and the bridge lit in Christmas colours; on 'dark' the city's lights go out row by
               row, the moon and the snow are left
  hook 2       flurries, the lights come back on bar by bar, 619 / 760
  instrumental sunset, two sailboats race, the skyline sparkles
  hook 3       snow on everything, ACAPULCO; a gold star over the skyline and a heart at the end
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from sandiego_common import (DAY_BOT, DAY_TOP, DEEP, DUSK_BOT, DUSK_TOP, GOLD, GREEN, ICE, NIGHT, RED,  # noqa: E402
                             SNOW_BOT, SNOW_TOP, WHITE, art, choruses, sky, snowfall, times)

PREFIX = "sandiego_2r"
TOWERS = [(3, 10), (8, 15), (13, 11), (18, 19), (23, 13), (28, 17), (33, 9), (38, 14), (43, 11)]   # (x, height)


def skyline(s, lit, snowy=False):
    """The downtown towers along the far shore; lit = how many window rows glow (0 = dark)."""
    W, H = s.W, 22

    def draw(d, im):
        for i, (x, h) in enumerate(TOWERS):
            col = (70, 80, 110, 255) if not snowy else (110, 120, 150, 255)
            d.rectangle([x - 2, H - h, x + 2, H - 1], fill=col)
            if snowy:
                d.line([(x - 2, H - h), (x + 2, H - h)], fill=(255, 255, 255, 255))
            for r, y in enumerate(range(H - h + 2, H - 1, 2)):
                if r < lit:
                    c = ((255, 220, 120), (230, 0, 24), (0, 176, 48), (255, 220, 120))[(i + r) % 4]
                    d.point((x - 1, y), fill=c + (255,))
                    d.point((x + 1, y), fill=c + (255,))
    return s.drawn(f"sd_city{lit}{'s' if snowy else ''}", W, H, draw)


def bay(s):
    W = s.W

    def draw(d, im):
        for y in range(8):
            d.line([(0, y), (W - 1, y)], fill=(0, 60 + y * 10, 120 + y * 8, 255))
        for x in range(0, W, 5):
            d.point((x + 2 * ((x // 5) % 2), 2 + (x // 5) % 3), fill=(180, 230, 255, 255))
    return s.drawn(f"sd_bay{W}", W, 8, draw)


def span(s, lit=False):
    """The long bridge arching over the water from the left."""
    W = s.W

    def draw(d, im):
        col = (40, 110, 230, 255)
        pts = [(x, int(6 - 6 * (1 - ((x - W / 2) / (W / 2)) ** 2))) for x in range(W)]
        for x, y in pts:
            d.point((x, y + 3), fill=col)
            if x % 6 == 0:
                d.line([(x, y + 3), (x, 10)], fill=col)
                if lit:
                    d.point((x, y + 2), fill=((230, 0, 24), (0, 176, 48), (255, 192, 64))[(x // 6) % 3] + (255,))
    return s.drawn(f"sd_span{W}{'l' if lit else ''}", W, 11, draw)


def boat(s, lit=True):
    def draw(d, im):
        d.polygon([(0, 7), (10, 7), (8, 9), (2, 9)], fill=(250, 250, 250, 255))
        d.line([(5, 0), (5, 7)], fill=(120, 80, 40, 255))
        d.polygon([(6, 1), (6, 6), (10, 6)], fill=(255, 255, 255, 255))
        if lit:
            for i, (x, y) in enumerate(((4, 2), (3, 4), (2, 6), (5, 0))):
                d.point((x, y), fill=((230, 0, 24), (0, 176, 48), (255, 192, 64), (255, 255, 255))[i] + (255,))
    return s.drawn(f"sd_boat{'l' if lit else ''}", 11, 10, draw)


def build(s):
    c = s.cues
    end = c.duration - 0.2
    W, H = s.W, s.H
    ch = choruses(s)
    water_y = H - 4

    def scene(a, b, skykey, top, bot, lit, snowy=False, bridge_lit=False):
        s.pic(sky(s, skykey, top, bot), a, b, W / 2, H / 2, fade_in=0.6, fade_out=0.4, z=1)
        s.pic(skyline(s, lit, snowy), a, b, W / 2, H - 8 - 11, fade_in=0.6, fade_out=0.4, z=5)
        s.pic(bay(s), a, b, W / 2, water_y, fade_in=0.6, fade_out=0.4, z=6)
        s.pic(span(s, bridge_lit), a, b, W / 2, H - 13, fade_in=0.6, fade_out=0.4, z=7)

    def word(text, t, t1, col, y=5, font=6):
        s.show(s.word(text, col, font=font, shade=DEEP), t, t1, W / 2, y, enter="pop", enter_s=0.1, exit="fade",
               exit_s=0.15, z=30)

    # stanza 1: day
    a, b = 0.4, ch[0]["a"]
    scene(a, b, "sd_2rday", DAY_TOP, DAY_BOT, 0)
    s.glide(art(s, "sun"), [(a, W - 8, H), (a + 6, W - 8, 6), (b, W - 8, 6)], z=3)
    s.glide(boat(s), [(a + 4, -8, water_y - 3), (b - 1, W + 8, water_y - 3)], z=10)
    for t in times(s, "love", a, b):
        s.show(art(s, "heart"), t, t + 1.0, 8, 6, enter="pop", enter_s=0.15, exit="fade", exit_s=0.2, z=28)
    # hooks
    for i, h in enumerate(ch):
        a, b = h["a"], h["z"]
        if i == 0:
            scene(a, b, "sd_2rsnow", SNOW_TOP, SNOW_BOT, 0, snowy=True)
        elif i == 1:
            scene(a, b, "sd_2rnight", NIGHT, (30, 40, 90), 0, snowy=True, bridge_lit=True)
            bars = c.bars_in(a, b)
            for k, (t0, t1) in enumerate(zip(bars, bars[1:] + [b])):
                s.pic(skyline(s, min(9, k + 1), True), t0, t1, W / 2, H - 19, z=8)
            t6 = (times(s, "six", a, b) or [a + 5])[0]
            t7 = (times(s, "seven", a, b) or [t6 + 2])[0]
            word("619", t6, t7, GOLD, y=H / 2)
            word("760", t7, t7 + 2.0, ICE, y=H / 2)
        else:
            scene(a, b, "sd_2rdusk", DUSK_TOP, DUSK_BOT, 9, snowy=True, bridge_lit=True)
        snowfall(s, a, b, 0, W, n=10, bottom=water_y - 3, seed=100 + i)
        if i < len(ch) - 1:
            for k, t in enumerate(h["diego"]):
                word("SAN DIEGO", t, t + 1.3, (WHITE, GOLD, RED)[k % 3], font=5)
        else:
            for k, t in enumerate(h["diego"]):
                word("ACAPULCO", t, t + 1.3, (GOLD, RED, GREEN, WHITE)[k % 4], font=5)
    # bridge: night, the lights go out
    if len(ch) > 1:
        a, b = ch[0]["z"], ch[1]["a"]
        t_dark = (times(s, "dark", a, b) or [b - 6])[0]
        scene(a, t_dark, "sd_2rnight", NIGHT, (30, 40, 90), 9, snowy=True, bridge_lit=True)
        steps = [t_dark + k * 0.25 for k in range(9)]
        for k, (t0, t1) in enumerate(zip(steps, steps[1:] + [b])):
            s.pic(skyline(s, 8 - k, True), t0, t1, W / 2, H - 19, z=8)
        s.pic(sky(s, "sd_2rnight", NIGHT, (30, 40, 90)), t_dark, b, W / 2, H / 2, fade_out=0.4, z=1)
        s.pic(bay(s), t_dark, b, W / 2, water_y, fade_out=0.4, z=6)
        s.pic(span(s), t_dark, b, W / 2, H - 13, fade_out=0.4, z=7)
        moon = s.drawn("sd_moon", 6, 6, lambda d, im: (d.ellipse([0, 0, 5, 5], fill=(250, 245, 220, 255)),
                                                       d.ellipse([2, -1, 6, 4], fill=(0, 0, 0, 0))))
        s.pic(moon, a + 0.5, b, 6, 5, fade_in=1.0, fade_out=0.4, z=3)
        snowfall(s, a + 2, b, 0, W, n=6, bottom=water_y - 3, seed=111)
        t_frost = (times(s, "frost", a, b) or [a + 12])[0]
        s.show(art(s, "flake", 2), t_frost, t_frost + 2.5, W / 2, 10, enter="pop", exit="fade", exit_s=0.5, z=28)
    # the instrumental: sunset, two boats race
    if len(ch) > 2:
        a, b = ch[1]["z"], ch[2]["a"]
        scene(a, b, "sd_2rdusk", DUSK_TOP, DUSK_BOT, 6)
        mid = (a + b) / 2
        s.glide(boat(s), [(a + 1, -8, water_y - 3), (mid, W + 8, water_y - 3)], z=10)
        s.glide(boat(s, False), [(a + 2, -8, water_y - 2), (mid + 1, W + 8, water_y - 2)], z=11)
        s.glide(boat(s), [(mid + 1, W + 8, water_y - 3), (b - 1, -8, water_y - 3)], z=10)
        s.twinkle(a, b, (GOLD, WHITE), count=8, z=9)
    # the end
    h = ch[-1]
    if end - h["z"] > 1:
        scene(h["z"], end, "sd_2rend", NIGHT, (40, 10, 50), 9, snowy=True, bridge_lit=True)
        s.show(art(s, "heart", 2), h["z"] + 0.5, end, W / 2, 9, enter="pop", exit="fade", exit_s=1.0,
               hits=c.beats_in(h["z"] + 1, end - 1)[::2], amp=1, z=28)
    s.show(art(s, "star"), h["a"] + 2, end, 6, 5, enter="pop", exit="fade", exit_s=1.0, z=27)
    s.twinkle(h["a"], end, (RED, GREEN, GOLD, WHITE), count=10, z=4)
    s.windows = [(0.0, end)]

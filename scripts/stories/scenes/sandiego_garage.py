"""Jason Mraz 'Snow in San Diego' - the two garage matrices (Matrix Garage Left + Right, 48x27 QA, Custom models).

    python matrix_scenes.py stories/scenes/sandiego_garage.py SEQ --model "Matrix Garage Left"  --size 48x27 --out SEQ
    python matrix_scenes.py stories/scenes/sandiego_garage.py SEQ --model "Matrix Garage Right" --size 48x27 --out SEQ
    (production: Matrix Garage Right is a 66x44 Matrix - run it with --size 66x44; the beach stretches to fit)

No video on the matrices (user: the lyric video is a still), so both doors are one 96-wide beach (left 0-47, right
48-95):
  intro + stanza 1   blue sky, the sun in a Santa hat over the gap, sea and sand, two lit palms; the VW bus with a
                     tree on its roof drives across; a snowman pops up on the sand, BRR shivers, a gust of flakes
  hook 1             SNOW on the left door, SAN DIEGO on the right; the Santa-hat crab scuttles over; icicles grow
                     down from the top of both doors
  instrumental +     grey winter sky, Jack Frost's flakes blow across; the mission (bell tower, arches) on the right
  the bridge         door strung with Christmas lights that go dark on 'dark', a candle lights the left door
  hook 2             flurries over both doors, 619 on the left / 760 on the right, SAN DIEGO answered across
  instrumental       the surfing Santa rides waves across both doors, twice; gulls
  hook 3 + outro     the bus drives on to Mexico: cactus at sunset, snow falling on it; ACAPULCO on each one, then a
                     heart and MERRY / XMAS
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from sandiego_common import (DAY_BOT, DAY_TOP, DEEP, DUSK_BOT, DUSK_TOP, GOLD, GREEN, ICE, NIGHT, RED,  # noqa: E402
                             SNOW_BOT, SNOW_TOP, WHITE, art, beach, choruses, sky, snowfall, times, walker)

DOOR = 48


def model_arg():
    return sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else ""


SIDE = "right" if "Right" in model_arg() else "left"
PREFIX = f"sandiego_garage_{SIDE}"


def mission(s, lit=True):
    """The mission church facade (adobe, bell tower, arched door), lights along the roofline when lit."""
    w, h = 26, 18

    def draw(d, im):
        adobe, adobe_d, roof = (235, 215, 180, 255), (190, 160, 120, 255), (180, 70, 40, 255)
        d.rectangle([2, 8, w - 3, h - 1], fill=adobe)                 # nave
        d.polygon([(2, 8), (13, 3), (w - 3, 8)], fill=adobe)        # curved gable
        d.rectangle([17, 0, 22, h - 1], fill=adobe_d)               # bell tower
        d.rectangle([18, 2, 21, 5], fill=(40, 30, 30, 255))         # bell opening
        d.point((19, 4), fill=(255, 200, 40, 255))
        d.point((20, 4), fill=(255, 200, 40, 255))
        d.line([(17, 0), (22, 0)], fill=roof)
        d.rectangle([9, 11, 13, h - 1], fill=(90, 55, 30, 255))     # door
        d.point((11, 10), fill=(90, 55, 30, 255))
        for x in (4, 6, 15):
            d.rectangle([x, 11, x, 13], fill=(60, 50, 60, 255))     # windows
        if lit:
            cols = [(230, 0, 24), (0, 176, 48), (255, 192, 64), (40, 120, 255)]
            pts = [(2, 8), (5, 7), (8, 5), (11, 4), (13, 3), (15, 4), (17, 0), (19, 0), (21, 0), (22, 3),
                   (w - 3, 8), (2, 12), (2, 16), (w - 3, 12), (w - 3, 16)]
            for i, p in enumerate(pts):
                d.point(p, fill=cols[i % 4] + (255,))
    return s.drawn(f"sd_mission{'L' if lit else 'D'}", w, h, draw)


def icicles(s, w, n):
    """A row of icicles w wide, n px long at most."""
    def draw(d, im):
        d.line([(0, 0), (w - 1, 0)], fill=(255, 255, 255, 255))
        for x in range(1, w, 3):
            ln = 1 + (x * 7) % n
            d.line([(x, 0), (x, ln)], fill=(192, 232, 255, 255))
    return s.drawn(f"sd_icicles{w}x{n}", w, n + 1, draw)


def build(s):
    c = s.cues
    end = c.duration - 0.2
    W, H = s.W, s.H
    off = 0 if SIDE == "left" else DOOR
    left = SIDE == "left"
    ch = choruses(s)
    sx = W / DOOR      # production's right door is a 66x44 matrix: stretch the shared beach to its width
    sy = H / 27

    def X(gx):
        return (gx - off) * sx

    def glide(key, pts, z=20):
        s.glide(key, [(t, X(x), y) for t, x, y in pts], z=z)

    def mine(a, b):
        return a if left else b

    def big_word(text, col, t0, t1, y=6, shade=DEEP, font=6):
        s.show(s.word(text, col, font=font, shade=shade), t0, t1, W / 2, y, enter="pop", enter_s=0.1, exit="fade",
               exit_s=0.15, z=30)

    ground = H - round(6 * sy)

    def shore(a, b, snowy=False, fi=1.0):
        h = H - ground + 1
        s.pic(beach(s, W, h, sea_rows=max(2, h // 3), snowy=snowy), a, b, W / 2, H - h / 2, fade_in=fi,
              fade_out=0.3, z=5)

    def palms(a, b):
        for gx in (14, 82):
            if (gx < DOOR) == left:
                k1, k2 = art(s, "palm"), art(s, "palm2")
                walker(s, [k1, k2], a, b, (X(gx), ground - 5), (X(gx), ground - 5), z=12)

    # 1 intro + stanza 1: the beach at Christmas
    a, b = 0.4, ch[0]["a"]
    s.pic(sky(s, "sd_gsky", DAY_TOP, DAY_BOT), a, b, W / 2, H / 2, fade_in=1.5, fade_out=0.3, z=1)
    shore(a, b)
    s.glide(art(s, "sun"), [(a, X(48), H + 6), (a + 6, X(48), 7), (b, X(48), 7)], z=3)
    palms(a + 0.8, b)
    t_bus = c.beat_after(6.0)
    bus = art(s, "bus")
    glide(bus, [(t_bus, -12, ground - 4), (t_bus + 7.0, 108, ground - 4)], z=20)
    t_man = (times(s, "snowmen") or times(s, "snowman") or [b - 18])[0]
    if left:
        s.show(art(s, "snowman"), t_man, b, X(30), ground - 5, enter="bottom", enter_s=0.4, exit="fade", exit_s=0.3,
               z=18)
    t_brr = (times(s, "brr") or times(s, "blizzard") or [b - 10])[0]
    big_word("BRR", ICE, t_brr, t_brr + 1.3, y=6, shade=(40, 90, 200))
    for n in range(3):
        glide(art(s, "flake"), [(t_brr + n * 0.25, -6, 4 + n * 5), (t_brr + 2.2 + n * 0.25, 104, 6 + n * 5)], z=24)
    t_blz = (times(s, "blizzard") or [t_brr - 1])[0]
    snowfall(s, t_blz, t_blz + 5, 0, W, n=8, bottom=ground, seed=11 + left)

    # 2 hook 1: SNOW / SAN DIEGO, the crab, icicles
    h = ch[0]
    a, b = h["a"], h["z"]
    s.pic(sky(s, "sd_gsky", DAY_TOP, DAY_BOT), a, b, W / 2, H / 2, fade_in=0.3, fade_out=0.3, z=1)
    shore(a, b, fi=0.3)
    palms(a, b)
    s.show(art(s, "sun"), a, b, X(48), 7, enter=None, exit="fade", exit_s=0.2, hits=c.beats_in(a + 0.1, b)[::2],
           amp=1, z=3)
    for t in (h["snow"] if left else h["diego"]):
        big_word(mine("SNOW", "SAN DIEGO"), mine(WHITE, GOLD), t, t + 1.0, y=6, font=6 if left else 5)
    crab = [art(s, "crab"), art(s, "crab", flip=True)]
    walker(s, crab, a + 2, a + 12, (X(-8), ground + 1), (X(104), ground + 1), z=22)
    t_ice = (times(s, "icicles", a, b) or times(s, "mistletoe", a, b) or [b - 10])[0]
    ice = icicles(s, W, round(5 * sy))
    s.pic(ice, t_ice, t_ice + 1.5, W / 2, -2, to=(W / 2, 2.5 * sy), z=26)
    s.pic(ice, t_ice + 1.5, b, W / 2, 2.5 * sy, fade_out=0.4, z=26)

    # 3 instrumental + bridge: winter sky, Jack Frost, the mission's lights go dark, a candle
    a, b = h["z"], ch[1]["a"]
    s.pic(sky(s, "sd_gwinter", SNOW_TOP, SNOW_BOT), a, b, W / 2, H / 2, fade_in=1.0, fade_out=0.3, z=1)
    shore(a, b, snowy=True, fi=1.0)
    t_frost = (times(s, "frost", a, b) or [a + 18])[0]
    for n in range(5):
        glide(art(s, "flake"), [(t_frost + n * 0.3, 104, 4 + (n * 5) % 18), (t_frost + 2.5 + n * 0.3, -8, 8 + (n * 4) % 16)],
              z=24)
    snowfall(s, a + 1, b, 0, W, n=6, bottom=ground, seed=21 + left)
    t_dark = (times(s, "dark", a, b) or [b - 8])[0]
    if not left:
        m = art_m = mission(s, True)
        s.pic(art_m, a + 1.0, t_dark, W / 2, ground - 8 * sy, fade_in=1.0, z=15)
        s.pic(mission(s, False), t_dark, b, W / 2, ground - 8 * sy, fade_out=0.3, z=15)
        del m
    else:
        s.pic(art(s, "lighthouse", 2), a + 1.0, t_dark, W / 2 - 8, ground - 9 * sy, fade_in=1.0, z=15)
        s.show(art(s, "candle", 2), t_dark + 0.3, b, W / 2 + 8, ground - 8, enter="fade", enter_s=0.8, exit="fade",
               exit_s=0.3, z=18)
    s.ring(t_dark, X(48), H / 2, GOLD, r=40, width=2, dur=0.6)

    # 4 hook 2: flurries, 619 / 760, SAN DIEGO across
    h = ch[1]
    a, b = h["a"], h["z"]
    s.pic(sky(s, "sd_gwinter", SNOW_TOP, SNOW_BOT), a, b, W / 2, H / 2, fade_in=0.3, fade_out=0.3, z=1)
    shore(a, b, snowy=True, fi=0.3)
    palms(a, b)
    snowfall(s, a, b, 0, W, n=14, bottom=ground, seed=31 + left)
    t6 = (times(s, "six", a, b) or times(s, "619", a, b) or [a + 5])[0]
    t7 = (times(s, "seven", a, b) or times(s, "760", a, b) or [t6 + 2])[0]
    if left:
        big_word("619", (GOLD, RED), t6, t7 + 1.5, y=H / 2 - 4, font=6)
    else:
        big_word("760", (ICE, GREEN), t7, t7 + 2.5, y=H / 2 - 4, font=6)
    for n, t in enumerate(h["diego"]):
        if (n % 2 == 0) == left:
            big_word("SAN DIEGO", (RED, GREEN, GOLD)[n % 3], t, t + 1.4, y=6, font=5)
    for t in c.bars_in(a, b)[::2]:
        s.ring(t, X(48), H / 2, (ICE, WHITE)[int(t) % 2], r=30, width=1, dur=0.5)

    # 5 instrumental: the surfing Santa, twice
    a, b = h["z"], ch[2]["a"]
    s.pic(sky(s, "sd_gdusk", DUSK_TOP, DUSK_BOT), a, b, W / 2, H / 2, fade_in=0.8, fade_out=0.3, z=1)
    shore(a, b, fi=0.8)
    mid = (a + b) / 2
    for i, (t0, t1) in enumerate(((a + 0.5, mid - 0.3), (mid, b - 0.5))):
        x0, x1 = (-14, 110) if i == 0 else (110, -14)
        glide(art(s, "wave", 2), [(t0, x0, ground - 4), (t1, x1, ground - 4)], z=19)
        glide(art(s, "surfer", flip=i == 1), [(t0, x0, ground - 13), (t1, x1, ground - 13)], z=21)
    walker(s, [art(s, "seagull"), art(s, "gull2")], a + 3, a + 11, (X(104), 5), (X(-8), 9), z=20)
    walker(s, [art(s, "seagull"), art(s, "gull2")], mid + 3, mid + 11, (X(-8), 7), (X(104), 4), z=20)

    # 6 hook 3 + outro: on to Mexico, snow on the cactus, ACAPULCO, heart, MERRY XMAS
    h = ch[2]
    a = h["a"]
    s.pic(sky(s, "sd_gdusk", DUSK_TOP, DUSK_BOT), a, end, W / 2, H / 2, fade_in=0.5, fade_out=0.8, z=1)
    shore(a, end, snowy=True, fi=0.5)
    glide(bus, [(a + 0.3, -12, ground - 4), (a + 7.0, 72, ground - 4), (end, 72, ground - 4)], z=20)
    for gx in (60, 86, 30):
        if (gx < DOOR) == left:
            s.show(art(s, "cactus", 2), a + 4, end, X(gx), ground - 7, enter="bottom", enter_s=0.5, exit="fade",
                   exit_s=0.8, z=14)
    snowfall(s, a + 6, end, 0, W, n=10, bottom=ground, seed=41 + left)
    acas = times(s, "acapulco", a)
    for n, t in enumerate(acas):
        if n == 0 or (n % 2 == 1) == left:
            big_word("ACAPULCO", (GOLD, RED, GREEN, WHITE)[n % 4], t, t + 1.4, y=6, font=5)
    t_end = max(acas[-1] + 1.5 if acas else a + 15, end - 7)
    if t_end < end - 1:
        s.show(art(s, "heart", 2), t_end, end, W / 2, H / 2 + 1, enter="pop", exit="fade", exit_s=1.0,
               hits=c.beats_in(t_end + 0.5, end - 1), amp=1, z=28)
        big_word(mine("MERRY", "XMAS"), mine(RED, GREEN), t_end + 1, end, y=6, shade=GOLD if left else WHITE)
    s.twinkle(a, end, (RED, GREEN, GOLD, WHITE), count=10, z=4)
    s.wash(a, end, NIGHT, z=0, fade_in=0.3)
    s.windows = [(0.0, end)]

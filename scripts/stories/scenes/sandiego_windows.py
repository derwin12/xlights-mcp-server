"""Jason Mraz 'Snow in San Diego' - the two upper windows and Matrix Seeds (one file, the story picks by size).

    python matrix_scenes.py stories/scenes/sandiego_windows.py SEQ --model "Window Frame-Upper-1 Matrix" --size 13x27 --out SEQ
    python matrix_scenes.py stories/scenes/sandiego_windows.py SEQ --model "Window Frame-Upper-3 Matrix" --size 17x27 --out SEQ
    python matrix_scenes.py stories/scenes/sandiego_windows.py SEQ --model "Matrix Seeds" --size 28x27 --out SEQ  (28x41 prod)

Upper-1 (13x27) - the lighthouse on the point: its beam sweeps the night sky on the bars, Christmas lights wound up
  the tower; the bridge: the lights go dark on 'dark' and only the beam is left; snow settles at the end, a star.
Upper-3 (17x27) - a snow globe with a lit palm tree inside: still and sunny in the verses; on every hook it shakes
  (hops on the beats) and the snow swirls; the end: the palm wears a Santa hat.
Seeds (28x27; 28x41 prod) - the lifeguard tower on the beach: the sun goes down behind it over the song; a snowman
  is built a ball per hook (base, body, then the head with sunglasses and a scarf); the bus parks with its tree;
  wreath on the tower at the end. Centres itself in a taller window.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from sandiego_common import (DAY_BOT, DAY_TOP, DEEP, DUSK_BOT, DUSK_TOP, GOLD, GREEN, ICE, NIGHT, RED,  # noqa: E402
                             SNOW_BOT, SNOW_TOP, SUN, WHITE, art, beach, choruses, sky, snowfall, times, walker)


def model_arg():
    return sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else ""


PREFIX = "sandiego_win_" + "".join(ch for ch in model_arg().lower() if ch.isalnum())


def beam(s, w, h, right=True):
    def draw(d, im):
        for x in range(w):
            spread = 1 + x * (h // 2) // max(1, w)
            xx = x if right else w - 1 - x
            a = max(60, 220 - x * 160 // max(1, w))
            d.line([(xx, h // 2 - spread), (xx, h // 2 + spread)], fill=(255, 240, 170, a))
    return s.drawn(f"sd_beam{w}x{h}{'r' if right else 'l'}", w, h, draw)


def lighthouse(s):
    c = s.cues
    end = c.duration - 0.2
    W, H = s.W, s.H
    cx = W / 2
    ch = choruses(s)
    t_dark = (times(s, "dark") or [108.0])[0]
    s.pic(sky(s, "sd_w1sky", NIGHT, (20, 30, 80)), 0.4, end, cx, H / 2, fade_in=1.5, fade_out=1.0, z=1)
    s.pic(beach(s, W, 5, sea_rows=2), 0.4, end, cx, H - 2.5, fade_in=1.5, fade_out=1.0, z=4)
    lh = art(s, "lighthouse", 1)
    lw, lhh = s.size(lh)
    top = H - 5 - lhh * 2 + 1
    s.pic(art(s, "lighthouse", 2), 0.4, end, cx, H - 5 - lhh, fade_in=1.5, fade_out=1.0, z=10)
    lamp_y = top + 1
    # the beam sweeps right / left on the bars (two bars a sweep), all song
    bars = c.bars_in(1.0, end - 1)
    for k, (t0, t1) in enumerate(zip(bars, bars[1:])):
        right = k % 2 == 0
        key = beam(s, 7, 7, right)
        x = cx + (4 if right else -4)
        s.pic(key, t0, t1, x, lamp_y, fade_in=0.2, fade_out=0.3, z=12)
    # Christmas lights wound up the tower until the power goes
    cols = (RED, GREEN, GOLD, (40, 120, 255))
    for i, t in enumerate(c.beats_in(2.0, t_dark)[::2]):
        for j in range(4):
            y = H - 6 - j * 4
            s.pic(s.drawn(f"sd_bulb{i % 4}{j}", 1, 1, lambda d, im, q=(i + j) % 4: d.point((0, 0), fill=cols[q] + (255,))),
                  t, t + 1.0, cx + (-2 if (i + j) % 2 else 2), y, z=14)
    s.ring(t_dark, cx, H / 2, WHITE, r=14, width=1, dur=0.5)
    snowfall(s, ch[-1]["a"], end, 0, W, n=4, bottom=H - 5, seed=51)
    s.show(art(s, "star"), ch[-1]["a"] + 2, end, cx, 4, enter="pop", exit="fade", exit_s=1.0, z=20)
    for h in ch:
        for t in h["diego"]:
            s.wash(t, t + 0.4, GOLD, z=2, fade_out=0.3)
    s.windows = [(0.0, end)]


def globe(s):
    c = s.cues
    end = c.duration - 0.2
    W, H = s.W, s.H
    cx = W / 2
    ch = choruses(s)
    r = W // 2 - 1
    gy = H - 6 - r

    def glass(d, im):
        d.ellipse([0, 0, 2 * r, 2 * r], fill=(60, 140, 230, 255))
        d.ellipse([0, 2 * r - 6, 2 * r, 2 * r], fill=(240, 200, 120, 255))
        d.arc([0, 0, 2 * r, 2 * r], 0, 360, fill=(210, 235, 255, 255))
        d.point((r - r // 2, r // 2), fill=(255, 255, 255, 255))
    ball = s.drawn(f"sd_globe{r}", 2 * r + 1, 2 * r + 1, glass)
    base = s.drawn(f"sd_gbase{W}", W - 2, 5, lambda d, im: (d.rectangle([0, 0, W - 3, 4], fill=(120, 60, 30, 255)),
                                                           d.line([(1, 1), (W - 4, 1)], fill=(255, 192, 64, 255))))
    s.pic(sky(s, "sd_w3sky", (30, 0, 10), (90, 10, 20)), 0.4, end, cx, H / 2, fade_in=1.5, fade_out=1.0, z=1)
    s.pic(base, 0.4, end, cx, H - 3.5, fade_in=1.5, fade_out=1.0, z=6)
    palm1, palm2 = art(s, "palm"), art(s, "palm2")
    ph = s.size(palm1)[1]
    hooks = [(h["a"], h["z"]) for h in ch]
    marks = [0.4] + [t for a, b in hooks for t in (a, b)] + [end]
    for i, (a, b) in enumerate(zip(marks, marks[1:])):
        shake = i % 2 == 1
        hits = c.beats_in(a + 0.3, b - 0.3) if shake else []
        s.hold(ball, a, b, cx, gy + 1, hits=hits, amp=1, fade_in=1.5 if i == 0 else 0,
               fade_out=1.0 if b == end else 0, z=4)
        walker(s, [palm1, palm2], a, b, (cx, gy + r - ph / 2 - 1), (cx, gy + r - ph / 2 - 1), z=8)
        if shake:
            snowfall(s, a, b, cx - r + 1, cx + r - 1, n=8, top=gy - r + 2, bottom=gy + r - 3, seed=60 + i, z=9)
    s.show(art(s, "santa"), ch[-1]["a"] + 1, end, cx + 1, gy + r - ph - 1, enter="top", exit="fade", exit_s=1.0, z=12)
    s.windows = [(0.0, end)]


def tower(s):
    c = s.cues
    end = c.duration - 0.2
    W, H0 = s.W, 27
    oy = (s.H - H0) // 2              # centres the 27-row scene in a taller window (prod 28x41)
    cx = W / 2
    ch = choruses(s)
    ground = oy + H0 - 5

    s.pic(sky(s, "sd_sdsky", DAY_TOP, DAY_BOT, W, s.H), 0.4, ch[0]["z"], W / 2, s.H / 2, fade_in=1.5, fade_out=1.0, z=1)
    s.pic(sky(s, "sd_sddusk", DUSK_TOP, DUSK_BOT, W, s.H), ch[0]["z"] - 1, ch[1]["z"], W / 2, s.H / 2, fade_in=1.0,
          fade_out=1.0, z=2)
    s.pic(sky(s, "sd_sdnight", NIGHT, (40, 40, 90), W, s.H), ch[1]["z"] - 1, end, W / 2, s.H / 2, fade_in=1.0,
          fade_out=1.0, z=3)
    s.glide(art(s, "sun"), [(0.4, cx + 7, oy + 6), (ch[0]["a"], cx + 7, ground + 6)], z=4)
    s.pic(beach(s, W, 7, sea_rows=2, snowy=False), 0.4, ch[1]["a"], W / 2, ground + 2.5, fade_in=1.5, fade_out=0.5, z=6)
    s.pic(beach(s, W, 7, sea_rows=2, snowy=True), ch[1]["a"], end, W / 2, ground + 2.5, fade_in=0.5, fade_out=1.0, z=6)

    def towerpic(d, im):
        wood, roof, red = (230, 230, 225, 255), (230, 0, 24, 255), (200, 30, 30, 255)
        d.rectangle([1, 4, 11, 9], fill=wood)
        d.polygon([(0, 4), (6, 0), (12, 4)], fill=roof)
        d.rectangle([3, 5, 9, 7], fill=(60, 140, 220, 255))
        d.line([(2, 10), (0, 18)], fill=wood)
        d.line([(10, 10), (12, 18)], fill=wood)
        d.line([(1, 14), (11, 14)], fill=wood)
        d.line([(1, 9), (11, 9)], fill=red)
    tw = s.drawn("sd_tower", 13, 19, towerpic)
    s.pic(tw, 0.4, end, cx - 6, ground - 9, fade_in=1.5, fade_out=1.0, z=10)
    # the snowman a ball per hook
    parts = [s.drawn("sd_sm1", 9, 6, lambda d, im: d.ellipse([0, 0, 8, 5], fill=(250, 250, 255, 255))),
             s.drawn("sd_sm2", 7, 5, lambda d, im: d.ellipse([0, 0, 6, 4], fill=(250, 250, 255, 255)))]
    sx = cx + 7
    s.show(parts[0], ch[0]["a"] + 1, end, sx, ground - 2, enter="bottom", enter_s=0.6, exit="fade", exit_s=1.0, z=14)
    if len(ch) > 1:
        s.show(parts[1], ch[1]["a"] + 1, end, sx, ground - 6, enter="top", enter_s=0.6, exit="fade", exit_s=1.0, z=15)
    head = art(s, "snowman")
    hh = s.size(head)[1]
    if len(ch) > 2:
        s.show(head, ch[2]["a"] + 1, end, sx, ground - hh / 2 + 1, enter="top", enter_s=0.6, exit="fade", exit_s=1.0,
               hits=c.beats_in(ch[2]["a"] + 2, end)[::2], amp=1, z=16)
    for h in ch:
        snowfall(s, h["a"], h["z"], 0, W, n=6, top=oy - 2, bottom=ground, seed=70 + int(h["a"]))
        for t in h["diego"]:
            s.ring(t, cx, oy + H0 / 2, (GOLD, WHITE)[int(t) % 2], r=16, width=1, dur=0.5)
    # the bus parks in the instrumental, a wreath at the end
    if len(ch) > 2:
        a = ch[1]["z"]
        s.glide(art(s, "bus"), [(a + 2, -12, ground - 3), (a + 7, cx + 1, ground - 3), (ch[2]["a"], cx + 1, ground - 3)],
                z=18)
        s.pic(art(s, "bus"), ch[2]["a"], ch[2]["a"] + 3, cx + 1, ground - 3, to=(W + 12, ground - 3), z=18)
    s.show(s.drawn("sd_wreath", 7, 7, lambda d, im: (d.ellipse([0, 0, 6, 6], outline=(0, 176, 48, 255), width=2),
                                                     d.point((3, 6), fill=(230, 0, 24, 255)))),
           ch[-1]["a"] + 2, end, cx - 6, ground - 15, enter="pop", exit="fade", exit_s=1.0, z=12)
    s.twinkle(ch[-1]["a"], end, (RED, GREEN, GOLD), count=5, z=5)
    s.windows = [(0.0, end)]


def build(s):
    m = model_arg()
    if s.W == 13 or "Upper-1" in m:
        lighthouse(s)
    elif s.W == 17 or "Upper-3" in m:
        globe(s)
    else:
        tower(s)

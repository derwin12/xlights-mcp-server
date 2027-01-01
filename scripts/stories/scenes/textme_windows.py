"""Straight No Chaser feat. Kristen Bell 'Text Me Merry Christmas' - the two upper windows and Matrix Seeds.

    python matrix_scenes.py stories/scenes/textme_windows.py SEQ --model "Window Frame-Upper-1 Matrix" --size 13x27 --out SEQ
    python matrix_scenes.py stories/scenes/textme_windows.py SEQ --model "Window Frame-Upper-3 Matrix" --size 17x27 --out SEQ
    python matrix_scenes.py stories/scenes/textme_windows.py SEQ --model "Matrix Seeds" --size 28x27 --out SEQ  (28x41 prod)

Upper-1 (13x27) - her window in the video: a snowy night, the moon, snow drifting all song; a wreath on the hooks; in
  the text-message break the glass fogs and a heart is drawn on it.
Upper-3 (17x27) - the mantel: two brass candlesticks either side of the 'Merry Christmas' card; the card hops on each
  'merry', the flames flare gold on 'text'; in the break the card turns into a phone with typing dots.
Seeds (28x27; 28x41 prod) - the fireplace: fire flickers all song, a stocking is hung per hook run, presents appear;
  the break: a phone on the hearth lighting up per line; at the end she falls asleep by the fire, the phone glows.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from textme_common import (BLUE, GOLD, GREEN, RED, ROOM_BOT, ROOM_TOP, WHITE, WIN_BOT, WIN_TOP, art,  # noqa: E402
                           choruses, fire, fireplace, flicker, sky, snowfall, times)

BREAK = (82.6, 99.7)


def model_arg():
    return sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else ""


PREFIX = "textme_win_" + "".join(ch for ch in model_arg().lower() if ch.isalnum())


def typing(s, k=1):
    """A grey typing bubble whose dots light one after another (3 frames)."""
    keys = []
    for n in range(3):
        def draw(d, im, n=n):
            d.rounded_rectangle([0, 0, 8, 4], radius=2, fill=(90, 90, 105, 255))
            for i in range(3):
                d.point((2 + 2 * i, 2), fill=(255, 255, 255, 255) if i == n else (160, 160, 170, 255))
        keys.append(s.drawn(f"tm_typing{n}", 9, 5, draw))
    return keys


def night_window(s):
    c = s.cues
    end = c.duration - 0.2
    W, H = s.W, s.H
    cx = W / 2
    ch = choruses(s)
    s.pic(sky(s, "tm_w1sky", WIN_TOP, WIN_BOT), 0.4, end, cx, H / 2, fade_in=1.5, fade_out=1.0, z=1)
    moon = s.drawn("tm_moon", 5, 5, lambda d, im: (d.ellipse([0, 0, 4, 4], fill=(250, 245, 215, 255)),
                                                   d.point((3, 1), fill=(220, 215, 190, 255))))
    s.pic(moon, 0.4, end, W - 4, 4, fade_in=2.0, fade_out=1.0, z=2)
    sill = s.drawn(f"tm_sill{W}", W, 3, lambda d, im: (d.rectangle([0, 0, W - 1, 2], fill=(245, 245, 250, 255)),
                                                       d.line([(0, 2), (W - 1, 2)], fill=(180, 190, 210, 255))))
    s.pic(sill, 0.4, end, cx, H - 1.5, fade_in=1.5, fade_out=1.0, z=8)
    # frame cross bars of the window
    s.pic(s.drawn(f"tm_mull{H}", 1, H, lambda d, im: d.line([(0, 0), (0, H - 1)], fill=(120, 70, 30, 255))),
          0.4, end, cx, H / 2, fade_in=1.5, fade_out=1.0, z=9)
    s.pic(s.drawn(f"tm_mullh{W}", W, 1, lambda d, im: d.line([(0, 0), (W - 1, 0)], fill=(120, 70, 30, 255))),
          0.4, end, cx, H / 2, fade_in=1.5, fade_out=1.0, z=9)
    snowfall(s, 1.0, BREAK[0], 0, W, n=5, bottom=H - 3, seed=11)
    snowfall(s, BREAK[1], end, 0, W, n=6, bottom=H - 3, seed=12)
    # the break: a little heart beats in the glass on each 'miss' / 'love', bigger when they say it back
    for n, t in enumerate(times(s, "miss", *BREAK) + times(s, "love", *BREAK)):
        s.show(art(s, "heart" if n % 2 else "heart_s"), t, t + 1.3, cx + (-3 if n % 2 == 0 else 3), 13 + (n % 3),
               enter="pop", enter_s=0.15, exit="fade", exit_s=0.3, z=14)
    for h in ch:
        wr = s.drawn("tm_wreath", 9, 9, lambda d, im: (d.ellipse([0, 0, 8, 8], outline=(0, 160, 50, 255), width=2),
                                                       d.point((4, 8), fill=(230, 0, 24, 255)),
                                                       d.point((2, 2), fill=(255, 200, 40, 255)),
                                                       d.point((6, 5), fill=(230, 0, 24, 255))))
        s.show(wr, h["a"] + 0.5, h["z"], cx, 8, enter="pop", exit="fade", exit_s=0.5,
               hits=h["merry"], amp=1, z=16)
    s.windows = [(0.0, end)]


def mantel(s):
    c = s.cues
    end = c.duration - 0.2
    W, H = s.W, s.H
    cx = W / 2
    ch = choruses(s)
    s.pic(sky(s, "tm_w3sky", ROOM_TOP, ROOM_BOT), 0.4, end, cx, H / 2, fade_in=1.5, fade_out=1.0, z=1)
    shelf_y = H - 4
    s.pic(s.drawn(f"tm_shelf{W}", W, 4, lambda d, im: (d.rectangle([0, 0, W - 1, 3], fill=(90, 45, 20, 255)),
                                                       d.line([(0, 0), (W - 1, 0)], fill=(150, 90, 40, 255)))),
          0.4, end, cx, H - 2, fade_in=1.5, fade_out=1.0, z=4)
    c1, c2 = art(s, "candle"), art(s, "candle2")
    chh = s.size(c1)[1]
    for i, x in enumerate((2.5, W - 2.5)):
        flicker(s, [c1, c2] if i == 0 else [c2, c1], 0.6, end, x, shelf_y - chh / 2, z=10, every=0.3)
    for t in times(s, "text"):
        for x in (2.5, W - 2.5):
            s.ring(t, x, shelf_y - chh + 1, GOLD, r=4, width=1, dur=0.4)

    def card(d, im):
        d.rectangle([0, 0, 8, 11], fill=(240, 235, 220, 255))
        d.rectangle([0, 0, 8, 11], outline=(200, 30, 40, 255))
        d.polygon([(4, 2), (1, 8), (7, 8)], fill=(0, 140, 50, 255))
        d.point((4, 1), fill=(255, 200, 40, 255))
        d.line([(2, 10), (6, 10)], fill=(200, 30, 40, 255))
    crd = s.drawn("tm_card", 9, 12, card)
    merry = times(s, "merry")
    for a, b in ((0.6, BREAK[0]), (BREAK[1], end)):
        s.hold(crd, a, b, cx, shelf_y - 6, hits=[t for t in merry if a < t < b], amp=2,
               fade_in=1.5 if a < 1 else 0.4, fade_out=1.0 if b == end else 0.3, z=8)
    # the break: the card becomes a phone, typing dots then a bubble per line
    s.pic(art(s, "phone"), BREAK[0], BREAK[1], cx, shelf_y - 5, fade_in=0.3, fade_out=0.3, z=8)
    keys = typing(s)
    lines = [t for w, t, _ in c.words if BREAK[0] <= t < BREAK[1]]
    starts = [lines[0]] if lines else []
    for t in lines[1:]:
        if t - starts[-1] > 0.9:
            starts.append(t)
    for n, t in enumerate(starts):
        flicker(s, keys, t - 0.7, t, cx, 7, z=12, every=0.2)
        s.show(art(s, "bub_l" if n % 2 else "bub_r"), t, t + 1.0, cx, 7, enter="pop", enter_s=0.1, exit="fade",
               exit_s=0.2, z=12)
    s.twinkle(ch[-1]["a"], end, (GOLD, WHITE, RED), count=5, z=2)
    s.windows = [(0.0, end)]


def hearth(s):
    c = s.cues
    end = c.duration - 0.2
    W, H0 = s.W, 27
    oy = (s.H - H0) // 2
    cx = W / 2
    ch = choruses(s)
    s.pic(sky(s, "tm_seedsky", ROOM_TOP, ROOM_BOT, W, s.H), 0.4, end, cx, s.H / 2, fade_in=1.5, fade_out=1.0, z=1)
    fw, fh = 20, 15
    fy = oy + H0 - fh / 2 - 2
    s.pic(fireplace(s, fw, fh), 0.4, end, cx, fy, fade_in=1.5, fade_out=1.0, z=4)
    ow, oh = fw - 2 * (fw // 5), fh - fh // 3
    frames = [fire(s, ow, oh - 2, n) for n in range(3)]
    flicker(s, frames, 1.0, end - 0.5, cx, fy + fh / 2 - (oh - 2) / 2, z=6, every=0.2)
    floor = s.drawn(f"tm_floor{W}", W, 2, lambda d, im: d.rectangle([0, 0, W - 1, 1], fill=(70, 35, 15, 255)))
    s.pic(floor, 0.4, end, cx, oy + H0 - 1, fade_in=1.5, fade_out=1.0, z=3)
    top = fy - fh / 2
    socks = ["sock_s", "sock_g", "sock_s", "sock_g"]
    xs = [cx - 7.5, cx - 2.5, cx + 2.5, cx + 7.5]
    for i, h in enumerate(ch[:4]):
        s.show(art(s, socks[i]), h["a"] + 0.5, end, xs[i], top + 4.5, enter="top", enter_s=0.5, exit="fade",
               exit_s=1.0, hits=h["merry"], amp=1, z=10)
    # presents piling up beside the fire from the bridge on
    s.show(art(s, "box"), 100.0, end, 2.5, oy + H0 - 6, enter="bottom", exit="fade", exit_s=1.0, z=8)
    s.show(art(s, "box_g"), 113.3, end, W - 3.5, oy + H0 - 6, enter="bottom", exit="fade", exit_s=1.0, z=8)
    # the break: a phone on the hearth lights up per line
    lines = [t for w, t, _ in c.words if BREAK[0] <= t < BREAK[1]]
    starts = [lines[0]] if lines else []
    for t in lines[1:]:
        if t - starts[-1] > 0.9:
            starts.append(t)
    for n, t in enumerate(starts):
        nxt = starts[n + 1] if n + 1 < len(starts) else BREAK[1]
        s.pic(art(s, "phone_msg"), t, nxt, cx, oy + 5, z=12)
        s.ring(t, cx, oy + 5, (BLUE, GREEN)[n % 2], r=8, width=1, dur=0.5)
    # the end: she falls asleep by the fire, the phone glows beside her
    t_end = ch[-1]["z"] - 6
    girl = art(s, "girl_sleep")
    gw, gh = s.size(girl)
    s.show(girl, t_end, end, cx, oy + H0 - gh / 2 - 2, enter="fade", enter_s=1.0, exit="fade", exit_s=1.0, z=14)
    s.show(art(s, "phone_msg"), t_end + 3, end, cx + gw / 2 + 2, oy + H0 - 6, enter="pop", exit="fade",
           exit_s=1.0, z=15)
    s.twinkle(ch[-1]["a"], end, (RED, GREEN, GOLD), count=5, z=2)
    s.windows = [(0.0, end)]


def build(s):
    m = model_arg()
    if s.W == 13 or "Upper-1" in m:
        night_window(s)
    elif s.W == 17 or "Upper-3" in m:
        mantel(s)
    else:
        hearth(s)

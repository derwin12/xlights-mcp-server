"""Jonas Brothers 'Coming Home This Christmas' - the window matrices, each its own story (picked by width):

    python matrix_scenes.py stories/scenes/chx_windows.py SEQ --model "Window Frame-Upper-1 Matrix" --size 13x27 --out SEQ
    python matrix_scenes.py stories/scenes/chx_windows.py SEQ --model "Window Frame-Upper-3 Matrix" --size 17x27 --out SEQ
    python matrix_scenes.py stories/scenes/chx_windows.py SEQ --model "Matrix Seeds" --size 28x27 (prod 28x41) --out SEQ

  Upper-1 (13 wide)  the station clock tower: the minute hand ticks on every beat, a brass bell under it swings in
                     the pre-chorus; each 'home' flashes the rim and jumps the hands toward midnight; the hands spin
                     in the sax break; 12 o'clock with a star on top at the end
  Upper-3 (17 wide)  a window at home: four panes, an unlit candle on the sill until 'light', a wreath hung on the
                     first 'christmas', snow piling on the sill in chorus 2, a little tree inside lighting up a bulb
                     per 'home' in the last chorus
  Seeds (28 wide)    the living room: dark fireplace until 'fire', then flickering all song; three stockings drop on
                     the verse's bars; the front door (right) gets its wreath on 'christmas'; in the last chorus the
                     door opens on 'home' (warm light) and the suitcase is set down - they're home; hearts at the end
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from chx_common import (BRASS, CAMEL, CH1, CH2, CH3, NAVY, PEPPER, PINE, PRE, SAX, SRED, TRAIN, VERSE, WARM,  # noqa: E402
                        WHITE, art, clock, hearth, sky, times)

PREFIX = "chx_windows"


def build(s):
    if s.W <= 14:
        tower(s)
    elif s.W <= 20:
        home_window(s)
    else:
        living_room(s)
    s.windows = [(0.0, s.cues.duration)]


def tower(s):
    c = s.cues
    W, H = s.W, s.H
    end = c.duration - 0.2
    stone = s.drawn(f"chx_tower{W}x{H}", W, H, lambda d, im: (
        d.rectangle([1, 0, W - 2, H - 1], fill=(70, 48, 30, 255)),
        [d.line([(1, y), (W - 2, y)], fill=(96, 66, 40, 255)) for y in range(2, H, 4)]))
    s.pic(stone, 0.3, end, W / 2, H / 2, fade_in=0.5, fade_out=0.6, z=1)
    cy = 7
    beats = [0.3] + c.beats_in(0.5, end - 0.3) + [end]
    homes = times(s, "home")
    m, hr = 30, 11
    solo = SAX
    for k, (p, q) in enumerate(zip(beats, beats[1:])):
        if solo[0] <= p < solo[0] + 8.0:
            m = (m + 10) % 60                            # spinning in the sax break
        elif any(p <= h < q for h in homes):
            m = min(59, m + 7)
        else:
            m = (m + 1) % 60
        if p >= end - 3.5:
            m, hr = 0, 12
        s.pic(clock(s, "w", W - 2, m, hr), p, q, W / 2, cy, fade_in=0.5 if k == 0 else 0,
              fade_out=0.6 if q == end else 0, z=5)
    for h in homes:
        s.ring(h, W / 2, cy, BRASS, r=8, width=1, dur=0.6, z=8)
    a, b = PRE
    bell = s.drawn("chx_bell", 5, 5, lambda d, im: (d.polygon([(2, 0), (4, 4), (0, 4)], fill=BRASS + (255,)),
                                                      d.point((2, 4), fill=(150, 120, 6, 255))))
    pb = [a] + c.beats_in(a + 0.2, b - 0.2) + [b]
    for k, (p, q) in enumerate(zip(pb, pb[1:])):
        s.pic(bell, p, q, W / 2 + (1 if k % 2 else -1), 19, fade_in=0.3 if k == 0 else 0,
              fade_out=0.3 if q == b else 0, z=6)
    s.show(art(s, "star", 1), end - 3.5, end, W / 2, 20, enter="pop", exit="fade", z=10)
    s.twinkle(end - 3.5, end, (BRASS, WHITE), count=4, z=9)


def home_window(s):
    c = s.cues
    W, H = s.W, s.H
    end = c.duration - 0.2

    def panes(d, im):
        d.rectangle([0, 0, W - 1, H - 1], fill=(14, 24, 60, 255))
        d.rectangle([0, 0, W - 1, H - 1], outline=CAMEL + (255,))
        d.line([(W // 2, 0), (W // 2, H - 4)], fill=CAMEL + (255,))
        d.line([(0, H // 2 - 2), (W - 1, H // 2 - 2)], fill=CAMEL + (255,))
        d.rectangle([0, H - 3, W - 1, H - 1], fill=(130, 74, 40, 255))          # sill
    s.pic(s.drawn(f"chx_panes{W}x{H}", W, H, panes), 0.3, end, W / 2, H / 2, fade_in=0.5, fade_out=0.6, z=1)
    s.snow(0.3, end, count=4, speed=5, z=2)
    lt = (times(s, "light", PRE[0], CH1[0] + 1) or [PRE[1] - 1])[-1]
    cd = art(s, "candle", 1)
    cw, chh = s.size(cd)
    unlit = art(s, "candle", 1, recolor={"o": ".", "O": "."})
    s.pic(unlit, 0.3, lt, 4, H - 3 - chh / 2, fade_in=0.5, z=6)
    s.pic(cd, lt, end, 4, H - 3 - chh / 2, fade_out=0.6, z=6)
    s.ring(lt, 4, H - 3 - chh / 2, WARM, r=6, width=1, dur=0.6, z=8)
    xm = (times(s, "christmas", *CH1) or [CH1[0] + 4])[0]
    s.show(art(s, "wreath", 1), xm - 0.05, end, W / 2, 6, enter="top", exit="fade", z=7)
    a, b = CH2
    pile = s.drawn("chx_sillsnow", W, 2, lambda d, im: d.rectangle([0, 0, W - 1, 1], fill=(235, 240, 250, 255)))
    s.pic(pile, a + 2, end, W / 2, H - 4, fade_in=2.0, fade_out=0.6, z=9)
    a, b = CH3
    tr = art(s, "tree", 1)
    tw, th = s.size(tr)
    tx, ty = W - 1 - tw / 2 - 1, H - 3 - th / 2
    s.pic(art(s, "tree", 1, recolor={"Y": "G", "P": "G", "B": "G"}), a, b, tx, ty, fade_in=0.4, z=5)
    lit = 0
    hm = times(s, "home", a, b) + [b]
    for p, q in zip(hm, hm[1:]):
        lit += 1
        keep = {"Y", "P", "B"}
        rc = {} if lit >= 3 else ({"P": "G", "B": "G"} if lit == 1 else {"B": "G"})
        s.pic(art(s, "tree", 1, recolor=rc), p, q, tx, ty, z=5)
        s.ring(p, tx, ty, BRASS, r=5, width=1, dur=0.5, z=8)
    s.pic(tr, b, end, tx, ty, fade_out=0.6, z=5)


def living_room(s):
    c = s.cues
    W, H = s.W, s.H
    end = c.duration - 0.2
    fl = H - 3                                         # floor line

    def room(d, im):
        d.rectangle([0, 0, W - 1, fl], fill=(46, 14, 18, 255))                  # deep red wallpaper
        for x in range(1, W, 4):
            d.line([(x, 0), (x, fl)], fill=(60, 20, 24, 255))
        d.rectangle([0, fl + 1, W - 1, H - 1], fill=(110, 64, 36, 255))         # floorboards
    s.pic(s.drawn(f"chx_room{W}x{H}", W, H, room), 0.3, end, W / 2, H / 2, fade_in=0.5, fade_out=0.6, z=1)
    hw, hh = 14, 12
    hx, hy = 9, fl - hh / 2 + 1
    fire = (times(s, "fire", PRE[0], CH1[0] + 1) or [PRE[1]])[0]
    s.pic(hearth(s, hw, hh, 99), 0.3, fire, hx, hy, fade_in=0.5, z=4)
    t, k = fire, 0
    while t < end - 0.05:
        q = min(end, t + 0.2)
        s.pic(hearth(s, hw, hh, k % 6), t, q, hx, hy, fade_out=0.6 if q >= end else 0, z=4)
        t, k = q, k + 1
    s.twinkle(fire, end, ((255, 140, 20), WARM), count=4, z=3)
    a, b = VERSE
    for j, t in enumerate(c.bars_in(a + 1.0, b - 2.0)[:3]):
        col = ("R", "G", "B")[j]
        sk = s.drawn(f"chx_stock{col}", 3, 5, lambda d, im, col=col: (
            d.rectangle([0, 0, 2, 0], fill=WHITE + (255,)),
            d.rectangle([0, 1, 1, 3], fill={"R": SRED, "G": PINE, "B": TRAIN}[col] + (255,)),
            d.rectangle([0, 3, 2, 4], fill={"R": SRED, "G": PINE, "B": TRAIN}[col] + (255,))))
        x = hx - 4 + j * 4
        s.glide(sk, [(t, x, -3), (t + 0.3, x, hy - hh / 2 + 3)], z=6)
        s.pic(sk, t + 0.3, end, x, hy - hh / 2 + 3, fade_out=0.6, z=6)
    # the front door on the right
    dw, dh = 9, 16
    dx, dy = W - 1 - dw / 2 - 1, fl - dh / 2 + 1
    door = s.drawn("chx_door", dw, dh, lambda d, im: (d.rectangle([0, 0, dw - 1, dh - 1], fill=(20, 70, 40, 255)),
                                                      d.rectangle([0, 0, dw - 1, dh - 1], outline=CAMEL + (255,)),
                                                      d.point((dw - 3, dh // 2), fill=BRASS + (255,))))
    hm3 = times(s, "home", *CH3)
    t_open = hm3[-1] if hm3 else CH3[1] - 3
    s.pic(door, 0.3, t_open, dx, dy, fade_in=0.5, z=5)
    xm = (times(s, "christmas", *CH1) or [CH1[0] + 4])[0]
    wr = art(s, "wreath", 1)
    s.show(wr, xm - 0.05, t_open, dx, dy - 3, enter="pop", exit=None, z=7)
    opened = s.drawn("chx_dooropen", dw, dh, lambda d, im: (d.rectangle([0, 0, dw - 1, dh - 1], fill=WARM + (255,)),
                                                           d.rectangle([0, 0, 1, dh - 1], fill=(20, 70, 40, 255)),
                                                           d.rectangle([0, 0, dw - 1, dh - 1], outline=CAMEL + (255,))))
    s.pic(opened, t_open, end, dx, dy, fade_out=0.6, z=5)
    s.ring(t_open, dx, dy, WARM, r=14, width=2, dur=0.8, z=9)
    sc = art(s, "suitcase", 1)
    sw, sh = s.size(sc)
    s.glide(sc, [(t_open + 0.3, dx, -sh), (t_open + 0.9, dx, fl - sh / 2 + 1)], z=8)
    s.pic(sc, t_open + 0.9, end, dx, fl - sh / 2 + 1, fade_out=0.6, z=8)
    lc = times(s, "coming", t_open, end)
    if lc:
        s.show(art(s, "heart", 1), lc[-1], end, W / 2, 6, enter="pop", exit="fade", hits=c.beats_in(lc[-1] + 0.3, end - 0.6),
               z=12)

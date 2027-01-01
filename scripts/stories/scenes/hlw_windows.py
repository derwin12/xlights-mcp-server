"""'This Is Halloween' - the upper windows and Matrix Seeds, each its own Halloween Town place.

    python matrix_scenes.py stories/scenes/hlw_windows.py SEQ --model "Window Frame-Upper-1 Matrix" --size 13x27 --out SEQ
    python matrix_scenes.py stories/scenes/hlw_windows.py SEQ --model "Window Frame-Upper-3 Matrix" --size 17x27 --out SEQ
    python matrix_scenes.py stories/scenes/hlw_windows.py SEQ --model "Matrix Seeds" --size 28x27 --out SEQ  (28x41 prod)

  Upper-1  a candle in a haunted window: the flame flickers on the beats, a bat flits past on each 'halloween', the
           cobweb in the corner grows each song part; the candle blows out at the end (a curl of smoke)
  Upper-3  the witches' cauldron: toxic-green bubbles rise on the beats in the hooks, a green splash ring on each
           'scream', the potion bottle beside it fills a little more every hook run
  Seeds    the graveyard under the moon: tombstones and a cross behind the iron gate; in each hook run another ghost
           rises out of a grave and stays, bobbing on the beats; in the Pumpkin King part they all swirl round the
           moon, which flares orange
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from hlw_common import (GHOST, KING, MOONY, ORANGE, PARTS, PURPLE, TOXIC, WHITE, art, choruses,  # noqa: E402
                        sky, times)

PREFIX = "hlw_windows"
BACKS = {"Upper-1": [((20, 0, 40), (70, 20, 110)), ((30, 0, 50), (90, 30, 130))],
         "Upper-3": [((0, 30, 10), (20, 90, 40)), ((0, 40, 20), (30, 110, 50))],
         "Seeds": [((6, 6, 40), (40, 20, 90)), ((10, 8, 50), (50, 30, 100))]}


def model(s):
    return sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else "Matrix Seeds"


def web(s, n):
    """A corner cobweb with n strands (grows each part)."""
    def draw(d, im):
        col = (170, 170, 190, 255)
        for k in range(min(n, 3)):
            r = 2 + k * 2
            d.arc([-r, -r, r, r], 0, 90, fill=col)
        for ang in range(0, 91, 30):
            import math
            L = 2 + min(n, 3) * 2
            d.line([(0, 0), (round(L * math.cos(math.radians(ang))), round(L * math.sin(math.radians(ang))))],
                   fill=col)
    sz = 3 + min(n, 3) * 2
    return s.drawn(f"hlw_web{n}", sz, sz, draw)


def candle(s, h, phase, lit=True):
    def draw(d, im):
        cx = 6
        d.rectangle([cx - 2, 8, cx + 2, h - 3], fill=(235, 235, 220, 255))          # wax
        d.point((cx - 2, 9), fill=(255, 255, 255, 255))
        d.line([(cx - 1, 10), (cx - 1, 12)], fill=(255, 255, 240, 255))            # a drip
        d.rectangle([cx - 4, h - 2, cx + 4, h - 1], fill=(150, 150, 170, 255))      # holder
        d.point((cx, 7), fill=(90, 70, 60, 255))                                     # wick
        if lit:
            dx = (0, 1, -1)[phase]
            d.ellipse([cx - 1 + dx, 2, cx + 1 + dx, 6], fill=ORANGE + (255,))
            d.point((cx + dx, 1 + (phase == 2)), fill=MOONY + (255,))
            d.point((cx + dx, 4), fill=(255, 250, 200, 255))
    return s.drawn(f"hlw_candle{h}p{phase}{'' if lit else 'o'}", 13, h, draw)


def cauldron(s, W, H, phase):
    def draw(d, im):
        cx = W // 2
        by = H - 4
        for k in range(-4, 5, 2):                                                   # fire under it
            hgt = 2 + ((k + phase) % 3)
            d.line([(cx + k, by + 3 - hgt), (cx + k, by + 3)], fill=ORANGE + (255,))
            d.point((cx + k, by + 3 - hgt), fill=MOONY + (255,))
        d.ellipse([cx - 5, by - 8, cx + 5, by + 1], fill=(84, 70, 110, 255))       # pot (violet-grey, never black)
        d.rectangle([cx - 6, by - 8, cx + 6, by - 7], fill=(120, 100, 150, 255))   # rim
        d.rectangle([cx - 5, by - 9, cx + 5, by - 9], fill=TOXIC + (255,))        # brew
        for x in range(cx - 4, cx + 5, 3):
            d.point((x + phase % 2, by - 10), fill=TOXIC + (255,))
    return s.drawn(f"hlw_cauldron{W}x{H}p{phase}", W, H, draw)


def potion(s, level):
    def draw(d, im):
        d.rectangle([2, 0, 3, 2], fill=(170, 170, 190, 255))
        d.rectangle([0, 3, 5, 10], outline=PURPLE + (255,))
        if level:
            d.rectangle([1, 10 - level, 4, 9], fill=TOXIC + (255,))
    return s.drawn(f"hlw_potion{level}", 6, 11, draw)


def graveyard(s, W, h):
    """Tombstones + a cross in a row on the grass, the iron gate behind (h rows tall)."""
    def draw(d, im):
        gate = (130, 130, 150, 255)
        for x in range(0, W, 3):                                                     # iron gate railings
            d.line([(x, h - 10), (x, h - 3)], fill=gate)
            d.point((x, h - 11), fill=gate)
        d.line([(0, h - 8), (W - 1, h - 8)], fill=gate)
        stone, edge = (120, 110, 150, 255), (70, 60, 100, 255)
        for x0 in (2, W - 9):                                                        # two tombstones
            d.rectangle([x0, h - 8, x0 + 6, h - 2], fill=stone)
            d.ellipse([x0, h - 11, x0 + 6, h - 5], fill=stone)
            d.line([(x0 + 2, h - 7), (x0 + 4, h - 7)], fill=edge)
            d.line([(x0 + 3, h - 8), (x0 + 3, h - 5)], fill=edge)
        cx = W // 2                                                                   # a cross in the middle
        d.rectangle([cx - 1, h - 10, cx, h - 2], fill=stone)
        d.rectangle([cx - 3, h - 8, cx + 2, h - 7], fill=stone)
        for x in range(W):                                                            # grass
            d.line([(x, h - 2 - (x % 3 == 1)), (x, h - 1)], fill=((40, 130, 20) if x % 2 else TOXIC) + (255,))
    return s.drawn(f"hlw_grave{W}x{h}", W, h, draw)


def cy(s, key):
    """Centre y that puts a (content-cropped) picture on the window's bottom row."""
    return s.H - s.size(key)[1] / 2


def minighost(s):
    rows = [".WWWWW.", "WWWWWWW", "WpWWWpW", "WWWWWWW", "WWWpWWW", "WWWWWWW", "WWWWWWW", "W.W.W.W"]
    cols = {"W": GHOST, "p": (60, 10, 100)}

    def draw(d, im):
        for y, r in enumerate(rows):
            for x, ch in enumerate(r):
                if ch in cols:
                    d.point((x, y), fill=cols[ch] + (255,))
    return s.drawn("hlw_minighost", 7, 8, draw)


def build(s):
    c = s.cues
    W, H = s.W, s.H
    end = c.duration - 0.2
    m = model(s)
    hooks = choruses(s)
    NIGHTS = BACKS["Upper-1" if "Upper-1" in m else "Upper-3" if "Upper-3" in m else "Seeds"]
    for k, (name, (a, b)) in enumerate(PARTS):                   # the backdrop, a shade per part
        a, b = max(a, 0.2), min(b, end)
        if b - a > 0.3:
            s.pic(sky(s, f"hlw_wn{k % 2}", *NIGHTS[k % 2]), a, b, W / 2, H / 2, fade_in=0.4 if a < 1 else 0,
                  fade_out=0.5 if b >= end else 0, z=1)
    blowout = end - 3.0

    if "Upper-1" in m:
        beats = [0.4] + c.beats_in(0.6, blowout - 0.2) + [blowout]
        for j, (p, q) in enumerate(zip(beats, beats[1:])):
            s.pic(candle(s, H - 4, j % 3), p, q, W / 2, H / 2 + 2, fade_in=0.6 if j == 0 else 0, z=10)
        s.pic(candle(s, H - 4, 0, lit=False), blowout, end, W / 2, H / 2 + 2, fade_out=0.6, z=10)
        smoke = s.drawn("hlw_smoke", 1, 1, lambda d, im: d.point((0, 0), fill=(150, 150, 170, 255)))
        for j in range(5):
            t0 = blowout + j * 0.4
            s.glide(smoke, [(t0, W / 2, 7), (t0 + 1.4, W / 2 + (1 if j % 2 else -1) * 2, 0)], z=11)
        for k, (name, (a, b)) in enumerate(PARTS):
            a, b = max(a, 0.4), min(b, end)
            wb = web(s, 1 + k // 4)
            ww, wh = s.size(wb)
            s.pic(wb, a, b, ww / 2, wh / 2, z=12)
        bt = art(s, "bat2", 1)
        bw, _ = s.size(bt)
        for j, t in enumerate(times(s, "halloween")[::2]):
            s.glide(bt, [(t - 0.3, -bw / 2 if j % 2 else W + bw / 2, 6 + j % 3),
                         (t + 0.9, W + bw / 2 if j % 2 else -bw / 2, 4)], z=14)

    elif "Upper-3" in m:
        marks = [0.4] + [x for h in hooks for x in (h["a"], h["z"])] + [end]
        level = 0
        for a, b in zip(marks, marks[1:]):
            if b - a < 0.3:
                continue
            hook = any(abs(a - h["a"]) < 0.01 for h in hooks)
            if hook:
                level = min(7, level + 2)
                beats = [a] + c.beats_in(a + 0.2, b - 0.2) + [b]
                bub = s.drawn("hlw_bubble", 1, 1, lambda d, im: d.point((0, 0), fill=TOXIC + (255,)))
                for j, (p, q) in enumerate(zip(beats, beats[1:])):
                    s.pic(cauldron(s, W, H, j % 3), p, q, W / 2, cy(s, cauldron(s, W, H, j % 3)), z=10)
                    xx = W / 2 + (-4, 2, -1, 4, 0)[j % 5]
                    s.glide(bub, [(p, xx * 0.6 + W * 0.2, H - 14), (p + 0.9, xx * 0.6 + W * 0.2 + (1 if j % 2 else -1), H - 21)], z=11)
            else:
                beats = [a] + c.bars_in(a + 0.2, b - 0.2) + [b]
                for j, (p, q) in enumerate(zip(beats, beats[1:])):
                    s.pic(cauldron(s, W, H, j % 3), p, q, W / 2, cy(s, cauldron(s, W, H, j % 3)), fade_in=0.4 if p < 1 else 0,
                          fade_out=0.6 if q >= end else 0, z=10)
            s.pic(s.drawn("hlw_shelf", 8, 1, lambda d, im: d.line([(0, 0), (7, 0)], fill=(150, 90, 50, 255))),
                  a, b, W - 4, 13, fade_out=0.6 if b >= end else 0, z=11)
            s.pic(potion(s, level), a, b, W - 4, 7, fade_out=0.6 if b >= end else 0, z=12)
        for t in times(s, "scream"):
            s.ring(t, W / 2, H - 13, TOXIC, r=12, width=2, dur=0.7)
        for t in times(s, "witch"):
            s.show(art(s, "witchhat", 1), t, t + 1.4, 6, 5, enter="top", exit="fade", z=14)

    else:                                                         # Matrix Seeds: the graveyard
        oy = (H - 27) / 2                                         # centre the 27-row scene in a taller window
        gv = graveyard(s, W, 14)
        s.pic(gv, 0.4, end, W / 2, oy + 27 - 7, fade_in=0.6, fade_out=0.6, z=10)
        mn = art(s, "moon", 1)
        s.pic(mn, 0.4, KING[0], W / 2, oy + 7, fade_in=1.0, z=5)
        gh = minighost(s)
        gw, ghh = s.size(gh)
        spots = [(5, 0), (W - 6, 0), (W / 2, 4), (W * 0.3, 8), (W * 0.7, 8)]
        risen = []
        for n, h in enumerate(hooks):
            if n >= len(spots):
                break
            x, dy = spots[n]
            t = h["a"] + 0.3
            y = oy + 12 - dy
            s.glide(gh, [(t, x, oy + 27), (t + 1.2, x, y)], z=14 + n)
            risen.append((x, y, t + 1.2, n))
        for x, y, t0, n in risen:
            t1 = KING[0]
            beats = [t0] + c.beats_in(t0 + 0.2, t1 - 0.2) + [t1]
            for j, (p, q) in enumerate(zip(beats, beats[1:])):
                if j % 2 == n % 2:
                    s.pic(gh, p, q, x, y - 1, z=14 + n)
                else:
                    s.pic(gh, p, q, x, y, z=14 + n)
        # the Pumpkin King part: the moon flares orange, every ghost swirls round it
        a, b = KING[0], min(end, KING[1] + 6)
        s.pic(art(s, "moon", 1, recolor={"Y": "O", "y": "o"}), a, b, W / 2, oy + 7, fade_out=0.8, z=5)
        s.ring(a + 0.1, W / 2, oy + 7, ORANGE, r=18, width=2, dur=0.8)
        import math
        for n in range(len(risen)):
            pts = []
            for j in range(13):
                f = j / 12
                ang = 2 * math.pi * (f * 1.5 + n / max(1, len(risen)))
                pts.append((a + f * (b - a), W / 2 + 10 * math.cos(ang), oy + 9 + 6 * math.sin(ang)))
            s.glide(gh, pts, z=14 + n)
        s.pic(mn, b, end, W / 2, oy + 7, fade_in=0.6, fade_out=0.6, z=5)
        s.twinkle(0.4, end, (GHOST, MOONY), count=4, steps=30, z=3)
        _ = (PURPLE, WHITE)
    s.windows = [(0.0, c.duration)]

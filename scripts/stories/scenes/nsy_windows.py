"""*NSYNC 'Merry Christmas, Happy Holidays' - the upper windows and Matrix Seeds, each its own place from the video.

    python matrix_scenes.py stories/scenes/nsy_windows.py SEQ --model "Window Frame-Upper-1 Matrix" --size 13x27 --out SEQ
    python matrix_scenes.py stories/scenes/nsy_windows.py SEQ --model "Window Frame-Upper-3 Matrix" --size 17x27 --out SEQ
    python matrix_scenes.py stories/scenes/nsy_windows.py SEQ --model "Matrix Seeds" --size 28x27 --out SEQ  (28x41 prod)

  Upper-1  the North Pole signpost (red / white striped pole, the arrow sign) in falling snow; the snow piles up a
           little more every song part; the sign lights gold on each 'holiday', a star twinkles on top on 'merry'
  Upper-3  the party tree (the video's big lit tree): a pine in a night window that gets more bulbs every hook run,
           bulbs blinking on the beats in the hooks, and its star on the last run
  Seeds    Santa sick in bed (the skit the song was cut from - only as a picture): he sleeps under the quilt, zzz rising,
           the elf in lime green waiting at the bedside; in each hook he perks up (bobbing on the beats, the
           his hat bobbing); in the last refrain he jumps up and the sleigh flies off over the bed
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from nsy_common import (AMBER, FINAL, LIME, PARTS, SCARLET, SNOW, WHITE, XGREEN, art, choruses, fit,  # noqa: E402
                        sky, times)

PREFIX = "nsy_windows"
BACKS = {"Upper-1": [((0, 60, 24), (20, 140, 70)), ((0, 80, 40), (40, 170, 90))],
         "Upper-3": [((70, 0, 12), (170, 24, 36)), ((90, 0, 30), (190, 36, 60))],
         "Seeds": [((8, 14, 50), (24, 50, 110)), ((10, 20, 60), (40, 70, 130))]}


def model(s):
    return sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else "Matrix Seeds"


def signpost(s, w, h, lit):
    def draw(d, im):
        x = w // 2
        for y in range(6, h):
            d.point((x, y), fill=(SCARLET if (y // 2) % 2 else WHITE) + (255,))
            d.point((x - 1, y), fill=(SCARLET if (y // 2) % 2 else WHITE) + (255,))
        col = AMBER if lit else WHITE
        d.rectangle([0, 1, w - 2, 5], fill=col + (255,))                       # the arrow sign
        d.polygon([(w - 2, 0), (w - 1, 3), (w - 2, 6)], fill=col + (255,))
        for k in range(1, w - 3, 2):
            d.point((k, 3), fill=SCARLET + (255,))
    return s.drawn(f"nsy_sign{w}x{h}{'l' if lit else ''}", w, h, draw)


def pile(s, w, h):
    def draw(d, im):
        import math
        for x in range(w):
            top = round(1 + math.sin(x / 2.5))
            d.line([(x, top), (x, h - 1)], fill=SNOW + (255,))
    return s.drawn(f"nsy_pile{w}x{h}", w, h, draw)


def party_tree(s, w, h, bulbs, phase, star):
    def draw(d, im):
        cx = w // 2
        for y in range(3, h - 3):
            half = round((y - 2) * (w / 2 - 1) / (h - 5))
            d.line([(cx - half, y), (cx + half, y)], fill=(20, 120, 50, 255))
        d.rectangle([cx - 1, h - 3, cx, h - 1], fill=(110, 70, 40, 255))
        spots = [(cx + ((k * 7) % 9) - 4, 6 + (k * 5) % (h - 10)) for k in range(24)]
        cols = (SCARLET, AMBER, WHITE, LIME)
        for k, (x, y) in enumerate(spots[:bulbs]):
            half = round((y - 2) * (w / 2 - 1) / (h - 5))
            x = max(cx - half, min(cx + half, x))
            on = (k + phase) % 3 != 0
            d.point((x, y), fill=(cols[k % 4] if on else (60, 60, 40)) + (255,))
        if star:
            d.point((cx, 1), fill=AMBER + (255,))
            d.line([(cx - 1, 2), (cx + 1, 2)], fill=AMBER + (255,))
            d.point((cx, 3), fill=WHITE + (255,))
    return s.drawn(f"nsy_ptree{w}x{h}b{bulbs}p{phase}{'s' if star else ''}", w, h, draw)


def bedroom(s, w, h, up, santa=True):
    """Santa in bed: headboard, pillow, his face with the red hat and white beard, the quilt; `up` px sat up."""
    def draw(d, im):
        d.rectangle([0, 0, w - 1, h - 1], fill=(60, 30, 24, 255))                        # wallpaper
        for x in range(1, w, 4):
            d.line([(x, 0), (x, h - 9)], fill=(74, 38, 30, 255))
        bx0, bx1, by = 3, w - 4, h - 9
        d.rectangle([bx0, by - 9, bx0 + 1, h - 2], fill=(120, 76, 44, 255))             # headboard post
        d.rectangle([bx0, by - 9, bx0 + 6, by - 8], fill=(120, 76, 44, 255))
        d.rectangle([bx0 + 2, by - 4, bx0 + 8, by - 1], fill=SNOW + (255,))             # pillow
        fx, fy = bx0 + 5, by - 4 - up
        if not santa:
            d.rectangle([bx0 + 2, by, bx1, by + 4], fill=SCARLET + (255,))
            d.rectangle([bx0 + 3, by - 1, bx0 + 12, by], fill=(200, 20, 20, 255))         # the quilt thrown back
            d.rectangle([bx0 + 2, by + 5, bx1, by + 6], fill=(120, 76, 44, 255))
            d.rectangle([bx1 - 1, by - 3, bx1, h - 2], fill=(120, 76, 44, 255))
            return
        d.rectangle([fx - 1, fy - 1, fx + 3, fy + 2], fill=(250, 200, 170, 255))         # face
        d.rectangle([fx - 2, fy + 2, fx + 4, fy + 4], fill=SNOW + (255,))               # beard
        d.rectangle([fx - 2, fy - 3, fx + 4, fy - 2], fill=SCARLET + (255,))             # hat
        d.point((fx + 5, fy - 2), fill=SNOW + (255,))
        d.rectangle([fx - 2, fy - 1, fx + 4, fy - 1], fill=SNOW + (255,))
        d.point((fx, fy), fill=(60, 40, 30, 255))
        d.point((fx + 2, fy), fill=(60, 40, 30, 255))
        d.point((fx + 1, fy + 1), fill=(230, 90, 80, 255))                               # red nose
        d.rectangle([bx0 + 2, by, bx1, by + 4], fill=SCARLET + (255,))                   # quilt
        for x in range(bx0 + 3, bx1, 3):
            d.point((x, by + 2), fill=AMBER + (255,))
        d.rectangle([bx0 + 2, by + 5, bx1, by + 6], fill=(120, 76, 44, 255))             # bed frame
        d.rectangle([bx1 - 1, by - 3, bx1, h - 2], fill=(120, 76, 44, 255))              # foot board
    return s.drawn(f"nsy_bed{w}x{h}u{up}{'' if santa else 'e'}", w, h, draw)


def elf(s):
    def draw(d, im):
        g, gd, skin = LIME, (90, 170, 0), (200, 140, 90)
        d.polygon([(1, 3), (4, 0), (6, 3)], fill=g + (255,))                             # pointed hat
        d.point((4, 0), fill=WHITE + (255,))
        d.rectangle([1, 3, 5, 5], fill=skin + (255,))
        d.point((2, 4), fill=(40, 30, 20, 255))
        d.point((4, 4), fill=(40, 30, 20, 255))
        d.rectangle([0, 6, 6, 11], fill=g + (255,))                                      # lime suit
        d.rectangle([3, 6, 3, 8], fill=SCARLET + (255,))                                 # red tie
        d.rectangle([1, 12, 2, 14], fill=gd + (255,))
        d.rectangle([4, 12, 5, 14], fill=gd + (255,))
    return s.drawn("nsy_elf", 7, 15, draw)


def thermometer(s, level):
    def draw(d, im):
        d.rectangle([1, 0, 2, 9], fill=WHITE + (255,))
        d.rectangle([0, 9, 3, 11], fill=SCARLET + (255,))
        d.rectangle([1, 9 - level, 2, 9], fill=SCARLET + (255,))
    return s.drawn(f"nsy_therm{level}", 4, 12, draw)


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
            s.pic(sky(s, f"nsy_wn{k % 2}", *NIGHTS[k % 2]), a, b, W / 2, H / 2, fade_in=0.4 if a < 1 else 0,
                  fade_out=0.5 if b >= end else 0, z=1)

    if "Upper-1" in m:
        sg, sl = signpost(s, W, H - 2, False), signpost(s, W, H - 2, True)
        s.pic(sg, 0.4, end, W / 2, H / 2 + 1, fade_in=0.6, fade_out=0.6, z=10)
        for t in times(s, "holiday"):
            s.pic(sl, t, min(t + 0.9, end), W / 2, H / 2 + 1, fade_out=0.3, z=11)
        for k, (name, (a, b)) in enumerate(PARTS):
            a, b = max(a, 0.4), min(b, end)
            ph = 1 + min(6, k // 2)
            s.pic(pile(s, W, ph + 1), a, b, W / 2, H - ph / 2 - 0.5, z=12)
            s.snow(a, b, count=3, speed=6, z=5)
        for t in times(s, "merry")[::2]:
            s.show(art(s, "star", 1), t, t + 0.8, W / 2, 2, enter="pop", exit="fade", z=14)

    elif "Upper-3" in m:
        marks = [0.4] + [x for h in hooks for x in (h["a"], h["z"])] + [end]
        bulbs = 0
        for a, b in zip(marks, marks[1:]):
            if b - a < 0.3:
                continue
            hook = any(abs(a - h["a"]) < 0.01 for h in hooks)
            if hook:
                bulbs = min(24, bulbs + 4)
            star = a >= FINAL[0] - 0.01
            if hook:
                beats = [a] + c.beats_in(a + 0.2, b - 0.2) + [b]
                for j, (p, q) in enumerate(zip(beats, beats[1:])):
                    s.pic(party_tree(s, W, H - 2, bulbs, j % 3, star), p, q, W / 2, H / 2 + 1, z=10)
            else:
                s.pic(party_tree(s, W, H - 2, bulbs, 0, star), a, b, W / 2, H / 2 + 1, fade_in=0.4 if a < 1 else 0,
                      fade_out=0.6 if b >= end else 0, z=10)
                s.snow(a, b, count=3, speed=5, z=5)
        for t in times(s, "holiday", FINAL[0], end)[:1]:
            s.ring(t, W / 2, 2, AMBER, r=12, width=2, dur=0.8)

    else:                                                         # Matrix Seeds: Santa sick in bed
        oy = (H - 27) / 2                                         # centre the 27-row room in a taller window
        room = [bedroom(s, W, 27, u) for u in (0, 1, 2)]
        el = elf(s)
        ew, eh = s.size(el)
        leap = (times(s, "merry", FINAL[0], end) or [FINAL[0] + 4])[0]
        marks = [0.4] + [x for h in hooks for x in (h["a"], h["z"])]
        marks = sorted(x for x in marks if x < leap) + [leap]
        level = 8
        for a, b in zip(marks, marks[1:]):
            if b - a < 0.3:
                continue
            hook = any(abs(a - h["a"]) < 0.01 for h in hooks)
            if hook:
                level = max(2, level - 1)
                beats = [a] + c.beats_in(a + 0.2, b - 0.2) + [b]
                for j, (p, q) in enumerate(zip(beats, beats[1:])):
                    s.pic(room[1 + j % 2], p, q, W / 2, oy + 13.5, z=10)
            else:
                s.pic(room[0], a, b, W / 2, oy + 13.5, fade_in=0.5 if a < 1 else 0, z=10)
                for j in range(int((b - a) / 1.6)):
                    t0 = a + j * 1.6
                    s.glide(art(s, "zzz", 1), [(t0, 11, oy + 12), (t0 + 1.5, 15, oy + 2)], z=12)
        s.pic(el, 0.4, leap, W - 4, oy + 27 - eh / 2 - 1, fade_in=0.5, z=13)
        # the leap: the empty bed, the sleigh lifts off over it, the elf waves
        s.pic(bedroom(s, W, 27, 0, santa=False), leap, end, W / 2, oy + 13.5, fade_out=0.6, z=10)
        team = art(s, "santasleigh", 1)
        tw, th = s.size(team)
        s.glide(team, [(leap, 8, oy + 14), (leap + 2.5, W + tw / 2, oy + 2)], z=15)
        s.show(el, leap, end, W - 4, oy + 27 - eh / 2 - 1, enter=None, exit="fade",
               hits=c.beats_in(leap + 0.3, end - 0.5), amp=2, z=13)
        s.twinkle(leap, end, (WHITE, AMBER, SCARLET), count=6, steps=25, z=3)
    _ = (fit, XGREEN)
    s.windows = [(0.0, c.duration)]

"""I Gotta Feeling (2026) - the drawn pixel art shared by the song's stories (all drawn at LED size with PIL).

Every function registers its picture on story `s` (s.drawn) and returns the key; the name carries the parameters,
so a picture is drawn once per size / state.
"""

from __future__ import annotations

import math

from igf_common import CREAM, CYAN, GOLD, MAGENTA, MOON, NEON, RED, SILVER, UV, WHITE, rnd, times

A = 255


def _c(col, a=A):
    return tuple(col[:3]) + (a,)


def moon(s, r=5):
    """A cream crescent moon, d = 2r+1."""
    d = 2 * r + 1

    def draw(dr, im):
        dr.ellipse([0, 0, d - 1, d - 1], fill=_c(MOON))
        dr.ellipse([0, 0, d - 1, d - 1], outline=_c((255, 255, 230)))
        off = max(2, round(r * 0.8))
        dr.ellipse([off, -1, d - 1 + off, d - 2], fill=(0, 0, 0, 0))
        dr.point((r // 2, r), fill=_c((220, 200, 150)))
    return s.drawn(f"igf_moon{r}", d, d, draw)


def skyline(s, w, h, lit=1.0, seed=0, neon=None):
    """A row of city buildings w x h; `lit` = share of windows lit (they light in a fixed order); neon = a colour for
    the roof signs (None: none)."""
    def draw(dr, im):
        x = 0
        k = 0
        while x < w:
            bw = 4 + int(rnd(seed + k, 1) * 6)
            bh = max(4, int(h * (0.35 + 0.65 * rnd(seed + k, 2))))
            top = h - bh
            col = (18 + 10 * (k % 2), 16, 44 + 14 * (k % 3))
            dr.rectangle([x, top, min(w - 1, x + bw - 2), h - 1], fill=_c(col))
            for yy in range(top + 1, h - 1, 2):
                for xx in range(x + 1, min(w - 1, x + bw - 2), 2):
                    if rnd(xx * 7 + yy * 13 + seed, 3) < lit:
                        warm = rnd(xx + yy, 4) < 0.7
                        dr.point((xx, yy), fill=_c((255, 210, 110) if warm else (170, 220, 255)))
            if neon and bh > h * 0.6:
                dr.line([(x, top - 1), (min(w - 1, x + bw - 2), top - 1)], fill=_c(neon))
            x += bw
            k += 1
    return s.drawn(f"igf_sky{w}x{h}_{int(lit * 100)}_{seed}_{'n' if neon else ''}"
                   f"{'%02x%02x%02x' % neon if neon else ''}", w, h, draw)


def glass(s, w=7, h=11, level=0.0, drink=GOLD, bubbles=0):
    """A party tumbler (silver outline, wider at the top), filled to `level` 0..1; bubbles = a bubble pattern no."""
    def draw(dr, im):
        for y in range(h):
            inset = round((y / max(1, h - 1)) * (w * 0.18))
            x0, x1 = inset, w - 1 - inset
            filled = y >= h - 1 - round(level * (h - 2))
            if 0 < y < h - 1 and filled:
                dr.line([(x0 + 1, y), (x1 - 1, y)], fill=_c(drink))
            dr.point((x0, y), fill=_c(SILVER))
            dr.point((x1, y), fill=_c(SILVER))
        dr.line([(round(w * 0.18), h - 1), (w - 1 - round(w * 0.18), h - 1)], fill=_c(SILVER))
        if level > 0.2 and bubbles:
            for i in range(3):
                bx = 2 + int(rnd(bubbles * 3 + i, 5) * (w - 4))
                by = h - 2 - int(rnd(bubbles * 3 + i, 6) * level * (h - 3))
                dr.point((bx, by), fill=_c(WHITE))
        if level > 0.95:
            dr.line([(1, 1), (w - 2, 1)], fill=_c(WHITE))          # foam on top
    return s.drawn(f"igf_glass{w}x{h}_{int(level * 100)}_{'%02x%02x%02x' % drink}_{bubbles}", w, h, draw)


def bottle(s, w, h):
    """A green bottle tipped over, neck down to the left, squeezed to w x h. -> (key, x, y of the lip in the picture)"""
    from PIL import Image, ImageDraw
    im = Image.new("RGBA", (300, 300), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rectangle([115, 110, 185, 260], fill=(24, 184, 72, 255))                         # body
    d.polygon([(115, 112), (185, 112), (165, 78), (135, 78)], fill=(24, 184, 72, 255))  # shoulders
    d.rectangle([135, 30, 165, 80], fill=(255, 200, 60, 255))                          # foil neck
    d.rectangle([115, 150, 185, 215], fill=(255, 244, 224, 255))                       # label
    im = im.rotate(118, resample=Image.BICUBIC)                                        # the neck points down-left
    im = im.crop(im.getchannel("A").getbbox()).resize((w, h), Image.BOX)
    im.putalpha(im.getchannel("A").point(lambda v: 255 if v >= 110 else 0))
    im = im.crop(im.getchannel("A").getbbox())
    a = im.getchannel("A")
    lip = max(y for y in range(im.height) if a.getpixel((0, y)))
    return s.image(f"igf_bottle{w}x{h}", im), 0, lip


def pour_plan(s, a, b):
    """The drink through a toast verse: poured to 60 %, topped up on the sung 'fill up' before the 'cup' clink.
    -> ([(t0, t1) of each pour], level(t))"""
    fill = next((t for t in times(s, "fill", a, b)), a + (b - a) / 2)
    cup = next((t for t in times(s, "cup", a, b) if t > fill), fill + 0.8)
    p1, p2 = (a + 1.0, fill - 3.0), (fill - 0.6, cup - 0.45)

    def level(t):
        if t < p2[0]:
            return 0.03 + 0.57 * min(1.0, max(0.0, (t - p1[0]) / (p1[1] - p1[0])))
        return 0.6 + 0.4 * min(1.0, (t - p2[0]) / (p2[1] - p2[0]))
    return [p1, p2], level


def pour(s, spans, level, x, lip_y, glass_y, glass_h, size, drink, z=24):
    """The bottle slides in from the right, pours a stream into the glass (top row glass_y) and leaves again."""
    key, _, lip = bottle(s, *size)
    w, h = s.size(key)
    bx, by = x + w / 2 + 0.5, lip_y - lip + h / 2
    out = bx + s.W * 0.5 + w
    for t0, t1 in spans:
        s.pic(key, t0 - 0.4, t0, out, by - 4, to=(bx, by), z=z)
        s.pic(key, t0, t1, bx, by, z=z)
        s.pic(key, t1, t1 + 0.4, bx, by, to=(out, by - 4), z=z)
        n = max(1, round((t1 - t0) / 0.1))
        for k in range(n):
            p, q = t0 + (t1 - t0) * k / n, t0 + (t1 - t0) * (k + 1) / n
            surface = glass_y + glass_h - 1 - round(level(p) * (glass_h - 2))
            length = max(2, min(surface, glass_y + glass_h - 2) - lip_y)
            if k < 2:
                length = max(2, round(length * (k + 1) / 3))                           # the stream falls first

            def draw(dr, im, length=length, k=k):
                for y in range(length):
                    c = WHITE if (y - k * 2) % 7 < 2 else drink
                    dr.line([(1, y), (2, y)], fill=_c(c))
                if k >= 2:                                                             # splash where it lands
                    dr.point((0 if k % 2 else 3, length - 1), fill=_c(WHITE))
            stream = s.drawn(f"igf_stream_{length}_{k % 7}_{k % 2}_{min(k, 2)}_{'%02x%02x%02x' % tuple(drink)}", 4, length, draw)
            sw, sh = s.size(stream)
            s.pic(stream, p, q, x + (0.5 if sw == 4 else 0), lip_y + 1 + sh / 2, z=z - 1)


def disco(s, r=5, phase=0):
    """A mirror ball, d = 2r+1, on a short string; phase turns the tile highlights."""
    d = 2 * r + 1

    def draw(dr, im):
        dr.line([(r, 0), (r, 1)], fill=_c(SILVER))
        for y in range(d):
            for x in range(d):
                if (x - r) ** 2 + (y - r) ** 2 <= r * r + r * 0.6:
                    tile = ((x + phase) // 2 + y // 2) % 3
                    col = ((120, 125, 150), (200, 205, 225), (255, 255, 255))[tile]
                    if (x + 2 * phase + y) % 7 == 0:
                        col = (CYAN, MAGENTA, NEON)[(x + phase) % 3]
                    dr.point((x, y + 2), fill=_c(col))
    return s.drawn(f"igf_disco{r}_{phase % 6}", d, d + 2, draw)


def page(s, w=13, h=13, ring=RED):
    """A tear-off calendar page: a red header with two binder rings, white paper (the day is a word on top)."""
    def draw(dr, im):
        dr.rectangle([0, 2, w - 1, h - 1], fill=_c(CREAM))
        dr.rectangle([0, 2, w - 1, 4], fill=_c(ring))
        for x in (w // 4, w - 1 - w // 4):
            dr.line([(x, 0), (x, 3)], fill=_c(SILVER))
    return s.drawn(f"igf_page{w}x{h}_{'%02x%02x%02x' % ring}", w, h, draw)


def glowstick(s, n=6, col=NEON, angle=0):
    """A glow stick n long at `angle` degrees (0 = flat), a bright core."""
    a = math.radians(angle)
    dx, dy = math.cos(a), math.sin(a)
    w = int(abs(dx) * (n - 1)) + 2
    h = int(abs(dy) * (n - 1)) + 2

    def draw(dr, im):
        x0 = 0 if dx >= 0 else w - 2
        y0 = 0 if dy >= 0 else h - 2
        for i in range(n):
            x, y = round(x0 + dx * i), round(y0 + dy * i)
            dr.point((x, y), fill=_c(WHITE if 0 < i < n - 1 and i % 3 == 1 else col))
    return s.drawn(f"igf_stick{n}_{'%02x%02x%02x' % col}_{angle}", w, h, draw)


def speaker(s, w=9, h=13, pump=0):
    """A party speaker cabinet: two cones; pump=1 draws the woofer pushed out (bigger, a neon ring)."""
    def draw(dr, im):
        dr.rectangle([0, 0, w - 1, h - 1], fill=_c((30, 30, 40)))
        dr.rectangle([0, 0, w - 1, h - 1], outline=_c((70, 70, 90)))
        cx = w // 2
        dr.ellipse([cx - 1, 1, cx + 1, 3], fill=_c(SILVER))
        rr = w // 2 - 1 + pump
        cy = h - 1 - w // 2
        dr.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=_c((60, 60, 80)),
                   outline=_c(NEON if pump else (110, 110, 130)))
        dr.point((cx, cy), fill=_c(WHITE))
    return s.drawn(f"igf_speaker{w}x{h}_{pump}", w, h, draw)


def clock(s, r=10, minutes=0.0, face=CREAM, rim=GOLD):
    """A round wall clock, d = 2r+1: 12 ticks, an hour and a minute hand at `minutes` past midnight-ish (0..720)."""
    d = 2 * r + 1

    def draw(dr, im):
        dr.ellipse([0, 0, d - 1, d - 1], fill=_c(rim))
        dr.ellipse([1, 1, d - 2, d - 2], fill=_c((14, 12, 40)))
        for k in range(12):
            a = math.radians(k * 30 - 90)
            dr.point((round(r + math.cos(a) * (r - 2)), round(r + math.sin(a) * (r - 2))),
                     fill=_c(face if k % 3 else WHITE))
        for length, ang, col in ((r * 0.55, minutes / 720 * 360, GOLD), (r * 0.85, (minutes % 60) * 6, WHITE)):
            a = math.radians(ang - 90)
            dr.line([(r, r), (round(r + math.cos(a) * length), round(r + math.sin(a) * length))], fill=_c(col))
        dr.point((r, r), fill=_c(RED))
    return s.drawn(f"igf_clock{r}_{int(minutes)}", d, d, draw)


def limo(s, glow=MAGENTA):
    """The party limo (side view, 30 x 8): black stretch body, three windows, a neon underglow in `glow`."""
    w, h = 30, 8

    def draw(dr, im):
        body, win = (34, 34, 46), (120, 160, 220)
        dr.rectangle([1, 2, w - 2, 5], fill=_c(body))
        dr.rectangle([6, 0, w - 8, 2], fill=_c(body))
        for x0 in (7, 13, 19):
            dr.rectangle([x0, 1, x0 + 4, 2], fill=_c(win))
        dr.point((w - 1, 3), fill=_c((255, 240, 180)))          # headlight
        dr.point((0, 3), fill=_c(RED))                          # tail light
        dr.line([(2, 4), (w - 3, 4)], fill=_c((80, 80, 100)))
        for cx in (5, w - 7):
            dr.ellipse([cx - 1, 5, cx + 2, 7], fill=_c((10, 10, 10)))
            dr.point((cx, 6), fill=_c(SILVER))
        dr.line([(4, 7), (w - 5, 7)], fill=_c(glow, 200))
    return s.drawn(f"igf_limo_{'%02x%02x%02x' % glow}", w, h, draw)


def bars(s, w, h, heights, cols=(NEON, CYAN, MAGENTA, UV)):
    """An equalizer: one bar per 2 px column, heights 0..1."""
    def draw(dr, im):
        for i, v in enumerate(heights):
            x = i * 2
            if x >= w:
                break
            top = h - max(1, round(v * h))
            for y in range(top, h):
                col = cols[0] if y > h * 0.6 else (cols[1] if y > h * 0.3 else cols[2])
                dr.point((x, y), fill=_c(col))
    return s.drawn(f"igf_eq{w}x{h}_" + "".join("%x" % min(15, int(v * 15)) for v in heights), w, h, draw)


def eq_heights(t, n, salt=0):
    """Pseudo-random equalizer levels for time t (stable per t)."""
    return [0.25 + 0.75 * rnd(round(t * 8) + i * 3.7, salt + i) for i in range(n)]


def xmas_tree(s, w=15, h=24):
    """A little Christmas tree (green cone, red / gold / cyan baubles, gold star on top)."""
    def draw(dr, im):
        cx = w // 2
        for y in range(3, h - 2):
            half = round((y - 2) / (h - 4) * (w / 2 - 0.5))
            dr.line([(cx - half, y), (cx + half, y)], fill=_c((20, 150, 50) if y % 3 else (14, 110, 38)))
        dr.rectangle([cx - 1, h - 2, cx + 1, h - 1], fill=_c((110, 60, 20)))
        for i, (bx, by) in enumerate(((cx - 2, 8), (cx + 2, 11), (cx - 4, 15), (cx + 3, 17), (cx, 19), (cx - 5, 20))):
            if by < h - 2:
                dr.point((bx, by), fill=_c((RED, GOLD, CYAN, MAGENTA)[i % 4]))
        dr.polygon([(cx, 0), (cx + 2, 2), (cx, 4), (cx - 2, 2)], fill=_c(GOLD))
    return s.drawn(f"igf_xtree{w}x{h}", w, h, draw)


def dancer(s, pose, glow=NEON, shirt=MAGENTA, mirror=False, female=False, sy=1.0):
    """A shuffle dancer (xlights_mcp.sprites.dancers, 13x17) in glow-stick colours for the blacklight room: the
    white bones become `glow`, the joints a darker glow, black is transparent; mirror flips the pose."""
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "src"))
    from xlights_mcp.sprites import dancers as dz
    p = dz.POSES[pose].mirrored() if mirror else dz.POSES[pose]
    im = dz.draw_dancer(p, shirt, figure="female" if female else "male",
                        hair=(255, 60, 170) if female else None).convert("RGBA")
    px = im.load()
    for y in range(im.height):
        for x in range(im.width):
            c = px[x, y][:3]
            if c == (0, 0, 0):
                px[x, y] = (0, 0, 0, 0)
            elif c == dz.BONE:
                px[x, y] = _c(glow)
            elif c == dz.JOINT:
                px[x, y] = _c(tuple(v * 2 // 3 for v in glow))
    if sy != 1.0:     # taller for a mega tree (its pixels are further apart across than down)
        im = im.resize((im.width, round(im.height * sy)), 0)
    name = (f"igf_dz_{pose}_{'m' if mirror else ''}{'f' if female else ''}_{'%02x%02x%02x' % glow}_"
            f"{'%02x%02x%02x' % shirt}_{round(sy * 10)}")
    key = s._key(name)
    if key not in s.images:
        s.image(name, im)
    return key


def dance(s, a, b, xs, y, routine="shuffle", outfits=((NEON, MAGENTA),), sy=1.0, z=26, swap_bars=4, female=None,
          offset=0):
    """Dancers at xs (centre x each) with their feet on row y, one pose per beat from a, a routine from
    xlights_mcp.sprites.dancers (shuffle / party / floss / robot ...). Every other dancer is mirrored and the other
    figure (female / male); outfits change every swap_bars bars."""
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "src"))
    from xlights_mcp.sprites import dancers as dz
    c = s.cues
    beats = [a] + c.beats_in(a + 0.1, b - 0.1) + [b]
    seq = dz.timeline(routine, len(beats) + offset)[offset:]      # offset: start later in the routine
    h = 17 * sy
    for i, x in enumerate(xs):
        for k, (u, v) in enumerate(zip(beats, beats[1:])):
            glow, shirt = outfits[(i + k // (4 * swap_bars)) % len(outfits)]
            s.pic(dancer(s, seq[k], glow, shirt, mirror=i % 2 == 1,
                          female=(i % 2 == 0) if female is None else female, sy=sy), u, v, x, y - h / 2,
                  fade_in=0.25 if k == 0 else 0, fade_out=0.25 if v == b else 0, z=z)

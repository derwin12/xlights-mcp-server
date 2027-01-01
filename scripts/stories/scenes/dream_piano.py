"""The piano intro of 'Dream On' (v6, user 2026-12-23: "the intro is actually a piano", with the band's 2016 live film as
the staging idea): the singer behind a white grand piano in magenta light, his scarf stand waiting beside him. The keys that
go down are the ones on the record (SongWork/Aerosmith-Dream-On/piano.json, stem_notes.py)."""

import json
from pathlib import Path

import dream_common as C
from dream_band import SCARF, SILVER, _outline, _Pen, act, art_note, leave, member, member_im, put, sung
from dream_common import AQUA, FUCH, HOT, SUN

_F = Path("F:/ShowFolderAI/SongWork/Aerosmith-Dream-On/piano.json")
NOTES = [tuple(n) for n in json.loads(_F.read_text())] if _F.exists() else []
WHITE_PC = (0, 2, 4, 5, 7, 9, 11)
IVORY, GAP, EBONY = (236, 232, 244), (70, 50, 120), (62, 34, 120)
LOW, HIGH = 53, 79                                                   # F3 .. G5 = 16 white keys


def whites(lo, hi):
    return [m for m in range(lo, hi + 1) if m % 12 in WHITE_PC]


def fold(m, lo=LOW, hi=HIGH):
    while m > hi:
        m -= 12
    while m < lo:
        m += 12
    return m


def played(a, b):
    """(start, end, midi) of the notes in a..b, each held until the next one."""
    ns = [n for n in NOTES if a <= n[0] < b]
    return [(t, ns[k + 1][0] if k + 1 < len(ns) else b, m) for k, (t, m) in enumerate(ns)]


def tone(m):
    return AQUA if m % 12 == 0 and m <= 60 else (FUCH, SUN, HOT, C.ACID)[m % 4]      # the pedal C is always aqua


def keys_im(w, h, down, lo=LOW, hi=HIGH, vertical=False, dim=1.0):
    """A keyboard w x h, one key down. vertical = standing up, low notes at the bottom (trees, columns)."""
    L, D = (h, w) if vertical else (w, h)                            # along the keys, depth of the keys
    p = _Pen(L, D)
    ws = whites(lo, hi)
    x = lambda k: round(k * L / len(ws))                             # noqa: E731
    sc = lambda c: tuple(int(v * dim) for v in c)                    # noqa: E731
    p.r(0, 0, L, D, sc(GAP))
    for k, m in enumerate(ws):
        p.r(x(k), 0, x(k + 1) - 2, D - 1 if m == down else D - 2, tone(m) if m == down else sc(IVORY))
    for k, m in enumerate(ws):
        if m + 1 <= hi and (m + 1) % 12 not in WHITE_PC:
            half = 1 if L / len(ws) >= 4 else 0
            p.r(x(k + 1) - 1 - half, 0, x(k + 1) - 1 + half + (half == 0), round(D * 0.58) - (m + 1 != down), tone(m + 1) if m + 1 == down else sc(EBONY))
    return p.im.rotate(90, expand=True) if vertical else p.im


def keyboard(s, a, b, w, h, x, y, lo=LOW, hi=HIGH, vertical=False, z=10, dim=1.0, fade=0.0):
    ev = [(a, None, None)] if not NOTES else []
    ns = [(p, q, m) for p, q, m in played(a, b)]
    if ns and ns[0][0] > a + 0.05:
        ev.append((a, ns[0][0], None))
    ev += ns
    for k, (p, q, m) in enumerate(ev):
        m = None if m is None else fold(m)
        m = m if m is not None and lo <= m <= hi else None
        im = keys_im(w, h, m, lo, hi, vertical, dim)
        key = put(s, im, f"keys{'v' if vertical else 'h'}{lo}_{m}_{round(dim * 100)}")
        s.pic(key, p, q or b, x, y, z=z, fade_in=fade if fade and k == 0 else 0, fade_out=fade if fade and k == len(ev) - 1 else 0)


def rising(s, a, b, x0, x1, y0, y1, dur=1.6, z=24, low=False):
    """Every melody note (not the pedal C) floats up as a music note, at the place of its key."""
    for t, _, m in played(a, b - 0.6):
        if low or not (m % 12 == 0 and m <= 60):
            f = (fold(m) - LOW) / (HIGH - LOW)
            x = x0 + (x1 - x0) * f
            s.pic(art_note(s, tone(m)), t, min(b, t + dur), x, y0, to=(x + 2, y1), fade_out=0.5, z=z)


def big_note(s, col):
    p = _Pen(10, 16)
    p.r(5, 0, 6, 12, col)
    p.r(6, 0, 9, 3, col)
    p.r(1, 10, 6, 14, col)
    return put(s, _outline(p.im), f"bignt{col[0]}-{col[1]}-{col[2]}")


def grand(s):
    """The white grand from the audience side, 58x23: keyboard end on the left, magenta light along the lid."""
    def draw():
        p = _Pen(60, 24)
        body, dark = (240, 238, 250), (178, 160, 214)
        p.r(6, 1, 59, 13, body)
        p.r(3, 6, 12, 13, body)
        p.r(1, 9, 6, 13, body)
        p.r(6, 1, 59, 2, FUCH)
        p.r(30, 4, 59, 13, dark)                                      # the light falls off to the right
        p.d.polygon([(26, 4), (32, 4), (28, 13), (22, 13)], fill=(255, 214, 255, 255))
        p.r(6, 13, 59, 13, (150, 120, 200))
        for x0 in (9, 50):
            p.r(x0, 14, x0 + 2, 22, dark)
            p.r(x0 - 1, 22, x0 + 3, 22, (255, 176, 40))
        p.r(30, 14, 31, 20, dark)                                     # pedals
        p.r(28, 21, 33, 21, (255, 176, 40))
        return _outline(p.im)
    return put(s, draw(), "grand")


def scarf_stand(s, h=34):
    """The empty microphone stand hung with scarves, waiting for him."""
    p = _Pen(11, h)
    p.r(5, 2, 5, h - 2, SILVER)
    p.r(4, 0, 6, 2, (200, 200, 230))
    for k, col in enumerate(SCARF):
        for y in range(4 + k, h - 6 + k * 2):
            x = 3 + k * 2 + (y // 4 + k) % 2
            p.r(x, y, x + (k == 1), y, col)
    return put(s, _outline(p.im), f"scarfstand{h}")


def at_piano(s, a, b, x=18, top=1, f=1.0, z=16, fade=0.0):
    """Head and shoulders behind the piano: he leans into every other note, and looks up now and then."""
    ev = played(a, b)
    if not ev:
        return
    ev = [(a, ev[0][0], 60)] * (ev[0][0] > a + 0.05) + ev
    for k, (p, q, m) in enumerate(ev):
        im = member_im("singer", "sing", None, sung(s, (p + q) / 2)).crop((4, 0, 32, 24))
        pen = im.load()
        for yy in range(13, 24):                                      # no microphone or scarves in front of him here
            for xx in range(9, 16):
                if yy > 13:
                    pen[xx, yy] = (214, 216, 232, 255) if xx not in (9, 15) else (84, 62, 120, 255)
        key = put(s, im, f"atpiano{sung(s, (p + q) / 2)}", f)
        look_up = k % 16 >= 13
        s.pic(key, p, q, x + (0 if look_up else (k % 2) * f), top + s.size(key)[1] / 2 + (0 if look_up else 1 + k % 2) * f, z=z,
              fade_in=fade if fade and k == 0 else 0)


def door(s, a, b):
    """Garage Right: the whole picture. The lead guitarist walks on when the second part starts (0:24)."""
    W, H = s.W, s.H
    C.trip(s, 0.3, 12.4, "wave", "hot", 0.22, 1, fade=1.2)
    C.trip(s, 12.4, 24.1, "flower", "calm", 0.36, 1)
    C.trip(s, 24.1, b, "tunnel", "hot", 0.36, 1)
    s.pic(scarf_stand(s), 0.6, b, 42, 18, fade_in=1.0, z=12)
    at_piano(s, 0.6, b, 19, 1, fade=1.0)
    s.pic(grand(s), 0.6, b, 34, H - 12, fade_in=1.0, z=18)
    rising(s, 2.0, b, 30, W - 6, H - 24, 2)
    g = member(s, "lead", "dn")
    y0 = H - s.size(g)[1] / 2
    s.pic(g, 24.1, 25.8, W + 16, y0, to=(54, y0), z=26)
    act(s, 25.8, b, "lead", 54, z=26)


def smoke(s, t, x, h, dur=1.1, z=11):
    """A jet of stage smoke: shoots up, spreads, fades."""
    for k in range(5):
        f = (0.35, 0.7, 1.0, 1.0, 1.0)[k]
        w, hh = 5 + 2 * k, max(3, round(h * f))
        p = _Pen(w, hh)
        for y in range(hh):
            half = 1 + (w / 2 - 1) * (1 - y / hh) ** 0.8
            wob = (0, 1, 0, -1)[(y // 2 + k) % 4]
            c = (226, 240, 255) if (y // 3 + k) % 3 else (200, 224, 255)
            p.r(round(w / 2 - half) + wob, y, round(w / 2 + half) - 1 + wob, y, c)
        s.pic(put(s, p.im, f"smoke{k}_{h}"), t + dur * k / 5, t + dur * (k + 1) / 5, x, s.H - hh / 2 - (3 * k if k > 2 else 0), z=z,
              fade_out=dur / 5 if k == 4 else 0)


def on_piano(s, a, hit, b):
    """The finale (the band's Hollywood Bowl show): he stands ON the piano with his scarf stand, the lead guitarist beside
    him, smoke jets on the beats a..hit; then the last chord hit..b, alone up there."""
    from dream_band import ROCK, steps
    W, H = s.W, s.H
    s.pic(grand(s), a, b, 31, H - 1, z=18, fade_out=1.5)
    st = steps(s.cues, a, hit, 1)
    for k, (p, q) in enumerate(st):
        s.pic(member(s, "singer", ("arms", "lunge", "arms", "point")[k % 4], None, 1.0, 2, (-2, 2)[k % 2]), p, q, 20, 16, z=20)
        for x in ((38, 62), (46, 4))[k % 2]:
            smoke(s, p, x, 34)
    act(s, a, hit, "lead", 54, ROCK, (None, None, 0, None), every=2, z=26)
    leave(s, "lead", 54, hit, 3.4, "wind", z=26)
    s.pic(member(s, "singer", "arms", None, 1.0, 2, 1), hit, hit + 2.2, 20, 16, z=20)
    for x in (4, 38, 47, 60):
        smoke(s, hit, x, 40, 1.8)
    s.pic(member(s, "singer", "sing", None, 1.0, 0, -1), hit + 2.2, b, 20, 16, z=20, fade_out=1.5)


def close(s, a, b):
    """Garage Left: the keyboard as the player sees it. The left hand keeps the pedal C, the right hand plays the melody."""
    W, H = s.W, s.H
    s.wash(a, b, (40, 0, 60), z=0, fade_in=1.0)
    keyboard(s, a, b, W, 15, W / 2, H - 13.5, z=6, dim=0.8, fade=1.0)
    ws = whites(LOW, HIGH)

    def hand(down, left):
        p = _Pen(13, 13)
        skin, dk = (250, 190, 158), (222, 146, 112)
        p.r(2, 10, 10, 12, (214, 216, 232))                           # white cuff, coming in from below
        p.r(2, 5, 10, 9, skin)
        p.r(10, 6, 11, 8, dk)                                         # thumb
        for i, xx in enumerate((2, 4, 6, 8)):
            p.r(xx, 2 - (down and i == 2), xx, 5, skin)
        return put(s, _outline(p.im), f"hand{int(down)}", flip=not left)

    def place(m):
        k = max(i for i, v in enumerate(ws) if v <= m)
        return (k + 0.5 + 0.5 * (m not in ws)) * W / len(ws)
    ev = played(a, b)
    xl, xr = place(60), place(68)
    for t, q, m in ev:
        left = m % 12 == 0 and m <= 60
        f = fold(m)
        if not left:
            xr = max(place(f), xl + 11)
        for lh, x, y in ((True, xl, H - 6 + (not left)), (False, xr, H - 6 + left)):
            s.pic(hand(lh == left, lh), t, q, x, y, z=12 + (not lh))
    rising(s, a, b, 2, W - 3, H - 20, -5, dur=1.1, z=8)


def halves(sl, sr, a, b):
    """The mini matrices are one keyboard: low half on the left, high half on the right."""
    for st, lo, hi in ((sl, LOW, 65), (sr, 67, HIGH)):
        st.wash(a, b, (40, 0, 60), z=0, fade_in=1.0)
        keyboard(st, a, b, st.W, st.H - 2, st.W / 2, st.H / 2, lo, hi, z=6, dim=0.65, fade=1.0)


def solo_close(s, a, b):
    """Matrix 1L: him close up over the keys."""
    W, H = s.W, s.H
    C.trip(s, a, b, "tunnel", "hot", 0.3, 1, z=2, fade=0.5)
    at_piano(s, a, b, W / 2, -1, 1.5, z=12, fade=0.5)
    keyboard(s, a, b, W, 8, W / 2, H - 4, z=16, fade=0.5)

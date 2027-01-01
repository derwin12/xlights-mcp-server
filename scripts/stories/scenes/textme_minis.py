"""Straight No Chaser feat. Kristen Bell 'Text Me Merry Christmas' - Matrix-mini-left + Matrix-mini-right (one stage).

    python matrix_scenes.py stories/scenes/textme_minis.py SEQ --model "Matrix-mini-left,Matrix-mini-right" --out SEQ

Her (platinum hair, red plaid) in the left window, him (black suit, red tie) in the right - far apart, the wall between
them is the distance the messages cross. A new scene per song part:
  verse 1     her candlelit room / his room under gold records; she holds the phone, a battery charges on his side
  hook 1      her lines: blue bubbles fly from her window to his, a heart on each 'merry'
  hook 2      his reply: green bubbles fly back, TEXT / ME pop
  verse 2     choosing the right picture: stars, gifts, hearts and a tree fly both ways on the beats
  together    both sway with their phones, notes float up
  the break   one bubble per spoken line from the speaker's window to the other's, typing dots first
  bridge      envelopes and old mail drift across, the phones ring on the bars
  last hook   mistletoe over her, a heart sent on every 'love' / 'kiss', red / green twinkle
  finale      he walks across the wall into her window; a big heart over them both
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from textme_common import (DEEP, GOLD, GREEN, NIGHT, RED, ROOM_BOT, ROOM_TOP, WHITE, WIN_BOT, WIN_TOP,  # noqa: E402
                           art, choruses, sky, times, walker)

PREFIX = "textme_minis"
L, R = "Matrix-mini-left", "Matrix-mini-right"
BREAK = (82.6, 99.7)
CUES = Path("F:/ShowFolderAI/SongWork/Straight-No-Chaser-Text-Me-Merry-Christmas/cues.json")


def voice_at(cues, t):
    v = "all"
    for t0, who in cues:
        if t >= t0:
            v = who
    return v


def build(s):
    c = s.cues
    end = c.duration - 0.2
    lx, ly = s.center(L)
    rx, ry = s.center(R)
    sl, sr = s.on(L), s.on(R)
    ch = choruses(s)
    cues = json.loads(CUES.read_text()) if CUES.exists() else [[0, "all"]]
    girl, guy = art(s, "girl"), art(s, "guy")
    gh = s.size(girl)[1]

    def rooms(a, b, key, top_l=ROOM_TOP, bot_l=ROOM_BOT, top_r=(30, 26, 40), bot_r=(90, 80, 100)):
        sl.pic(sky(sl, key + "L", top_l, bot_l), a, b, sl.W / 2, sl.H / 2, fade_in=0.6, fade_out=0.4, z=1)
        sr.pic(sky(sr, key + "R", top_r, bot_r), a, b, sr.W / 2, sr.H / 2, fade_in=0.6, fade_out=0.4, z=1)

    def couple(a, b, hop=True, her=True, him=True):
        hits = c.beats_in(a + 0.3, b - 0.2)
        if her:
            sl.show(girl, a, b, sl.W / 2 - 3, sl.H - gh / 2, enter="fade", enter_s=0.3, exit="fade", exit_s=0.2,
                    hits=hits[::2] if hop else [], amp=1, z=20)
        if him:
            sr.show(guy, a, b, sr.W / 2 + 3, sr.H - gh / 2, enter="fade", enter_s=0.3, exit="fade", exit_s=0.2,
                    hits=hits[1::2] if hop else [], amp=1, z=20)

    def across(key, t, x0, x1, dur=1.2, lift=6, y=None, z=25):
        y = ly - 5 if y is None else y
        s.glide(key, [(t, x0, y), (t + dur / 2, (x0 + x1) / 2, y - lift), (t + dur, x1, y)], z=z)

    def word(st, text, t, t1, col, yy=4):
        st.show(s.word(text, col, font=5, shade=DEEP), t, t1, st.W / 2, yy, enter="pop", enter_s=0.1,
                exit="fade", exit_s=0.15, z=30)

    def phrase_starts(a, b, gap=1.2):
        out = []
        for w, t, _ in c.words:
            if a <= t < b and (not out or t - out[-1] > gap):
                out.append(t)
        return out

    def frames(a, b):          # gold records on his wall, the snowy window on hers
        win = sky(sl, "tm_mwin", WIN_TOP, WIN_BOT, 7, 8)
        sl.pic(win, a, b, sl.W - 5, 6, fade_in=0.6, fade_out=0.4, z=3)
        rec = s.drawn("tm_record", 5, 5, lambda d, im: (d.ellipse([0, 0, 4, 4], fill=(255, 200, 40, 255)),
                                                        d.point((2, 2), fill=(40, 30, 10, 255))))
        for x in (4, 10):
            sr.pic(rec, a, b, x, 5, fade_in=0.6, fade_out=0.4, z=3)

    # verse 1: the rooms, her phone, his battery charging
    a, b = 0.6, ch[0]["a"]
    rooms(a, b, "tm_mv1")
    frames(a, b)
    couple(a, b, hop=False)
    sl.show(art(s, "phone"), a + 2, b, sl.W - 5, sl.H - 7, enter="bottom", exit="fade", exit_s=0.3, z=22)
    t_charge = (times(s, "charge", a, b) or [b - 4])[0]
    sr.show(art(s, "bars"), t_charge, b, sr.W - 5, 13, enter="pop", exit="fade", exit_s=0.3, z=22)

    # hooks 1 + 2: her lines blue to him, then his replies green back
    for i, h in enumerate(ch[:2]):
        a, b = h["a"], h["z"]
        rooms(a, b, f"tm_mh{i}", top_l=(40, 0, 10), bot_l=(120, 10, 30), top_r=(0, 30, 10), bot_r=(10, 100, 40))
        couple(a, b)
        her = i == 0
        for t in phrase_starts(a, b):
            if her:
                across(art(s, "bub_l"), t, lx + 2, rx - 2)
            else:
                across(art(s, "bub_r"), t, rx - 2, lx + 2)
        for t in h["merry"]:
            across(art(s, "heart"), t + 0.3, lx + 4 if her else rx - 4, rx - 4 if her else lx + 4, dur=1.0,
                   lift=3, y=ly - 9)
        for t in h["text"]:
            word(sl if her else sr, "TEXT", t, t + 0.8, WHITE)

    # verse 2 (after hook 2): the right picture - icons fly both ways on the bars
    a, b = ch[1]["z"], 69.0
    rooms(a, b, "tm_mv2")
    frames(a, b)
    couple(a, b, hop=False)
    icons = ["star", "box", "heart", "xtree", "box_g", "flake"]
    for k, t in enumerate(c.bars_in(a + 0.5, b - 1.5)):
        x0, x1 = (rx - 3, lx + 3) if k % 2 == 0 else (lx + 3, rx - 3)
        across(art(s, icons[k % len(icons)]), t, x0, x1, dur=1.3, lift=5)
    for t in times(s, "lol", a, b):
        word(sl, "LOL", t, t + 1.0, GOLD)

    # together: both sway, notes float up
    a, b = 69.0, BREAK[0]
    rooms(a, b, "tm_mtog", top_l=(20, 10, 40), bot_l=(90, 40, 90), top_r=(20, 10, 40), bot_r=(90, 40, 90))
    couple(a, b)
    for k, t in enumerate(c.bars_in(a, b - 1)):
        st = (sl, sr)[k % 2]
        st.glide(art(s, "note"), [(t, st.W / 2 + (5 if k % 4 < 2 else -5), st.H - 6), (t + 2.0, st.W / 2, -4)], z=24)

    # the break: a bubble per spoken line from the speaker's side
    a, b = BREAK
    rooms(a, b, "tm_mbrk", top_l=NIGHT, bot_l=(20, 30, 80), top_r=NIGHT, bot_r=(20, 30, 80))
    couple(a, b, hop=False)
    for t in phrase_starts(a, b, gap=0.9):
        her = voice_at(cues, t) == "female"
        across(art(s, "bub_l" if her else "bub_r"), t, lx + 2 if her else rx - 2, rx - 2 if her else lx + 2,
               dur=1.0, lift=4)
    for t in times(s, "love", a, b):
        s.ring(t, (lx + rx) / 2, ly - 4, RED, r=14, width=1, dur=0.5)

    # bridge: old mail drifts across, phones ring on the bars
    a, b = BREAK[1], ch[2]["a"]
    rooms(a, b, "tm_mbr")
    frames(a, b)
    couple(a, b, hop=False)
    for k, t in enumerate(c.bars_in(a + 0.3, b - 1.5)):
        x0, x1 = (lx + 2, rx - 2) if k % 2 == 0 else (rx - 2, lx + 2)
        across(art(s, "envelope"), t, x0, x1, dur=1.4, lift=3, y=ly - 8)
        st = (sr, sl)[k % 2]
        st.show(art(s, "phone_msg"), t, t + 1.0, st.W / 2 + (6 if st is sl else -6), st.H - 7, enter="pop",
                enter_s=0.1, exit="fade", exit_s=0.2, hits=[t + 0.25, t + 0.5], amp=1, z=22)

    # last hook: mistletoe over her, hearts on love / kiss
    h = ch[2]
    a, b = h["a"], h["z"]
    rooms(a, b, "tm_mh2", top_l=(40, 0, 10), bot_l=(120, 10, 30), top_r=(0, 30, 10), bot_r=(10, 100, 40))
    couple(a, b)
    t_m = (times(s, "mistletoe", a, b) or [a + 6])[0]
    sl.show(art(s, "mistletoe"), t_m, b, sl.W / 2 - 3, 3, enter="top", exit="fade", exit_s=0.3, z=24)
    t_self = (times(s, "selfie", a, b) or [a + 4])[0]
    sr.wash(t_self, t_self + 0.25, WHITE, z=26, fade_out=0.2)
    for k, t in enumerate(times(s, "love", a, b) + times(s, "kiss", a, b) + times(s, "hug", a, b)):
        across(art(s, "heart"), t, rx - 4, lx + 4, dur=1.0, lift=4, y=ly - 9)
    for st in (sl, sr):
        st.twinkle(a, b, (RED, GREEN, GOLD), count=4, z=2)

    # finale: he walks across the wall to her window, a big heart over them both
    h = ch[3]
    a = h["a"]
    rooms(a, end, "tm_mfin", top_l=(30, 0, 20), bot_l=(110, 20, 40), top_r=(30, 0, 20), bot_r=(110, 20, 40))
    couple(a, end, him=False, hop=False)
    walk_end = a + 6.0
    sr.pic(guy, a, a + 1.0, sr.W / 2 + 3, sr.H - gh / 2, z=20)
    walker(s, [guy, art(s, "guy", flip=True)], a + 1.0, walk_end, (rx + 3, ly + 12 - gh / 2 + 0.5),
           (lx + 5, ly + 12 - gh / 2 + 0.5), z=20)
    sl.show(guy, walk_end, end, sl.W / 2 + 5, sl.H - gh / 2, enter=None, exit="fade", exit_s=1.0, z=21)
    sl.show(art(s, "heart", 2), walk_end + 0.3, end, sl.W / 2 + 1, 5, enter="pop", exit="fade", exit_s=1.0,
            hits=c.bars_in(walk_end + 1, end), amp=1, z=28)
    for k, t in enumerate(h["merry"]):
        word(sr, "MERRY", t, t + 1.2, (RED, GOLD, GREEN)[k % 3], yy=8)
    for st in (sl, sr):
        st.twinkle(a, end, (RED, GREEN, GOLD, WHITE), count=5, z=2)
        st.wash(0, end, NIGHT, z=0, fade_in=2, fade_out=2)
    s.windows = [(0.0, end)]

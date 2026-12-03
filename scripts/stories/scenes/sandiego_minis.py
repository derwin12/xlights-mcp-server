"""Jason Mraz 'Snow in San Diego' - Matrix-mini-left + Matrix-mini-right (25x24 each, one stage): the couple.

    python matrix_scenes.py stories/scenes/sandiego_minis.py SEQ --model "Matrix-mini-left,Matrix-mini-right" --out SEQ

Him (tweed cap, green shirt) in the left window, her (red dress) in the right, the wall between them the gap things
fly across. A new scene per song part:
  stanza 1     sunny beach behind both: a beach ball tossed back and forth over the wall on the bars; a heart crosses
               on each 'love'
  hook 1       snow starts: SNOW pops on her side, SAN DIEGO answered on his; they hop on the beats
  bridge       winter night: a snowball fight across the wall; the lights between them go dark on 'dark'
  hook 2       sides swap: he gets SNOW, she gets the numbers; flurries
  instrumental sunset, both sway; gulls cross
  hook 3       both in Santa hats, ACAPULCO bounces across, hearts, red / green twinkle
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from sandiego_common import (DAY_BOT, DAY_TOP, DEEP, DUSK_BOT, DUSK_TOP, GOLD, GREEN, ICE, NIGHT, RED,  # noqa: E402
                             SNOW_BOT, SNOW_TOP, WHITE, art, beach, choruses, sky, snowfall, times)

PREFIX = "sandiego_minis"
L, R = "Matrix-mini-left", "Matrix-mini-right"


def build(s):
    c = s.cues
    end = c.duration - 0.2
    lx, ly = s.center(L)
    rx, ry = s.center(R)
    sl, sr = s.on(L), s.on(R)
    ch = choruses(s)
    beats = c.beats_in(0.5, end)

    def backdrop(a, b, top, bot, key, snowy=False):
        for st in (sl, sr):
            st.pic(sky(st, key, top, bot), a, b, st.W / 2, st.H / 2, fade_in=0.6, fade_out=0.4, z=1)
            st.pic(beach(st, st.W, 6, sea_rows=2, snowy=snowy), a, b, st.W / 2, st.H - 3, fade_in=0.6, fade_out=0.4, z=3)

    def couple(a, b, hats=False, hop=True):
        hits = [t for t in beats if a < t < b]
        sl.show(art(s, "guy"), a, b, sl.W / 2, sl.H - 9, enter="fade", enter_s=0.3, exit="fade", exit_s=0.2,
                hits=hits[::2] if hop else [], amp=1, z=20)
        sr.show(art(s, "girl"), a, b, sr.W / 2, sr.H - 9, enter="fade", enter_s=0.3, exit="fade", exit_s=0.2,
                hits=hits[1::2] if hop else [], amp=1, z=20)
        if hats:
            sl.show(art(s, "santa"), a + 0.3, b, sl.W / 2 + 1, sl.H - 18, enter="top", exit="fade", exit_s=0.3, z=22)
            sr.show(art(s, "santa"), a + 0.3, b, sr.W / 2 + 1, sr.H - 18, enter="top", exit="fade", exit_s=0.3, z=22)

    def across(key, t, x0, x1, dur=1.2, lift=8, y=None, z=25):
        y = ly - 4 if y is None else y
        s.glide(key, [(t, x0, y), (t + dur / 2, (x0 + x1) / 2, y - lift), (t + dur, x1, y)], z=z)

    def word(st, text, t, t1, col, yy=4, font=6):
        st.show(s.word(text, col, font=font, shade=DEEP), t, t1, st.W / 2, yy, enter="pop", enter_s=0.1,
                exit="fade", exit_s=0.15, z=30)

    # stanza 1: the beach ball, hearts on 'love'
    a, b = 0.6, ch[0]["a"]
    backdrop(a, b, DAY_TOP, DAY_BOT, "sd_msky")
    couple(a, b)
    for k, t in enumerate(c.bars_in(a + 3, b - 1.5)[::2]):
        x0, x1 = (lx + 5, rx - 5) if k % 2 == 0 else (rx - 5, lx + 5)
        across(art(s, "ball"), t, x0, x1, dur=1.4, lift=10)
    for t in times(s, "love", a, b):
        across(art(s, "heart"), t, lx + 4, rx - 4, dur=1.0, lift=4, y=ly - 8)
    # the hooks
    for i, h in enumerate(ch):
        a, b = h["a"], h["z"]
        snowy = i > 0
        backdrop(a, b, *((SNOW_TOP, SNOW_BOT) if i < 2 else (DUSK_TOP, DUSK_BOT)), f"sd_mhook{i}", snowy=snowy)
        couple(a, b, hats=(i == len(ch) - 1))
        snowfall(sl, a, b, 0, sl.W, n=5, bottom=sl.H - 6, seed=80 + i)
        snowfall(sr, a, b, 0, sr.W, n=5, bottom=sr.H - 6, seed=90 + i)
        snow_st, diego_st = (sr, sl) if i != 1 else (sl, sr)
        for t in h["snow"]:
            word(snow_st, "SNOW", t, t + 0.9, (WHITE, ICE, GOLD)[i])
        if i < len(ch) - 1:
            for t in h["diego"]:
                word(diego_st, "DIEGO", t, t + 0.9, (GOLD, RED, GREEN)[i], yy=11)
        else:
            for k, t in enumerate(h["diego"]):
                across(s.word("ACAPULCO", (GOLD, RED, GREEN, WHITE)[k % 4], font=5, shade=DEEP), t,
                       (lx, rx)[k % 2], (rx, lx)[k % 2], dur=1.4, lift=6, y=ly - 7)
            for t in times(s, "love", a, b):
                across(art(s, "heart"), t, lx + 4, rx - 4, dur=1.0, lift=4, y=ly - 9)
        if i == 1:
            t6 = (times(s, "six", a, b) or [a + 5])[0]
            t7 = (times(s, "seven", a, b) or [t6 + 2])[0]
            word(diego_st, "619", t6, t7, GOLD, yy=11)
            word(diego_st, "760", t7, t7 + 2.0, ICE, yy=11)
    # the bridge (between hooks 1 and 2): snowball fight, the lights go dark
    if len(ch) > 1:
        a, b = ch[0]["z"], ch[1]["a"]
        backdrop(a, b, NIGHT, (30, 40, 90), "sd_mnight", snowy=True)
        couple(a, b, hop=False)
        t_dark = (times(s, "dark", a, b) or [b - 6])[0]
        for k, t in enumerate(c.beats_in(a + 2, t_dark - 1)[::3]):
            x0, x1 = (lx + 4, rx - 4) if k % 2 == 0 else (rx - 4, lx + 4)
            across(art(s, "snowball"), t, x0, x1, dur=0.8, lift=5)
        cols = (RED, GREEN, GOLD, (40, 120, 255))
        for st in (sl, sr):
            for j in range(5):
                x = 2 + j * (st.W - 4) / 4
                st.pic(s.drawn(f"sd_mbulb{j % 4}", 2, 2, lambda d, im, q=j % 4: d.rectangle([0, 0, 1, 1], fill=cols[q] + (255,))),
                       a + 1, t_dark, x, 1, fade_in=0.5, z=24)
        s.ring(t_dark, (lx + rx) / 2, ly, WHITE, r=30, width=1, dur=0.5)
    # the instrumental before the last hook: sunset sway, gulls
    if len(ch) > 2:
        a, b = ch[1]["z"], ch[2]["a"]
        backdrop(a, b, DUSK_TOP, DUSK_BOT, "sd_mdusk")
        couple(a, b)
        for t in c.bars_in(a + 2, b - 4)[::4]:
            s.glide(art(s, "seagull"), [(t, lx - 16, ly - 8), (t + 3.5, rx + 16, ly - 9)], z=26)
    # outro after the last hook
    h = ch[-1]
    if end - h["z"] > 1:
        backdrop(h["z"], end, NIGHT, (30, 10, 40), "sd_mend", snowy=True)
        couple(h["z"], end, hats=True, hop=False)
        sl.show(art(s, "heart", 2), h["z"] + 0.5, end, sl.W / 2, 5, enter="pop", exit="fade", exit_s=1.0, z=28)
        sr.show(art(s, "heart", 2), h["z"] + 0.8, end, sr.W / 2, 5, enter="pop", exit="fade", exit_s=1.0, z=28)
    for st in (sl, sr):
        st.twinkle(h["a"], end, (RED, GREEN, GOLD), count=4, z=2)
        st.wash(0, end, NIGHT, z=0, fade_in=2, fade_out=2)
    s.windows = [(0.0, end)]

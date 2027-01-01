"""The Beat Farmers 'Happy Boy' - Matrix-mini-left + Matrix-mini-right (25x24 each, one stage): the band on the tracks.

    python matrix_scenes.py stories/scenes/happy_minis.py SEQ --model "Matrix-mini-left,Matrix-mini-right" --out SEQ

The singer with his red guitar in the left window, the drummer's bass drum in the right (the video's band on the
railroad tracks); the wall between is the gap things fly across. A new scene per song part:
  verse 1    the guitar man strums (hops on the beats), the drum thumps on beats 2 / 4; notes fly across the wall on
             each 'hubba' fill
  choruses   call and response: HAPPY BOY pops on the left on the lead line, the backing echo answers on the right;
             chorus 2 swaps sides; the last chorus has both in Santa hats
  verse 2    Spot sits in the right window; on 'car' a car crosses both windows, angel Spot floats up the right
  the break  both play; a little train runs across the bottoms of both windows, the drum flashes per bar
  verse 3    the calendar on the left flips per beat, a present opens on the right, HA HA crosses the wall
  outro      RA / PA ping-pong, red / green twinkle
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from happy_common import (BREAK, DEEP, GOLD, GREEN, NIGHT, RED, SKY, SP_ORANGE, WHITE, art, calendar,  # noqa: E402
                          choruses, hubbas, times)

PREFIX = "happy_minis"
L, R = "Matrix-mini-left", "Matrix-mini-right"


def build(s):
    c = s.cues
    end = c.duration - 0.2
    lx, ly = s.center(L)
    rx, ry = s.center(R)
    y = ly + 3
    ch = choruses(s)
    for m in (L, R):
        s.on(m).wash(0, end, NIGHT, z=0, fade_in=2, fade_out=2)
    t_car = (times(s, "car") or [30.1])[0]
    beats = c.beats_in(0.5, end)

    def band(a, b, hats=False):
        s.show(art(s, "cowboy"), a, b, lx - 3, y, enter="fade", enter_s=0.3, exit="fade", exit_s=0.2,
               hits=[t for t in beats if a < t < b][::2], amp=1, z=20)
        s.show(art(s, "guitar"), a, b, lx + 1, y + 2, enter="fade", enter_s=0.3, exit="fade", exit_s=0.2,
               hits=[t for t in beats if a < t < b][::2], amp=1, z=21)
        s.show(art(s, "drum", 2), a, b, rx, y + 2, enter="fade", enter_s=0.3, exit="fade", exit_s=0.2,
               hits=[t for t in beats if a < t < b][1::2], amp=1, z=20)
        if hats:
            s.show(art(s, "santa"), a + 0.3, b, lx - 2, y - 9, enter="top", exit="fade", exit_s=0.3, z=22)

    def across(key, t, x0, x1, dur=1.2, lift=8, z=25):
        s.glide(key, [(t, x0, y - 6), (t + dur / 2, (x0 + x1) / 2, y - 6 - lift), (t + dur, x1, y - 6)], z=z)

    def word(m, text, t, t1, col, yy=4):
        st = s.on(m)
        st.show(s.word(text, col, font=6, shade=DEEP), t, t1, st.W / 2, yy, enter="pop", enter_s=0.1,
                exit="fade", exit_s=0.15, z=30)

    # verse 1: the band, notes across the wall on the hubba fills
    band(0.6, ch[0]["a"])
    for n, t in enumerate(hubbas(s, 0, ch[0]["a"])):
        for j in range(3):
            across(art(s, "note"), t + j * 0.2, lx + 6, rx - 6, dur=1.0)
    # choruses: call and response
    for i, h in enumerate(ch):
        band(h["a"], h["z"], hats=(i == 2))
        lead, echo = (L, R) if i != 1 else (R, L)
        hp = h["happy"]
        for k, t in enumerate(hp):
            word(lead if k % 2 == 0 else echo, "HAPPY", t, t + 0.7, (GOLD, RED, GREEN)[i])
        for k, t in enumerate(h["boys"]):
            word(lead if k % 2 == 0 else echo, "BOY", t, t + 0.6, (SKY, WHITE, RED)[i], yy=11)
    # verse 2: Spot, the car, angel Spot
    a, b = ch[0]["z"], ch[1]["a"]
    s.on(R).show(art(s, "spot", flip=True), a, t_car - 0.3, s.on(R).W / 2, s.on(R).H - 5, enter="right",
                 exit=None, hits=c.beats_in(a + 0.5, t_car - 0.6)[::2], amp=1, z=20)
    s.on(L).show(art(s, "cowboy"), a, b, s.on(L).W / 2, y, enter="fade", exit="fade", z=20)
    s.glide(art(s, "car", flip=True), [(t_car - 0.6, rx + 18, ry + 7), (t_car + 0.6, lx - 18, ly + 7)], z=24)
    s.glide(art(s, "angel_spot"), [(t_car + 0.4, rx, ry + 6), (b, rx, ry - 6)], z=22)
    # the break: the band plays, a little train runs along the bottoms
    a, b = BREAK
    band(a, b)
    for n, t in enumerate(c.bars_in(a, b - 3.6)[::4]):
        s.glide(art(s, "loco", flip=True), [(t, rx + 20, ry + 9), (t + 3.5, lx - 20, ly + 9)], z=24)
    for k, t in enumerate(c.bars_in(a, b)):
        s.on(R).wash(t, t + 0.3, (SP_ORANGE, WHITE)[k % 2], z=3, fade_out=0.25)
    # verse 3: the calendar, the present, HA HA
    a, b = BREAK[1], ch[2]["a"]
    t_look = (times(s, "drawer", a, b) or [a + 4.5])[0]
    t_laugh = (times(s, "laugh", a, b) or [t_look + 0.9])[0]
    pages = [a] + c.beats_in(a, t_look - 0.4) + [t_look - 0.3]
    for i, (p, q) in enumerate(zip(pages, pages[1:])):
        s.on(L).pic(calendar(s, min(12, i + 1)), p, q, s.on(L).W / 2, s.on(L).H / 2, z=20)
    s.on(L).pic(calendar(s, 12), t_look - 0.3, b, s.on(L).W / 2, s.on(L).H / 2, fade_out=0.3, z=20)
    s.on(R).show(art(s, "box", 2), a, b, s.on(R).W / 2, s.on(R).H / 2 + 2, enter="bottom", exit="fade",
                 hits=[t_look], amp=4, z=20)
    for j in range(3):
        across(s.word("HA", (GOLD, RED, GREEN)[j], font=6, shade=DEEP), t_laugh + j * 0.3, lx, rx, dur=1.2)
    # outro: RA / PA ping-pong
    h = ch[2]
    outro = sorted(times(s, "bum", h["z"] - 1) + times(s, "ra", h["z"] - 1) + times(s, "pa", h["z"] - 1))
    for n, t in enumerate(outro):
        word((L, R)[n % 2], ("RA", "PA")[n % 2], t, t + 0.3, (GOLD, WHITE)[n % 2])
    band(h["z"], end, hats=True)
    for m in (L, R):
        s.on(m).twinkle(h["a"], end, (RED, GREEN, GOLD), count=4, z=2)
    s.windows = [(0.0, end)]

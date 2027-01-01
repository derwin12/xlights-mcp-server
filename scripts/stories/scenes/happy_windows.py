"""The Beat Farmers 'Happy Boy' - the two upper windows and Matrix Seeds (one file, the story picks by size).

    python matrix_scenes.py stories/scenes/happy_windows.py SEQ --model "Window Frame-Upper-1 Matrix" --size 13x27 --out SEQ
    python matrix_scenes.py stories/scenes/happy_windows.py SEQ --model "Window Frame-Upper-3 Matrix" --size 17x27 --out SEQ
    python matrix_scenes.py stories/scenes/happy_windows.py SEQ --model "Matrix Seeds" --size 28x27 --out SEQ  (28x41 prod)

Upper-1 (13x27) - Spot's doghouse: Spot hops beside it on the beats, a bone; after 'car' the doghouse is empty and
  angel Spot floats above it; the break: clouds drift; the end: a wreath on the doghouse, snow.
Upper-3 (17x27) - the bedroom wall: the calendar on the wall, the dresser below; the present slides into the top
  drawer on 'drawer' (verse 2); verse 3 the calendar flips a day per beat, the drawer opens, the present pops out,
  HA on 'laugh'; choruses: the wall flashes per bar; the end: a little Christmas tree on the dresser.
Seeds (28x27; 28x41 prod) - the railroad bridge from the video: sky, a steel truss bridge, the tracks; cowboy hats
  fly up on 'happy'; the break: the train crosses under the bridge twice; the end: snow and a Santa hat on the
  bridge. Centres itself in a taller window.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from happy_common import (BREAK, DEEP, GOLD, GREEN, NIGHT, RED, SKY, SP_ORANGE, WHITE, art,  # noqa: E402
                          calendar, choruses, dresser, sky, times, wreath)


def model_arg():
    return sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else ""


PREFIX = "happy_win_" + "".join(ch for ch in model_arg().lower() if ch.isalnum())


def doghouse(s):
    c = s.cues
    end = c.duration - 0.2
    W, H = s.W, s.H
    cx = W / 2
    ch = choruses(s)
    t_car = (times(s, "car") or [30.1])[0]
    s.pic(sky(s, "hb_w1sky"), 0.4, end, cx, H / 2, fade_in=1.5, fade_out=1.0, z=1)
    s.pic(s.drawn(f"hb_grass{W}", W, 3, lambda d, im: d.rectangle([0, 0, W - 1, 2], fill=(30, 150, 40, 255))),
          0.4, end, cx, H - 1.5, fade_in=1.5, fade_out=1.0, z=2)
    s.pic(art(s, "doghouse"), 0.4, end, cx, H - 9, fade_in=1.5, fade_out=1.0, z=10)
    s.show(art(s, "spot", flip=True), 0.8, t_car - 0.6, cx, H - 5, enter="fade", enter_s=0.5, exit="left",
           exit_s=0.5, hits=c.beats_in(1.5, t_car - 1.2)[::2], amp=2, z=20)
    s.pic(art(s, "bone"), 0.8, t_car, cx - 4, H - 2, z=19)
    s.glide(art(s, "angel_spot"), [(t_car + 0.6, cx, H - 8), (t_car + 3.0, cx, 6)], z=22)
    s.show(art(s, "angel_spot"), t_car + 3.0, BREAK[0], cx, 6, enter=None, exit="fade", exit_s=0.4,
           hits=c.beats_in(t_car + 3.2, BREAK[0])[::2], amp=1, z=22)
    for k, t in enumerate(c.bars_in(BREAK[0], BREAK[1])[::2]):
        s.glide(art(s, "cloud"), [(t, -6, 4 + k % 3 * 3), (t + 4.0, W + 6, 4 + k % 3 * 3)], z=5)
    s.show(art(s, "angel_spot"), BREAK[1], end, cx, 6, enter="top", exit="fade", exit_s=1.0, z=22)
    for h in ch:
        for k, t in enumerate(h["happy"]):
            s.ring(t, cx, H - 9, (GOLD, RED, GREEN)[k % 3], r=10, width=1, dur=0.45)
    a = ch[2]["a"]
    s.show(wreath(s), a, end, cx, H - 11, enter="pop", exit="fade", exit_s=1.0, z=12)
    s.snow(a, end, count=4, z=24)
    s.windows = [(0.0, end)]


def bedroom(s):
    c = s.cues
    end = c.duration - 0.2
    W, H = s.W, s.H
    cx = W / 2
    ch = choruses(s)
    wall = (60, 40, 70)
    s.wash(0.4, end, wall, z=0, fade_in=1.5, fade_out=1.0)
    s.pic(s.drawn(f"hb_floor{W}", W, 2, lambda d, im: d.rectangle([0, 0, W - 1, 1], fill=(120, 75, 35, 255))),
          0.4, end, cx, H - 1, fade_in=1.5, fade_out=1.0, z=2)
    d0, d1 = dresser(s, 13, 11), dresser(s, 13, 11, 2)
    drawers = times(s, "drawer")
    t_put = drawers[0] if drawers else 33.8
    t_look = drawers[1] if len(drawers) > 1 else 63.7
    s.pic(d0, 0.4, t_look, cx, H - 7.5, fade_in=1.5, z=10)
    s.pic(d1, t_look, end, cx, H - 7.5, fade_out=1.0, z=10)
    a3 = BREAK[1]
    s.pic(calendar(s, 1), 0.4, a3, cx, 7, fade_in=1.5, z=8)
    pages = [a3] + c.beats_in(a3, t_look - 0.4) + [t_look - 0.3]
    for i, (p, q) in enumerate(zip(pages, pages[1:])):
        s.pic(calendar(s, min(12, i + 1)), p, q, cx, 7, z=8)
    s.pic(calendar(s, 12), t_look - 0.3, end, cx, 7, fade_out=1.0, z=8)
    t_box = (times(s, "box") or [t_put - 0.8])[0]
    s.glide(art(s, "box"), [(t_box, W + 5, H - 16), (t_put - 0.2, cx, H - 16), (t_put + 0.3, cx, H - 11)], z=12)
    s.glide(art(s, "box_g"), [(t_look + 0.1, cx, H - 11), (t_look + 0.5, cx, H - 17)], z=12)
    s.pic(art(s, "box_g"), t_look + 0.5, ch[2]["a"], cx, H - 17, z=12)
    for n, t in enumerate(times(s, "laugh")):
        s.show(s.word("HA", GOLD), t, t + 1.6, cx, 16, enter="pop", exit="fade", exit_s=0.3, z=30)
    for h in ch[:2]:
        for k, t in enumerate(c.bars_in(h["a"], h["z"])):
            s.wash(t, t + 0.35, (RED, GREEN, GOLD)[k % 3], z=5, fade_out=0.3)
    a = ch[2]["a"]
    s.show(art(s, "pine"), a, end, cx, H - 16, enter="bottom", exit="fade", exit_s=1.0, z=13)
    s.show(art(s, "star"), a + 0.5, end, cx, H - 23, enter="pop", exit="fade", exit_s=1.0, z=14)
    s.twinkle(a, end, (RED, GREEN, GOLD), count=5, steps=10, z=6)
    s.windows = [(0.0, end)]


def bridge(s):
    c = s.cues
    end = c.duration - 0.2
    W, H = s.W, s.H
    cx = W / 2
    top = (H - 27) // 2            # centre the 27-row scene in a taller window
    ch = choruses(s)

    def Y(v):
        return top + v
    s.wash(0, end, NIGHT, z=0)
    s.pic(sky(s, "hb_seedsky", w=W, h=27), 0.4, end, cx, Y(13.5), fade_in=1.5, fade_out=1.0, z=1)

    def draw_bridge(d, im):
        steel = (90, 95, 110, 255)
        d.rectangle([0, 7, W - 1, 8], fill=steel)
        d.rectangle([0, 1, W - 1, 1], fill=steel)
        for x in range(0, W, 4):
            d.line([(x, 1), (x + 4, 7)], fill=steel)
            d.line([(x + 4, 1), (x, 7)], fill=steel)
        for x in (4, W - 5):
            d.rectangle([x - 1, 8, x + 1, 20], fill=(120, 110, 100, 255))
    s.pic(s.drawn(f"hb_bridge{W}", W, 21, draw_bridge), 0.4, end, cx, Y(10.5), fade_in=1.5, fade_out=1.0, z=4)

    def draw_track(d, im):
        d.rectangle([0, 0, W - 1, 3], fill=(110, 95, 70, 255))
        d.line([(0, 1), (W - 1, 1)], fill=(180, 180, 195, 255))
        for x in range(0, W, 2):
            d.point((x, 2), fill=(80, 50, 25, 255))
    s.pic(s.drawn(f"hb_track{W}", W, 4, draw_track), 0.4, end, cx, Y(25), fade_in=1.5, fade_out=1.0, z=5)
    for h in ch:
        for k, t in enumerate(h["happy"]):
            x = cx + (-8, 8, 0)[k % 3]
            s.glide(art(s, "hat"), [(t, x, Y(26)), (t + 0.5, x, Y(12)), (t + 1.0, x, Y(28))], z=24)
    a, b = BREAK
    loco, car = art(s, "loco"), art(s, "boxcar")
    lw, cw = s.size(loco)[0], s.size(car)[0] + 1
    mid = (a + b) / 2
    for pas, (t0, t1) in enumerate(((a + 0.4, mid - 0.2), (mid, b - 0.3))):
        length = lw + 3 * cw
        x0, x1 = -lw / 2 - 2, W + length + 2
        s.glide(loco, [(t0, x0, Y(20)), (t1, x1, Y(20))], z=20)
        for i in range(3):
            dx = lw / 2 + cw / 2 + i * cw
            s.glide(car, [(t0, x0 - dx, Y(21)), (t1, x1 - dx, Y(21))], z=19)
            if pas == 1:
                s.glide(art(s, ("box", "box_g")[i % 2]), [(t0, x0 - dx, Y(14)), (t1, x1 - dx, Y(14))], z=19)
    s.glide(art(s, "cowboy_s"), [(12.3, -4, Y(20)), (ch[0]["a"], W + 4, Y(20))], z=18)
    a = ch[2]["a"]
    s.show(art(s, "santa"), a, end, cx, Y(-4) if top > 4 else Y(3), enter="top", exit="fade", exit_s=1.0, z=22)
    s.snow(a, end, count=6, z=23)
    s.windows = [(0.0, end)]


def build(s):
    m = model_arg()
    if s.W == 13 or "Upper-1" in m:
        doghouse(s)
    elif s.W == 17 or "Upper-3" in m:
        bedroom(s)
    else:
        bridge(s)

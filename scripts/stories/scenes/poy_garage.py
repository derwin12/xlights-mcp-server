"""The Cure 'Pictures of You' - Matrix Garage Right (66x44): THE COMPLETE STORY (the music video is on Garage Left).

    python matrix_scenes.py stories/scenes/poy_garage.py SEQ --model "Matrix Garage Right" --size 66x44 --out SEQ

A YEAR IN PICTURES, NEW YEAR'S EVE. Snow on a night sky, a string of fairy lights; a camera flashes: 2026. A polaroid
for every month drops onto the line and swings (January's snowman ... December's tree) - the hook words pop over them
(PICTURES with a flash every time it is sung, RAIN, HEART, SNOW, SKY, CRY, LOST, DARK) and the scene answers them
(rain, hearts, a flurry, stars, the fairy lights going out). The riff: the year's photos parade by, then a mellow guitarist plays it (1:47-1:52, user 2026-12-21). The bridge: the
whole year as a collage, one photo per beat; on 'breaking apart' the photos crack and shatter (user 2026-12-21). Then the clock: 11:55 creeping to 11:59, champagne waiting;
10..1 counted with a ring on every number; MIDNIGHT: a white flash, HAPPY / NEW YEAR / 2027, fireworks, the cork pops.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import poy_bun as bun  # noqa: E402
import poy_common as C  # noqa: E402
from poy_common import (AMY, CHAMP, COLS, COUNT, FROST, INDI, LOUD, MIDNIGHT, MONTH_AT, MONTHS, P, PARTS,  # noqa: E402
                        ROSE, RUBY, SKY, WHITE, YEAR, art, clock, dim, fireworks, flash, fx, lights_im, polaroid, put,
                        steps, times)

PREFIX = "poy_garage_r"


def build(s):
    c = s.cues
    W, H = s.W, s.H
    X = W / 2
    end = c.duration

    def say(text, t0, t1, y, col=WHITE, shade=RUBY, scale=1, z=40, enter="pop", exit_="fade"):
        key = s.word(text, col, scale=scale, shade=shade, font=6, off=(1, 0))
        if s.size(key)[0] > W - 2:
            key = s.word(text, col, scale=1, shade=shade, font=6, off=(1, 0))
        s.show(key, t0, t1, X, y, enter=enter, enter_s=0.15, exit=exit_, exit_s=0.25, z=z)

    # ------------------------------------------------------------ the sky: dark wash per part, snow in winter parts
    for nm, (a, b) in PARTS:
        a = max(a, 0.2)
        if nm in ("count", "newyear"):
            continue
        s.wash(a, b, dim(COLS[nm][0], 0.10), z=0, fade_in=1.5 if nm == "intro" else 0)
        if nm in ("intro", "verse1", "inst1", "verse5", "inst3"):
            s.snow(a, b, count=4 if nm != "intro" else 3, speed=6, z=2)
    s.wash(P["count"][0], MIDNIGHT, (6, 4, 18), z=0)
    s.wash(MIDNIGHT, end, (10, 4, 22), z=0, fade_out=1.0)

    # ------------------------------------------------------------ fairy lights along the top, twinkling on the beat
    lit_end = P["inst3"][0]
    dark = times(s, "dark", P["verse4"][0], P["verse4"][1])
    off = (dark[0], dark[0] + 1.6) if dark else (0, 0)
    for k, (p, q) in enumerate(steps(c, 2.0, lit_end, 1)):
        if off[0] <= p < off[1]:
            continue
        s.pic(put(s, f"poy_lights{W}_{k % 3}", lights_im(W, k % 3)), p, q, X, 2, z=8,
              fade_in=1.5 if k == 0 else 0)

    # ------------------------------------------------------------ intro: the camera
    cam = art(s, "camera", 2)
    cw, ch = s.size(cam)
    s.pic(cam, 5.0, 6.1, X, H + ch / 2, to=(X, H * 0.58), z=30)
    s.pic(cam, 6.1, 18.3, X, H * 0.58, z=30)
    s.pic(cam, 18.3, 19.3, X, H * 0.58, to=(X, H + ch / 2), z=30)
    for t, word in ((10.12, "2O26"), (14.21, "A YEAR")):
        flash(s, t)
        say(word, t + 0.1, t + 3.6, 9, CHAMP, AMY, 2 if len(word) <= 4 else 1)
    flash(s, 18.3)

    # ------------------------------------------------------------ months: each polaroid drops onto the line and swings
    PW, PH = 30, 38
    py = 4 + PH / 2
    order = [m[0] for m in MONTHS]
    for i, mon in enumerate(order):
        t0 = MONTH_AT[mon]
        t1 = MONTH_AT[order[i + 1]] if i + 1 < len(order) else P["bridge"][0]
        if mon == "OCT":
            t0b = P["inst2"][1]
        else:
            t0b = t0
        if mon == "SEP":
            t1 = P["inst2"][0]
        key = polaroid(s, mon, PW, PH)
        s.pic(key, t0b, t0b + 0.5, X, -PH / 2, to=(X, py + 1), z=20)
        s.pic(key, t0b + 0.5, t0b + 0.7, X, py + 1, to=(X, py), z=20)
        hops = [b for b in c.bars_in(t0b + 1.0, t1 - 0.8)]
        s.hold(key, t0b + 0.7, t1 - 0.45, X, py, hits=hops, amp=1, z=20)
        s.pic(key, t1 - 0.45, t1, X, py, to=(-PW / 2 - 1, py + 4), z=20)
        clip = s.drawn("poy_peg", 3, 3, lambda d, im: d.rectangle([0, 0, 2, 2], fill=CHAMP + (255,)))
        s.pic(clip, t0b + 0.7, t1 - 0.45, X, 3, z=22)

    # the sung title: a flash and PICTURES over everything
    for t in times(s, "pictures"):
        if t < P["count"][0]:
            flash(s, t - 0.05, dur=0.3)
            say("PICTURES", t, t + 1.5, H - 8, WHITE, (AMY if t < 150 else RUBY), z=45)
    # hook words and what the scene does about them
    for pre, word, col, shade in (("rain", "RAIN", SKY, INDI), ("heart", "HEART", ROSE, RUBY), ("snow", "SNOW", WHITE, SKY),
                                  ("sky", "SKY", CHAMP, INDI), ("cry", "CRY", SKY, AMY), ("lost", "LOST", FROST, INDI),
                                  ("dark", "DARK", AMY, INDI)):
        for t in times(s, pre, 0, P["bridge"][0]):
            say(word, t, t + 1.4, H - 8, col, shade, z=44)
    for t in times(s, "rain", 0, 80):
        fx(s, "Meteors", t, t + 3.0, "E_CHECKBOX_Meteors_UseMusic=0,E_CHOICE_Meteors_Effect=Down,E_CHOICE_Meteors_Type=Palette,"
           "E_SLIDER_Meteors_Count=14,E_SLIDER_Meteors_Length=18,E_SLIDER_Meteors_Speed=22,E_SLIDER_Meteors_Swirl_Intensity=0",
           (SKY, FROST), z=4, fade=(0.3, 0.6))
    heart = art(s, "heart", 1)
    for t in times(s, "heart", 0, P["bridge"][0]):
        for k, x in enumerate((8, 58, 14, 52)):
            s.pic(heart, t + 0.2 * k, t + 2.0 + 0.2 * k, x, H + 5, to=(x + (2 if k % 2 else -2), -6), z=12)
    for t in times(s, "snow", 0, 100):
        s.snow(t, t + 4.0, count=10, speed=12, z=3)
    for t in times(s, "sky", 0, P["bridge"][0]):
        s.twinkle(t, t + 3.5, (CHAMP, WHITE, SKY), count=8, z=3)

    # ------------------------------------------------------------ the riff: the year so far parades by, then (1:47-1:52,
    # user 2026-12-21) the guitarist plays it: a strum down on every beat, up on the half, head swaying, foot tapping
    a, b = P["inst2"]
    g0 = 106.95
    so_far = order[:9:2]
    step = (g0 - a) / (len(so_far) + 2)
    for k, mon in enumerate(so_far):
        key = polaroid(s, mon, 20, 26, label=True)
        t0 = a + k * step
        s.pic(key, t0, t0 + 3 * step, W + 11, 16, to=(-11, 16), z=20)
    s.morph_beats(a, g0, (ROSE, SKY, CHAMP), every=1, box=(0, 31, W, H), z=6)
    s.wash(g0, b, dim(AMY, 0.2), z=1, fade_in=0.4, fade_out=0.4)
    spot = s.drawn("poy_spot", W, H, lambda d, im: (
        d.polygon([(X - 5, 5), (X + 5, 5), (X + 25, H - 3), (X - 25, H - 3)], fill=(58, 14, 92, 255)),
        d.ellipse([X - 27, H - 6, X + 27, H + 1], fill=(120, 40, 150, 255))))
    s.pic(spot, g0, b, X, H / 2, z=5, fade_in=0.4, fade_out=0.4)
    beats = c.beats_in(g0 - 0.3, b + 0.6)
    gx = X + 1
    quarter = [(p + (q - p) * j / 4, p + (q - p) * (j + 1) / 4, i, j)
               for i, (p, q) in enumerate(zip(beats, beats[1:])) for j in range(4)]
    quarter = [(max(p, g0), q, i, j) for p, q, i, j in quarter if q > g0 + 0.03 and p < b - 0.05]
    for n, (p, q, i, j) in enumerate(quarter):
        key = C.guitarist(s, (1, 2, 1, 0)[j], (-1, 0, 1, 0)[i % 4], i // 4 % 2, j >= 2, j < 2)
        s.pic(key, p, min(q, b), gx, H - 22 + (1 if j == 0 else 0), z=20, fade_in=0.12 if n == 0 else 0)
    note = art(s, "note", 1)
    for k, t in enumerate(t for t in beats if g0 + 0.3 < t < b - 1.0):          # notes drift up out of the guitar
        x0, x1 = ((12, 5), (55, 60))[k % 2]
        s.pic(note, t, t + 1.5, x0, 30, to=(x1, 6), z=18, fade_in=0.2, fade_out=0.5)

    # ------------------------------------------------------------ the bridge: the year as a collage, one photo per beat
    a, b = P["bridge"]
    beats = c.beats_in(a + 0.3, b)
    tw, th = 15, 13
    crack, apart = times(s, "breaking", a, b)[0], times(s, "apart", a, b)[0]
    wall = []
    for k, mon in enumerate(order):
        col, row = k % 4, k // 4
        x, y = 2 + tw / 2 + col * (tw + 1), 3 + th / 2 + row * (th + 1)
        key = polaroid(s, mon, tw, th, label=False)
        t0 = beats[2 * k] if 2 * k < len(beats) else a + k
        hops = [t for t in c.bars_in(t0 + 1.0, b - 1) if (t // 2) % 3 == k % 3]
        s.pic(key, t0, t0 + 0.2, x, y, scale=(10, 110), z=20)
        s.hold(key, t0 + 0.2, crack, x, y, hits=hops, amp=1, z=20)
        wall.append((key, x, y))
    C.shatter(s, "wall", wall, crack, apart, apart + 2.0, z=20, shards=4)       # 'breaking apart': the photos break
    pics = times(s, "pictures", a, b + 1)
    if pics:                                        # the sung title over the empty wall
        say("2O26", pics[0] + 0.4, b + 0.3, 17, CHAMP, RUBY, 2, z=48)
    s.twinkle(a, b, (CHAMP, ROSE, WHITE), count=6, z=4)

    # ------------------------------------------------------------ the clock: 11:55 creeping to 11:59, champagne waiting
    a = P["inst3"][0]
    R = 17
    bars = c.bars_in(a, P["count"][0])
    mins = [55 + 4 * k / max(1, len(bars) - 1) for k in range(len(bars))]
    for k, (p, q) in enumerate(zip(bars, bars[1:] + [P["count"][0]])):
        s.pic(clock(s, R, mins[k]), p, q, X, H / 2, z=20, fade_in=0.8 if k == 0 else 0)
    bot = art(s, "bottle", 2)
    gl = art(s, "glass", 2)
    s.show(bot, P["verse6"][0], MIDNIGHT, 8, H - s.size(bot)[1] / 2, enter="left", exit=None, z=22)
    s.show(gl, P["verse6"][0] + 1.0, MIDNIGHT, W - 9, H - s.size(gl)[1] / 2, enter="right", exit=None, z=22)
    # 3:26-3:31: her picture drops in front of the clock, cracks on 'breaking' and flies apart on 'apart'
    a, b = P["verse6"]
    crack, apart = times(s, "breaking", a, b)[0], times(s, "apart", a, b)[0]
    her = bun.card(s)
    s.show(her, crack - 2.3, crack, X, H / 2, enter="top", exit=None, z=24)
    C.shatter(s, "her", [(her, X, H / 2)], crack, apart, apart + 2.0, z=24, shards=14)
    for t in times(s, "heart", P["verse6"][0], P["verse6"][1]):
        say("HEART", t, t + 1.4, H - 6, ROSE, RUBY, z=44)
    for t in times(s, "pictures", P["inst3"][0], P["count"][0]):
        flash(s, t - 0.05, dur=0.3)
        say("PICTURES", t, t + 1.5, 6, WHITE, RUBY, z=45)

    # ------------------------------------------------------------ the countdown: the clock steps aside, 10..1
    a = P["count"][0]
    s.pic(clock(s, R, 59.5), a, a + 0.8, X, H / 2, z=20)
    small = clock(s, 9, 59.5)
    s.pic(small, a + 0.8, a + 1.8, X, H / 2, to=(W - 10, 10), z=20)
    s.pic(small, a + 1.8, MIDNIGHT, W - 10, 10, z=20)
    for k, t in enumerate(COUNT):
        n = str(10 - k).replace("0", "O")
        nxt = COUNT[k + 1] if k + 1 < len(COUNT) else MIDNIGHT
        col = (CHAMP, ROSE, SKY, WHITE)[k % 4]
        key = s.word(n, col, scale=3, shade=RUBY if k < 9 else AMY, font=6, off=(1, 0))
        s.pic(key, t, t + 0.12, X - 6, H / 2 + 2, scale=(40, 115), z=46)
        s.pic(key, t + 0.12, nxt - 0.05, X - 6, H / 2 + 2, fade_out=0.15, z=46)
        s.ring(t, X - 6, H / 2 + 2, col, r=30, width=3, dur=0.8, z=30)
    s.twinkle(a, MIDNIGHT, (CHAMP, WHITE), count=4, z=3)

    # ------------------------------------------------------------ MIDNIGHT
    flash(s, MIDNIGHT, dur=0.6)
    say("HAPPY", MIDNIGHT + 0.3, end - 0.8, 8, CHAMP, RUBY, 1, z=48)
    say("NEW YEAR", MIDNIGHT + 1.3, end - 0.8, 18, WHITE, AMY, 1, z=48)
    say(YEAR.replace("0", "O"), MIDNIGHT + 2.3, end - 0.8, 33, CHAMP, ROSE, 2, z=48)
    fireworks(s, MIDNIGHT + 0.2, end - 0.5, (CHAMP, ROSE, SKY, WHITE, AMY), n=50, ex=20, z=14)
    for k, t in enumerate(c.bars_in(MIDNIGHT, end - 1.5)):
        x = (12, W - 12, X, 20, W - 20)[k % 5]
        s.ring(t, x, 10 + (k % 3) * 6, (CHAMP, ROSE, SKY, WHITE)[k % 4], r=22, width=2, dur=0.9, z=12)
    s.twinkle(MIDNIGHT, end, (CHAMP, ROSE, SKY, WHITE), count=10, z=4, fade=1.0)
    s.windows = [(0.0, end)]
    _ = FROST, LOUD

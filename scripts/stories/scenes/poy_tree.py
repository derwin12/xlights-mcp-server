"""The Cure 'Pictures of You' - the mega trees (--overlay over the native layers; the background is cut only inside
each scene window).

    python matrix_scenes.py stories/scenes/poy_tree.py SEQ --model "AA Mega Super Tree" --size 32x75 --overlay --out SEQ
    python matrix_scenes.py stories/scenes/poy_tree.py SEQ --model "AA Mega Tree" --size 28x50 --overlay --out SEQ

Short scenes on the hook moments: 2026 stacked up the tree with a camera flash (intro); the month's polaroid on each
early sung title; rain on 'rain', hearts floating up, a drawn snowflake; the riff - a mirror ball at the top throwing light
down the tree; the bridge - the year's pictures climbing the tree one per bar; the countdown digit by digit with a
ring per number; MIDNIGHT - fireworks over the whole cone, 2027 stacked, the champagne cork flies and bubbles rise.
Objects and letters at most half the tree wide (only backgrounds go all the way round). Tree 2 swaps the colours.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import poy_bun as bun  # noqa: E402
import poy_common as C  # noqa: E402
from poy_common import (dim, AMY, CHAMP, COUNT, FROST, INDI, MIDNIGHT, MONTH_AT, MONTHS, P, ROSE, RUBY, SKY,  # noqa: E402
                        WHITE, art, discoball, fireworks, fit, flash, fx, polaroid, times, vtext)

MODEL = sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else "AA Mega Super Tree"
TWO = "Super" not in MODEL
PREFIX = "poy_tree"
METEORS = ("E_CHECKBOX_Meteors_UseMusic=0,E_CHOICE_Meteors_Effect={dir},E_CHOICE_Meteors_Type=Palette,"
           "E_SLIDER_Meteors_Count={n},E_SLIDER_Meteors_Length={ln},E_SLIDER_Meteors_Speed={sp},E_SLIDER_Meteors_Swirl_Intensity=0")


# accents from the user's own mega-tree settings (survey of 418 production sequences, 2026-12-20: Fill Up wipes ~0.25 s,
# Shape bursts, 3-blade Fans, Warp water drops) - instead of a white Shockwave ring on every moment (user)
FILL = ("E_CHECKBOX_Fill_Color_Time=0,E_CHECKBOX_Fill_Offset_In_Pixels=1,E_CHECKBOX_Fill_Wrap=1,E_CHOICE_Fill_Direction={d},"
        "E_SLIDER_Fill_Band_Size=0,E_SLIDER_Fill_Offset=0,E_SLIDER_Fill_Position=100,E_SLIDER_Fill_Skip_Size=0")
SHAPE = ("E_CHECKBOX_Shape_FadeAway=1,E_CHECKBOX_Shape_FireTiming=0,E_CHECKBOX_Shape_RandomLocation=0,E_CHECKBOX_Shape_UseMusic=0,"
         "E_CHOICE_Shape_ObjectToDraw={obj},E_SLIDER_Shape_CentreX=50,E_SLIDER_Shape_CentreY={cy},E_SLIDER_Shape_Growth=70,"
         "E_SLIDER_Shape_Lifetime=100,E_SLIDER_Shape_StartSize=0,E_SLIDER_Shape_Thickness=2,E_TEXTCTRL_Shape_Count=5")
FAN = ("E_CHECKBOX_Fan_Blend_Edges=1,E_CHECKBOX_Fan_Reverse={rev},E_CHECKBOX_Fan_Scale=0,E_NOTEBOOK_Fan=Blades,E_SLIDER_Fan_Accel=0,"
       "E_SLIDER_Fan_Blade_Angle=132,E_SLIDER_Fan_Blade_Width=57,E_SLIDER_Fan_CenterX=50,E_SLIDER_Fan_CenterY=50,"
       "E_SLIDER_Fan_Duration=80,E_SLIDER_Fan_Element_Width=100,E_SLIDER_Fan_End_Radius=0,E_SLIDER_Fan_Num_Blades=3,"
       "E_SLIDER_Fan_Num_Elements=2,E_SLIDER_Fan_Revolutions=720,E_SLIDER_Fan_Start_Angle=0,E_SLIDER_Fan_Start_Radius=101")
WARP = ("E_CHOICE_Warp_Treatment_APPLYLAST=constant,E_CHOICE_Warp_Type=water drops,E_SLIDER_Warp_X=50,E_SLIDER_Warp_Y={y},"
        "E_TEXTCTRL_Warp_X=50,E_TEXTCTRL_Warp_Y={y},T_CHECKBOX_Canvas=1")


def accent(s, kind, t, cols, cy=55):
    if kind in ("up", "down"):
        fx(s, "Fill", t, t + 0.35, FILL.format(d=kind.capitalize()), cols[:1], z=12, fade=(0, 0.2))
    elif kind in ("Hexagon", "Circle", "Ellipse", "Square"):
        fx(s, "Shape", t, t + 1.2, SHAPE.format(obj=kind, cy=cy), cols, z=12)
    elif kind == "fan":
        fx(s, "Fan", t, t + 1.0, FAN.format(rev=1), cols, z=12, fade=(0, 0.5))
    elif kind == "fanr":
        fx(s, "Fan", t, t + 1.0, FAN.format(rev=0), cols, z=12, fade=(0, 0.5))
    elif kind == "warp":
        fx(s, "Warp", t, t + 0.8, WARP.format(y=cy), (WHITE,), z=40)


def build(s):
    c = s.cues
    W, H = s.W, s.H
    X = W / 2
    half = W // 2
    A, B = (CHAMP, ROSE) if not TWO else (ROSE, CHAMP)
    wins = []

    def win(a, b):
        wins.append((a, b))

    # ------------------------------------------------------------ the opening (user 2026-12-21: "start the song with a
    # guitar player on the tree .. fade in and play"): he fades up out of the dark, plays the intro, fades out for 2026
    b, up, down = 9.6, 2.6, 0.8
    fy = 1.35 if H > 60 else 1.0
    bs = [t for t in c.beats_in(0, b + 0.6)]
    while bs[0] > 0.05:                                          # the beat track may start late: count back to 0
        bs.insert(0, max(0.0, bs[0] - (bs[2] - bs[1])))
    for i, (p, q) in enumerate(zip(bs, bs[1:])):
        for j in range(4):
            u, v = p + (q - p) * j / 4, min(b, p + (q - p) * (j + 1) / 4)
            if v - u > 0.03:
                lum = max(1, min(8, round(8 * min((u + 0.15) / up, (b - u) / down))))
                key = C.guitarist_tall(s, (1, 2, 1, 0)[j], (-1, 0, 1, 0)[i % 4], i // 4 % 2, j >= 2, j < 2, fy=fy, lum=lum)
                s.pic(key, u, v, X, 4 + s.size(key)[1] / 2 + (1 if j == 0 else 0), z=32)
    s.twinkle(0, b, (CHAMP, ROSE, SKY), count=6, z=3)
    s.wash(0, b, (14, 4, 34), z=1, fade_in=up, fade_out=0.4)
    win(0, b)

    # ------------------------------------------------------------ intro: 2026 climbs the tree, the camera flash
    a, b = 9.6, 19.0
    s.wash(a, b, (8, 6, 30), z=1, fade_in=0.4, fade_out=0.4)
    s.twinkle(a, b, (CHAMP, WHITE), count=6, z=3)                # glitter, not falling snow (user: overused)
    key = vtext(s, "2O26", (A, WHITE), AMY, scale=2 if H > 60 else 1)
    kh = s.size(key)[1]
    s.pic(key, 10.12, 12.0, X, H + kh / 2, to=(X, H / 2), z=30)
    s.hold(key, 12.0, 18.3, X, H / 2, hits=c.bars_in(12.5, 18), amp=2, z=30)
    flash(s, 10.12)
    flash(s, 18.3, dur=0.5)
    win(a, b)

    # ------------------------------------------------------------ the first sung titles: a picture of her (poy_bun.py)
    for k, t in enumerate(times(s, "pictures", 0, 50)):
        key = bun.pose_card(s, ("smile", "wink", "laugh")[k % 3])       # the drawn brown-haired woman with the bun
        flash(s, t - 0.05, dur=0.3)
        s.show(key, t, t + 3.2, X, H * 0.45, enter="pop", exit="fade", exit_s=0.4, z=30)
        s.wash(t, t + 3.2, (10, 6, 26), z=1)
        accent(s, "up", t, (dim(A, 0.6),))
        win(t, t + 3.2)

    # ------------------------------------------------------------ rain, hearts, snow
    # standing quiet in the rain: she stands still, head bowed, rain falling round her, a puddle rippling at her feet
    fig = fit(s, "rainfig", half - 4, fmax=2)
    fw, fh = s.size(fig)
    for t in times(s, "standing", 0, 80):
        a, b = t - 0.1, t + 4.6
        fy = H * 0.62
        s.show(fig, a, b, X, fy, enter="fade", enter_s=0.6, exit="fade", exit_s=0.6, z=30)
        fx(s, "Meteors", a, b, METEORS.format(dir="Down", n=12, ln=30, sp=22), (SKY, FROST), z=8, fade=(0.5, 0.6))
        s.wash(a, b, (6, 8, 28), z=1, fade_in=0.5, fade_out=0.6)
        py = fy + fh / 2 + 1
        pud = s.drawn("poy_puddle", half - 2, 3, lambda d, im: d.ellipse([0, 0, im.width - 1, 2], fill=(20, 40, 90, 255)))
        s.show(pud, a, b, X, py, enter="fade", enter_s=0.6, exit="fade", exit_s=0.6, z=25)
        rip = [s.drawn(f"poy_ripple{w}", w, 3, lambda d, im: d.ellipse([0, 0, im.width - 1, 2], outline=SKY + (255,)))
               for w in (4, 7, 10, half - 2)]
        for bt in c.beats_in(t + 0.8, b - 0.8)[::2]:            # a drop lands: the ripple spreads out flat
            for k, key in enumerate(rip):
                s.pic(key, bt + 0.15 * k, bt + 0.15 * (k + 1), X, py, z=26)
        win(a, b)
    quiet = [t for t in times(s, "standing", 0, 80)]
    for t in times(s, "rain", 0, 80):
        if any(q < t < q + 4.6 for q in quiet):
            continue                                            # inside the standing-in-the-rain scene
        fx(s, "Meteors", t, t + 2.6, METEORS.format(dir="Down", n=16, ln=25, sp=25), (SKY, FROST), z=8, fade=(0.3, 0.6))
        s.wash(t, t + 2.6, (4, 10, 30), z=1, fade_in=0.3, fade_out=0.6)
        win(t, t + 2.6)
    heart = fit(s, "heart", half - 2, fmax=2)
    for t in times(s, "heart", 0, P["bridge"][0]):
        for k in range(4):
            x = X + (-4, 4, -2, 3)[k]
            s.pic(heart, t + 0.3 * k, t + 2.4 + 0.3 * k, x, H + 6, to=(x, -6), z=20)
        s.wash(t, t + 3.3, (24, 0, 16), z=1, fade_in=0.2, fade_out=0.4)
        win(t, t + 3.3)
    for t in times(s, "snow", 0, 100):                           # one big drawn snowflake turning, no flurry
        keys = [fit(s, nm, half + 2, fmax=2) for nm in ("flake", "flake2")]
        for k, (p, q) in enumerate(C.steps(c, t, t + 3.0, 2)):
            s.pic(keys[k % 2], p, q, X, H * 0.45, z=30, scale=(30, 100) if k == 0 else None,
                  fade_out=0.4 if q >= t + 2.99 else 0)
        accent(s, "Hexagon", t, (WHITE, SKY))
        accent(s, "warp", t + 1.4, (WHITE,))
        s.twinkle(t, t + 3.0, (WHITE, SKY), count=6, z=3)
        s.wash(t, t + 3.0, (10, 12, 30), z=1, fade_in=0.2, fade_out=0.5)
        win(t, t + 3.0)

    # ------------------------------------------------------------ 3:11-3:20 (user): looking through the pictures of
    # her - a stream of polaroids of the drawn woman with the bun (poy_bun.py) in different poses rising up through the tree
    looks = times(s, "looking", P["verse6"][0], P["verse6"][1])
    if looks:
        a = looks[0]
        starts = c.beats_in(a, a + 9.0)[::2][:len(C.POSES)]
        rise = 3.2
        pw, ph = 16, 22
        for k, (t, pose) in enumerate(zip(starts, C.POSES)):
            key = bun.pose_card(s, pose, tint=(SKY, ROSE, AMY, INDI)[k % 4])
            x = X + (-2, 2)[k % 2]
            s.pic(key, t, t + rise, x, H + ph / 2, to=(x, -ph / 2), z=30 + k % 2)
        b = starts[-1] + rise
        s.twinkle(a, b, (CHAMP, ROSE, WHITE), count=8, z=3)
        s.wash(a, b, (16, 4, 30), z=1, fade_in=0.4, fade_out=0.4)
        win(a, b)

    # ------------------------------------------------------------ the riff: the mirror ball at the top
    a, b = P["inst2"]
    r = 6 if H < 60 else 7
    for k, (p, q) in enumerate(C.steps(c, a, b, 2)):
        s.pic(discoball(s, r, k), p, q, X, r + 2, z=30, fade_in=0.3 if k == 0 else 0, fade_out=0.3 if q >= b else 0)
    for k, t in enumerate(c.beats_in(a, b - 0.3)):
        x = X + (-W * 0.35, W * 0.35, -W * 0.2, W * 0.2)[k % 4]
        s.morph(t, t + 0.5, ((X, r + 2), (X, r + 2)), ((x, H), (x, H)), (WHITE, A, B)[k % 3], head=2, z=12)
    # 1:47-1:52 (user 2026-12-21): the guitarist from the garage door, slim and upright, plays under the ball
    g0, fy = 106.95, (1.35 if H > 60 else 1.0)
    bs = c.beats_in(g0 - 0.3, b + 0.6)
    for i, (p, q) in enumerate(zip(bs, bs[1:])):
        for j in range(4):
            u, v = max(g0, p + (q - p) * j / 4), min(b, p + (q - p) * (j + 1) / 4)
            if v - u > 0.03:
                key = C.guitarist_tall(s, (1, 2, 1, 0)[j], (-1, 0, 1, 0)[i % 4], i // 4 % 2, j >= 2, j < 2, fy=fy)
                s.pic(key, u, v, X, 2 * r + 5 + s.size(key)[1] / 2 + (1 if j == 0 else 0), z=32,
                      fade_in=0.1 if u == g0 else 0)
    s.twinkle(a, b, (WHITE, ROSE, SKY), count=12, z=3)
    s.wash(a, b, (14, 0, 30), z=1, fade_in=0.3, fade_out=0.3)
    win(a, b)

    # ------------------------------------------------------------ the bridge's end: the year's pictures climb the tree
    a, b = 168.0, P["bridge"][1]
    bars = c.bars_in(a, b - 0.5)
    pw = min(half - 2, 12)
    ph = round(pw * 1.2)
    rise = 2.6
    for k, t in enumerate(bars * 3):
        if k >= 12:
            break
        tt = a + k * (b - a - rise) / 12
        mon = MONTHS[k][0]
        s.pic(polaroid(s, mon, pw, ph, label=False), tt, tt + rise, X, H + ph / 2, to=(X, -ph / 2), z=30)
    s.wash(a, b, (16, 4, 30), z=1, fade_in=0.4, fade_out=0.4)
    s.twinkle(a, b, (CHAMP, WHITE), count=8, z=3)
    win(a, b)

    # ------------------------------------------------------------ the countdown
    a = COUNT[0]
    s.wash(a, MIDNIGHT, (6, 4, 18), z=1, fade_in=0.3)
    for k, t in enumerate(COUNT):
        n = str(10 - k).replace("0", "O")
        nxt = COUNT[k + 1] if k + 1 < len(COUNT) else MIDNIGHT
        col = (A, WHITE, B, SKY)[k % 4]
        key = vtext(s, n, (col,), RUBY, scale=2 if H > 60 else 1) if len(n) > 1 else \
            s.word(n, col, scale=2, shade=RUBY, font=6, off=(1, 0))
        s.pic(key, t, nxt - 0.05, X, H * 0.45, z=30)
        accent(s, ("up", "Hexagon", "fan", "down", "Circle", "fanr", "up", "Ellipse", "fan", "Square")[k], t,
               (dim(col, 0.55),) if k in (0, 3, 6) else (col, WHITE))
    win(a, MIDNIGHT)

    # ------------------------------------------------------------ MIDNIGHT
    end = c.duration
    flash(s, MIDNIGHT, dur=0.6)
    fireworks(s, MIDNIGHT + 0.1, end - 0.4, (CHAMP, ROSE, SKY, WHITE, AMY), n=60, ex=22, z=10)
    s.wash(MIDNIGHT, end, (12, 4, 24), z=1, fade_out=1.0)
    key = vtext(s, "2O27", (A, WHITE), RUBY, scale=2 if H > 60 else 1)
    s.show(key, MIDNIGHT + 0.5, end - 0.3, X, H * 0.4, enter="pop", exit="fade", exit_s=1.0,
           hits=c.bars_in(MIDNIGHT + 2, end - 2), amp=2, z=30)
    bot = fit(s, "bottle", half - 4, H * 0.3, fmax=2)
    bh = s.size(bot)[1]
    s.pic(bot, MIDNIGHT, end - 0.3, X, H - bh / 2, fade_out=1.0, z=32)
    cork = s.drawn("poy_cork", 2, 2, lambda d, im: d.rectangle([0, 0, 1, 1], fill=(220, 180, 110, 255)))
    s.pic(cork, MIDNIGHT, MIDNIGHT + 0.9, X, H - bh, to=(X + 3, -2), z=34)
    fx(s, "Meteors", MIDNIGHT + 0.4, end - 0.3, METEORS.format(dir="Up", n=10, ln=12, sp=16), (CHAMP, WHITE), z=8, fade=(0.3, 1.0))
    win(MIDNIGHT, end)

    s.windows = wins
    _ = INDI, ROSE

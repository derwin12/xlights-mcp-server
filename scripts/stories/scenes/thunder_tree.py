"""'The Thunder Rolls' - storybook scenes on the mega trees (--overlay, over the shaders).

    python matrix_scenes.py stories/scenes/thunder_tree.py SEQ --model "AAA Mega Super Tree" --size 32x75 --overlay --out SEQ
    python matrix_scenes.py stories/scenes/thunder_tree.py SEQ --model "AA Mega Tree" --size 28x50 --overlay --out SEQ

1. intro: storm clouds gather at the top of the tree, rain starts, a bolt on each thunder crack in the recording
2. verse 1: the clock at 3:30 on 'three'; the empty town's skyline at the foot of the tree on 'ghost town'
   (dark windows), the moon hidden behind a cloud on 'night'; raindrops run down on 'raindrops'
3. first hook: THUNDER drops in letter by letter (a vertical stack - the cone shows only half its width), a bolt
   strikes beside it on the word
4. verse 2: the house across town with every window lit on 'light'; the phone rings (hops) on 'telephone'
5. chorus 1: THUNDER again per 'thunder', a big bolt + white flash on 'lightnin', a red heart that turns steel-blue
   on 'cold', the storm cloud and rain on 'storm'
6. verse 3: the lamp in the window on 'window', two headlights grow up the tree as he pulls into the drive
7. chorus 2: bolts on every 'thunder', the big strike, a candle that goes out on 'cold'
8. outro: the rain eases; Garth's guitar and black hat in the rain; the porch light on to the end
Width (user 2026-12-04): objects stay <= half the tree wide (the cone shows ~half its strings).
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from thunder_common import (guitar_scene, violin_scene, AMBER, BOLT, INDIGO, NEON, NEONY, NIGHT, STEEL, VIOLET, WHITE, art, art_big,  # noqa: E402
                            bolt_path, choruses, rainfall, sky, skyline, times)

PREFIX = "thunder_tree"
CX, SH = 16, 75
CRACKS_FILE = Path(__file__).with_name("thunder_cracks.json")


def Y(v):
    return round(v * SH / 75)


def cracks(a, b):
    import json
    if not CRACKS_FILE.exists():
        return []
    return [t for t in json.loads(CRACKS_FILE.read_text()) if a <= t < b]


def strike(s, t, x, seed, h=None, flash=True, z=24):
    """A jagged bolt from the top of the tree down `h` rows at x, flickering twice; a white flash behind it."""
    h = h or Y(40)
    k = bolt_path(s, 9, h, seed=seed)
    s.pic(k, t, t + 0.12, x, h / 2, z=z)
    s.pic(k, t + 0.2, t + 0.45, x, h / 2, fade_out=0.2, z=z)
    if flash:
        s.wash(t, t + 0.12, (200, 200, 255), z=2, fade_out=0.1)


def clouds(s, a, b, y=None, fade=1.0, z=6):
    """Two storm clouds drifting across the top (a background - they may wrap round the cone)."""
    y = Y(6) if y is None else y
    c = art_big(s, "cloud", 1.5 if s.H > 60 else 1.0)
    w = s.size(c)[0]
    s.glide(c, [(a, -w / 2, y), (b, s.W * 0.6, y)], z=z)
    s.glide(c, [(a, s.W * 0.55, y + 4), (b, s.W + w / 2, y + 4)], z=z - 1)
    s.wash(a, b, (14, 10, 40), z=0, fade_in=fade, fade_out=0.4)


def vword(s, text, t0, t1, x, ytop, color, shade=None, stagger=0.08, z=30, bolt=None):
    """A word as a vertical stack of letters (a tree shows only ~half its width). bolt=True staggers the letters
    left / right down the tree like a lightning bolt (user 2026-12-06: "the text THUNDER down the tree can we
    stagger the letters sort of like a lighting bolt") - two jagged runs down-right with a sharp kick back left."""
    step = max(7, round(9 * s.H / 75))
    ytop = max(0, min(ytop, s.H - len(text) * step))
    if bolt is None:
        bolt = text == "THUNDER"
    zig = (-3, -1, 1, 3, -2, 0, 2)
    amp = 1.0 if s.W >= 32 else 0.75
    for i, ch in enumerate(text):
        key = s.word(ch, color, font=6, shade=shade)
        dx = round(zig[i % len(zig)] * amp) if bolt else 0
        s.show(key, t0 + i * stagger, t1, x + dx, ytop + i * step + s.size(key)[1] / 2, enter="top", enter_s=0.25,
               exit="fade", exit_s=0.25, z=z)


def intro(s, a, b):
    s.pic(sky(s, "tr_storm"), a, b, s.W / 2, s.H / 2, fade_in=2.0, fade_out=0.4, z=1)
    clouds(s, a, b)
    rainfall(s, a + 3.0, b, CX - 9, CX + 9, n=10, seed=1, z=8)
    for k, t in enumerate(cracks(a, b)):
        strike(s, t, CX + (-5, 5)[k % 2], seed=k)
    return a, b


def verse1(s, a, b):
    """3:30 / ghost town / moonless / raindrops."""
    three = (times(s, "three", a, b) or [a + 1])[0]
    ghost = (times(s, "ghost", a, b) or [three + 6])[0]
    night = (times(s, "night", ghost, b) or [ghost + 2.4])[0]
    rain = (times(s, "raindrop", a, b) or [night + 2.3])[0]
    end = min(b, rain + 5.0)
    s.wash(three - 0.3, end, NIGHT, z=0, fade_in=0.4, fade_out=0.4)
    clock = art_big(s, "clock", 1.0 if s.H < 60 else 1.5)
    s.show(clock, three - 0.2, ghost - 0.3, CX, Y(26), enter="pop", exit="fade", exit_s=0.3,
           hits=s.cues.beats_in(three + 0.5, ghost - 0.6), amp=1, z=20)
    city = skyline(s, s.W, round(Y(22) * 1.25), lit=0.10)    # 25% taller (user: "too low on the tree")
    s.show(city, ghost - 0.2, rain, s.W / 2, s.H - s.size(city)[1] / 2, enter="bottom", enter_s=0.6, exit="fade", exit_s=0.4,
           z=10)
    moon, cloud = art(s, "moon_hid", 2 if s.H > 60 else 1), art(s, "cloud")
    my = Y(14)
    s.show(moon, night - 0.4, rain, CX, my, enter="fade", enter_s=0.4, exit="fade", exit_s=0.3, z=12)
    s.glide(cloud, [(night - 0.4, CX - 16, my + 1), (night + 0.8, CX, my + 1), (rain, CX, my + 1)], z=14)
    rainfall(s, rain - 0.1, end, CX - 8, CX + 8, n=14, seed=3, z=16)
    big = art(s, "raindrop", 2)
    for k, t in enumerate(s.cues.beats_in(rain, end - 1.2)[::4]):
        x = CX + (-4, 3, -1, 5, -6)[k % 5]
        s.glide(big, [(t, x, Y(10)), (t + 1.2, x, s.H + 4)], z=18)
    return three - 0.3, end


def hook1(s, h):
    a, b = h["a"], h["z"]
    t0 = (h["thunder"] or [a + 0.3])[0]
    s.wash(a, b, (10, 6, 30), z=0, fade_in=0.3, fade_out=0.4)
    vword(s, "THUNDER", t0 - 0.2, b - 0.4, CX, Y(4), WHITE, shade=NEON)
    strike(s, t0, CX - 9, seed=11)
    strike(s, t0 + 0.9, CX + 9, seed=12, flash=False)
    for k, t in enumerate(s.cues.bars_in(t0 + 2, b - 1)):
        strike(s, t, CX + (-9, 9)[k % 2], seed=13 + k, flash=k % 2 == 0)
    rainfall(s, a, b, CX - 10, CX + 10, n=8, seed=4, z=8)
    return a, b


def verse2(s, a, b):
    light = (times(s, "light", a, b) or [a + 1])[0]
    phone = (times(s, "telephone", a, b) or [light + 6])[0]
    end = min(b, phone + 5.0)
    s.wash(light - 0.3, end, NIGHT, z=0, fade_in=0.4, fade_out=0.4)
    house = art(s, "house")
    hy = s.H - 2 - s.size(house)[1] / 2
    s.show(house, light - 0.3, end, CX, hy, enter="bottom", enter_s=0.6, exit="fade", exit_s=0.4, z=10)
    clouds(s, light - 0.3, end, fade=0.4)
    p = art(s, "phone")
    py = hy - s.size(house)[1] / 2 - 8
    rings = [t for t in s.cues.beats_in(phone, end - 0.4)]
    s.show(p, phone - 0.2, end, CX, py, enter="pop", exit="fade", exit_s=0.3, hits=rings, amp=2, z=20)
    for t in rings[::2]:
        s.ring(t, CX, py, AMBER, r=8, width=1, dur=0.35)
    return light - 0.3, end


def drive_bars(s, a, b, cols):
    """Chorus energy under the pictures: a sweep up the tree per bar, rings from the foot on beats 2 and 4."""
    for k, t in enumerate(s.cues.bars_in(a, b)):
        s.sweep(t, min(t + 0.8, b), cols[k % len(cols)], "bottom", z=3)
    for k, t in enumerate(s.cues.beats_in(a, b)):
        if k % 2 == 1:
            s.ring(t, s.W / 2, s.H, cols[(k // 2) % len(cols)], r=s.H * 0.9, width=3, dur=0.5, z=4)


def chorus1(s, h):
    a, b = h["a"], h["z"]
    s.wash(a, b, (10, 6, 30), z=0, fade_in=0.3, fade_out=0.4)
    drive_bars(s, a, b, (INDIGO, VIOLET))
    th = h["thunder"]
    for k, t in enumerate(th[:3]):
        nxt = th[k + 1] if k + 1 < len(th) else t + 3.0
        vword(s, "THUNDER", t - 0.2, min(nxt - 0.3, t + 3.5), CX, Y(4), (WHITE, NEONY, WHITE)[k % 3],
              shade=(NEON, NEON, VIOLET)[k % 3])
        strike(s, t, CX + (-9, 9)[k % 2], seed=20 + k)
    li = (times(s, "lightnin", a, b) or [h["onyx"]])[0]
    strike(s, li, CX, seed=30, h=s.H - 2, z=26)
    strike(s, li + 0.7, CX - 7, seed=31, flash=False)
    cold = (times(s, "cold", a, b) or [li + 3.7])[0]
    love = (times(s, "love", a, b) or [cold - 0.7])[0]
    heart = art_big(s, "heart", 2.0)
    s.show(heart, love - 0.2, cold, CX, Y(34), enter="pop", exit=None, z=20)
    ice = art_big(s, "heart_cold", 2.0)
    s.pic(ice, cold, cold + 2.2, CX, Y(34), fade_out=0.8, z=20)
    s.ring(cold, CX, Y(34), STEEL, r=12, width=1, dur=0.6)      # the heart goes cold: a steel-blue ring
    storm = (times(s, "storm", a, b) or [cold + 5])[0]
    clouds(s, storm - 0.3, min(b, storm + 4.5), fade=0.2)
    rainfall(s, storm, min(b, storm + 4.5), CX - 10, CX + 10, n=16, seed=6, z=10)
    for k, t in enumerate(times(s, "thunder", storm + 1, b)):
        vword(s, "ROLLS", t - 0.1, min(b - 0.2, t + 3.0), CX, Y(18), NEONY, shade=NEON)
        strike(s, t, CX + 9, seed=40 + k)
    return a, b


def verse3(s, a, b):
    win = (times(s, "window", a, b) or [a + 1])[0]
    drive = (times(s, "drive", a, b) or [win + 2.6])[0]
    end = min(b, drive + 4.5)
    s.wash(win - 0.3, end, NIGHT, z=0, fade_in=0.4, fade_out=0.4)
    lamp = art_big(s, "lamp", 1.5)
    s.show(lamp, win - 0.2, end, CX, Y(26), enter="fade", enter_s=0.5, exit="fade", exit_s=0.4, z=12)
    rainfall(s, win, end, CX - 9, CX + 9, n=8, seed=7, z=8)
    # two headlights coming up the drive: small and high -> big and low
    def lamp_dot(f):
        def draw(d, im):
            d.ellipse([0, 0, f - 1, f - 1], fill=(255, 240, 190, 255))
        return s.drawn(f"tr_headlamp{f}", f, f, draw)
    for f, (p, q) in ((1, (drive - 0.4, drive + 0.6)), (2, (drive + 0.6, drive + 1.6)), (3, (drive + 1.6, end))):
        dot = lamp_dot(f)
        gap = 2 + 2 * f
        for side in (-1, 1):
            y0 = Y(40) + f * Y(6)
            s.pic(dot, p, q, CX + side * gap, y0, to=(CX + side * (gap + 1), y0 + Y(4)), z=20)
    return win - 0.3, end


def chorus2(s, h):
    a, b = h["a"], h["z"]
    s.wash(a, b, (12, 4, 28), z=0, fade_in=0.3, fade_out=0.4)
    drive_bars(s, a, b, (VIOLET, NEON, INDIGO))
    for k, t in enumerate(h["thunder"]):
        vword(s, "THUNDER", t - 0.2, min(b - 0.2, t + 3.2), CX, Y(4), (WHITE, NEONY, WHITE)[k % 3],
              shade=(VIOLET, NEON, NEON)[k % 3])
        strike(s, t, CX + (9, -9)[k % 2], seed=50 + k)
    li = (times(s, "lightnin", a, b) or [h["onyx"]])[0]
    for k in range(3):
        strike(s, li + k * 0.35, CX + (-6, 6, 0)[k], seed=60 + k, h=s.H - 2, z=26)
    cold = (times(s, "cold", a, b) or [li + 3.6])[0]
    candle = art_big(s, "candle", 2.0)
    s.show(candle, cold - 1.0, cold, CX, Y(36), enter="fade", enter_s=0.3, exit=None, z=20)
    unlit = art_big(s, "candle_out", 2.0)
    s.pic(unlit, cold, cold + 1.8, CX, Y(36), fade_out=0.8, z=20)
    s.ring(cold, CX, Y(30), STEEL, r=10, width=1, dur=0.6)
    storm = (times(s, "storm", a, b) or [cold + 5])[0]
    clouds(s, storm - 0.3, b, fade=0.2)
    rainfall(s, storm, b, CX - 10, CX + 10, n=18, seed=8, z=10)
    return a, b


def finale(s, a, end):
    s.pic(sky(s, "tr_rainend", (8, 6, 30), (30, 40, 80)), a, end, s.W / 2, s.H / 2, fade_in=1.0, fade_out=1.5, z=1)
    rainfall(s, a, end - 8, CX - 10, CX + 10, n=10, seed=9, z=8)          # the rain eases off
    rainfall(s, end - 8, end - 2, CX - 10, CX + 10, n=4, seed=10, z=8)
    fid0, fid1 = 195.5, 213.0                            # the outro fiddle (~3:16 - 3:33)
    # user 2026-12-06: the guitar is strummed until the fiddle comes in ("a guitar with perhaps a little hand"),
    # then the playing violin
    guitar_scene(s, a + 0.5, fid0, CX, s.H * 0.45, f=0.85 if s.H > 60 else 0.75, tilt=28)    # "slightly more horizontal"
    violin_scene(s, fid0, fid1, CX)
    mid = fid1
    hat = art(s, "hat")
    s.show(hat, mid, end, CX, Y(24), enter="top", enter_s=0.8, exit="fade", exit_s=1.5, z=14)
    porch = art_big(s, "porch", 1.5)
    s.show(porch, mid + 2.0, end, CX, s.H - 2 - s.size(porch)[1] / 2, enter="fade", enter_s=1.0, exit="fade",
           exit_s=1.5, z=12)
    for k, t in enumerate(cracks(a, end)):
        strike(s, t, CX + (-9, 9)[k % 2], seed=70 + k, flash=k % 2 == 0)
    return a, end


def build(s):
    global CX, SH
    CX, SH = s.W // 2, s.H
    ch = choruses(s)
    end = s.cues.duration - 0.1
    w = [intro(s, 0.4, 16.8), verse1(s, 16.8, ch[0]["a"]), hook1(s, ch[0]),
         verse2(s, ch[0]["z"], ch[1]["a"]), chorus1(s, ch[1]), verse3(s, ch[1]["z"], ch[2]["a"]),
         chorus2(s, ch[2]), finale(s, ch[2]["z"] + 4.0, end)]
    s.windows = sorted(w)
    for a, b in s.windows:
        print(f"  scene {a:6.2f} - {b:6.2f}")

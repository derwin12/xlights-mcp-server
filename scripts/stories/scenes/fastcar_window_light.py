"""Fast Car - left upper window (13x27): a traffic light on the road out of town.

    python matrix_scenes.py stories/scenes/fastcar_window_light.py "F:/ShowFolderQA/Luke Combs - Fast Car.xsq" \
        --model "Window Frame-Upper-1 Matrix" --size 13x27 --out ...

Verses: the light cycles red -> amber -> green, one step per bar (red waits longest). Choruses: it turns green on
'driving' and stays green, headlight streaks rush past on the beats, gold sparkle on 'city lights', a heart on
'belonged'. Variety (user): verse 2 = the gas station pump (her job, the bills - the price counter ticks on the beats);
the bridge = the neon BAR sign and a moon. At the end the light blinks amber under the stars.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fastcar_common import ART, AMBER, GOLD, ICE, NIGHT, RED, WHITE, art, choruses, times  # noqa: E402
from opalite_alt import carve  # noqa: E402

PREFIX = "fc_window_light"
CX, LY = 6, 11


def light_on(s, which, t0, t1, z=22):
    """The whole light with one lamp lit (r -> R red, b -> O amber, g -> G green)."""
    key = f"traffic_{which}"
    if key not in ART:
        src, dst = {"red": ("r", "R"), "amber": ("b", "O"), "green": ("g", "G")}[which]
        ART[key] = ART["traffic"].replace(src, dst)
    s.pic(art(s, key), t0, t1, CX, LY, z=z)


def build(s):
    c = s.cues
    end = c.duration - 0.2
    ch = choruses(s)
    s.wash(0, end, NIGHT, z=0, fade_in=2, fade_out=2)
    s.show(art(s, "traffic"), 0.3, end, CX, LY, enter="fade", enter_s=1.0, z=20)
    s.twinkle(0, end, (WHITE, ICE), count=2, z=1)
    marks = [0.6] + [t for h in ch for t in (h["a"], h["z"])] + [end - 4]
    for i, (a, b) in enumerate(zip(marks, marks[1:])):
        if b - a < 0.3:
            continue
        if i % 2 == 0:                       # verse: cycle red (2 bars) -> amber (1) -> green (1)
            bars = [a] + c.bars_in(a + 0.3, b) + [b]
            for k, (p, q) in enumerate(zip(bars, bars[1:])):
                light_on(s, ("red", "red", "amber", "green")[k % 4], p, q)
        else:                                # chorus: amber till 'driving', then green
            h = ch[i // 2]
            light_on(s, "amber", a, h["driving"])
            light_on(s, "green", h["driving"], b)
            streak = s.drawn("hstreak", 5, 1, lambda d, im: d.line([(0, 0), (4, 0)], fill=(255, 240, 200, 255)))
            for k, t in enumerate(c.beats_in(h["driving"], b)):
                y = (22, 25, 23)[k % 3]
                s.glide(streak, [(t, -4, y), (t + 0.45, 17, y)], z=24)
            s.twinkle(h["city"], h["city"] + 3, (GOLD, WHITE, AMBER), count=10, z=3)
            s.glide(art(s, "heart_s"), [(h["belong"], CX, 20), (h["belong"] + 2.2, CX, -4)], z=26)
    bl = [end - 4] + c.beats_in(end - 4, end)[::2]               # the end: amber blinking
    for t in bl:
        light_on(s, "amber", t, t + 0.25)
    s.twinkle(end - 4, end, (WHITE, GOLD), count=5, z=3)

    # variety: verse 2 = the gas pump, bridge = neon BAR sign
    wins = [(ch[0]["z"], ch[1]["a"]), (ch[1]["z"], ch[2]["a"])]
    carve(s, wins)
    a, b = wins[0]
    s.wash(a, b, (18, 10, 25), z=0, fade_in=0.4, fade_out=0.4)
    s.show(art(s, "pump"), a, b, 6, 17, enter="fade", z=20)
    digits = [s.drawn(f"pumpdigits{k}", 3, 1, lambda d, im, k=k: [d.point((x, 0), fill=(40, 255, 90, 255))
                                                                  for x in range(3) if (k >> x) & 1])
              for k in range(1, 8)]
    s.flash(digits, [a + 0.5] + c.beats_in(a + 0.6, b), 5, 9, z=22, end=b)    # the price counter ticks
    for t in times(s, "bills", a, b) + times(s, "job", a, b) + times(s, "work", a, b):
        s.glide(art(s, "dollar"), [(t, 6, 14), (t + 1.8, 9, -4)], z=24)
    a, b = wins[1]
    s.wash(a, b, (12, 4, 25), z=0, fade_in=0.4, fade_out=0.4)
    sign = s.word("BAR", (255, 60, 160))
    for k, bar in enumerate([a] + c.bars_in(a + 0.3, b)):          # the neon buzzes
        s.pic(sign, bar, bar + (0.15 if k % 3 == 2 else 1.6), 6, 15, z=20)
    s.pic(art(s, "beer"), a + 0.5, b, 6, 22, fade_in=0.4, z=20)
    s.pic(art(s, "moon_s"), a, b, 10, 4, fade_in=0.6, z=18)
    s.twinkle(a, b, (WHITE, ICE), count=4, z=2)

"""'The Thunder Rolls' - the house windows, each its own story.

    python matrix_scenes.py stories/scenes/thunder_windows.py SEQ --model "Window Frame-Upper-1 Matrix" --size 13x27 --out SEQ
    python matrix_scenes.py stories/scenes/thunder_windows.py SEQ --model "Window Frame-Upper-3 Matrix" --size 17x27 --out SEQ
    python matrix_scenes.py stories/scenes/thunder_windows.py SEQ --model "Matrix Seeds" --size 28x27 --out SEQ  (28x41 prod)

Upper-1 (13x27) - the candle in the window (the video): lit at the start of each verse, it flickers on the beats;
  in the choruses the storm's wind makes it gutter (dim / bright on the bars); on 'cold' it goes out, a thin smoke
  line rises, and it is lit again for the next verse. Out for good at the end.
Upper-3 (17x27) - the living room: the table lamp all night; the phone below it rings (hops, rings) on
  'telephone' and in each chorus on 'thunder'; at 3:30 ('three') the clock above the lamp.
Seeds (28x27; prod 28x41 centres the 27-row stage) - the view out of the front window: rain streaking the glass,
  the town's dark skyline, lightning beyond it on every 'thunder' / 'lightnin', headlights sweeping across the room
  when he pulls into the drive; in the outro the rain eases and the sky lightens toward dawn.
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from thunder_common import (AMBER, INDIGO, NEON, STEEL, VIOLET, WHITE, art, art_big, bolt_path, choruses,  # noqa: E402
                            rainfall, sky, skyline, times)

CRACKS = Path(__file__).with_name("thunder_cracks.json")


def model_arg():
    return sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else ""


PREFIX = "thunder_win_" + "".join(ch for ch in model_arg().lower() if ch.isalnum())


def candle_window(s):
    c = s.cues
    end = c.duration - 0.2
    W, H = s.W, s.H
    ch = choruses(s)
    s.pic(sky(s, "tr_w1night", (4, 4, 16), (18, 16, 40)), 0.4, end, W / 2, H / 2, fade_in=1.5, fade_out=2.0, z=1)
    lit, out = art_big(s, "candle", 2.0), art_big(s, "candle_out", 2.0)
    cw, chh = s.size(lit)
    x, y = W / 2, H - 2 - chh / 2
    colds = times(s, "cold")
    marks = [0.4] + [t for h in ch for t in (h["a"], h["z"])] + [end]
    for i, (a, b) in enumerate(zip(marks, marks[1:])):
        if b - a < 0.4:
            continue
        chorus = i % 2 == 1
        cold = [t for t in colds if a <= t < b]
        stop = cold[0] if cold else b
        if not chorus:
            s.show(lit, a, stop, x, y, enter="fade", enter_s=0.6, exit=None, hits=c.beats_in(a + 1, stop - 0.4)[::2],
                   amp=1, z=10)
            s.wash(a, stop, (40, 24, 6), z=2, fade_in=0.6, fade_out=0.3)     # the warm glow round it
        else:
            bars = [a] + c.bars_in(a + 0.3, stop) + [stop]
            for k, (p, q) in enumerate(zip(bars, bars[1:])):
                s.pic(lit, p, q, x + (k % 2), y, fade_out=(q - p) * 0.6 if k % 2 else 0, z=10)
            s.wash(a, stop, (30, 16, 50), z=2, fade_in=0.3, fade_out=0.3)
        if cold:
            t = cold[0]
            s.pic(out, t, b, x, y, fade_out=0.4, z=10)
            s.glide(s.drawn("tr_smoke", 1, 4, lambda d, im: d.line([(0, 0), (0, 3)], fill=(120, 120, 140, 255))),
                    [(t, x, y - chh / 2 - 2), (t + 2.0, x + 1, 2)], z=12)
    s.windows = [(0.0, end)]


def lamp_room(s):
    c = s.cues
    end = c.duration - 0.2
    W, H = s.W, s.H
    ch = choruses(s)
    s.pic(sky(s, "tr_w3room", (34, 50, 34), (70, 48, 24)), 0.4, end, W / 2, H / 2, fade_in=1.5, fade_out=2.0, z=1)
    lamp = art_big(s, "lamp", 1.0)              # the taller lamp fits above the phone at 1x
    lw, lh = s.size(lamp)
    three = times(s, "three")
    ly = H - 13 - lh / 2
    if three:                              # 3:30: the clock takes the lamp's place for a few seconds
        t = three[0]
        s.show(lamp, 0.8, t - 0.3, W / 2, ly, enter="fade", enter_s=1.5, exit="fade", exit_s=0.3, z=8)
        s.show(art(s, "clock"), t - 0.2, t + 5.0, W / 2, ly, enter="pop", exit="fade", z=14)
        s.show(lamp, t + 5.0, end, W / 2, ly, enter="fade", enter_s=0.5, exit="fade", exit_s=2.0, z=8)
    else:
        s.show(lamp, 0.8, end, W / 2, ly, enter="fade", enter_s=1.5, exit="fade", exit_s=2.0, z=8)
    ph = art(s, "phone")
    pw, phh = s.size(ph)
    py = H - 1 - phh / 2
    rings = []
    for t in times(s, "telephone"):
        rings += c.beats_in(t, t + 5)
    for h in ch:
        for t in h["thunder"][:2]:
            rings += c.beats_in(t, t + 2)
    rings = sorted(set(round(t, 3) for t in rings))
    s.show(ph, 1.0, end, W / 2, py, enter="fade", enter_s=1.5, exit="fade", exit_s=2.0, hits=rings, amp=2, z=10)
    for t in rings[::2]:
        s.ring(t, W / 2, py, AMBER, r=9, width=1, dur=0.35, z=12)
    for t in [t for h in ch for t in h["strike"]]:
        s.wash(t, t + 0.12, (200, 200, 255), z=20, fade_out=0.1)
    s.windows = [(0.0, end)]


def front_window(s):
    c = s.cues
    end = c.duration - 0.2
    W, H0 = s.W, 27
    oy = (s.H - H0) / 2                    # a taller window (prod 28x41): centre the 27-row stage
    ch = choruses(s)
    s.pic(sky(s, "tr_seedsky", (4, 4, 20), (34, 30, 70), h=s.H), 0.4, end - 22, W / 2, s.H / 2, fade_in=1.5, z=1)
    s.pic(sky(s, "tr_seeddawn", (30, 30, 80), (120, 90, 110), h=s.H), end - 22, end, W / 2, s.H / 2, fade_in=6.0,
          fade_out=2.0, z=1)
    city = skyline(s, W, 12, lit=0.08, key="tr_seedcity")
    s.pic(city, 0.4, end, W / 2, oy + H0 - 6, fade_in=1.5, fade_out=2.0, z=4)
    rainfall(s, 0.4, end - 20, n=14, z=6)
    rainfall(s, end - 20, end - 4, n=4, z=6)

    def frame(d, im):
        d.rectangle([0, 0, W - 1, s.H - 1], outline=(110, 80, 40, 255))
        d.line([(W // 2, 0), (W // 2, s.H - 1)], fill=(110, 80, 40, 255))
        d.line([(0, s.H // 2), (W - 1, s.H // 2)], fill=(110, 80, 40, 255))
    s.pic(s.drawn(f"tr_seedframe{W}x{s.H}", W, s.H, frame), 0.4, end, W / 2, s.H / 2, fade_in=1.5, fade_out=2.0, z=20)
    cracks = json.loads(CRACKS.read_text()) if CRACKS.exists() else []
    hits = sorted(cracks + [t for h in ch for t in h["thunder"] + h["strike"]] + times(s, "flashes"))
    for k, t in enumerate(hits):
        b_ = bolt_path(s, 7, int(H0 * 0.6), seed=100 + k)
        x = (6, 21, 13)[k % 3]
        s.pic(b_, t, t + 0.12, x, oy + H0 * 0.3, z=8)
        s.pic(b_, t + 0.18, t + 0.4, x, oy + H0 * 0.3, fade_out=0.2, z=8)
        s.wash(t, t + 0.1, (150, 150, 220), z=2, fade_out=0.08)
    drive = times(s, "drive")
    if drive:                             # headlights sweep across the room as he pulls in
        t = drive[0]
        s.sweep(t - 0.6, t + 0.8, (255, 240, 190), "right", z=15)
        s.sweep(t + 0.8, t + 1.8, (180, 160, 120), "right", z=15)
    s.windows = [(0.0, end)]


def build(s):
    m = model_arg()
    if s.W == 13 or "Upper-1" in m:
        candle_window(s)
    elif s.W == 17 or "Upper-3" in m:
        lamp_room(s)
    else:
        front_window(s)

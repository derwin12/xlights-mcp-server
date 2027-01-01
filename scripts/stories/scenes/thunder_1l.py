"""'The Thunder Rolls' - Matrix - 1L (48x32) while Garth isn't singing (the drawn face sings the rest).

    python matrix_scenes.py stories/scenes/thunder_1l.py SEQ --model "Matrix - 1L" --size 48x32 --overlay --out SEQ

--overlay clears the face / its background inside each window, so the face only shows while he sings.
  intro     the living-room window at night: rain runs down the glass, the lamp glows, lightning on the thunder cracks
  break 1   candles in the window (the video), flickering, rain outside
  chorus    gaps: a bolt and a white flash
  break 2   the band in the rain (the video's stage): the guitar under a blue spotlight, rain
  outro     the guitar again, then the black hat, the rain easing, fading with the song
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from thunder_common import (guitar_scene, violin_scene, AMBER, INDIGO, STEEL, VIOLET, WHITE, art, art_big, bolt_path, rainfall,  # noqa: E402
                            sky)

PREFIX = "thunder_1l"
G_INTRO = (0.4, 17.6)
G_BREAK1 = [(42.1, 46.2), (49.0, 53.5)]     # the face sings the second hook line between
G_SHORT = [(78.5, 82.9), (144.4, 148.7), (150.7, 154.8)]
G_BREAK2 = (108.2, 119.2)
G_END = 177.1
CRACKS = Path(__file__).with_name("thunder_cracks.json")


def window_frame(s, w, h, key="tr_1lwin"):
    """A four-pane window frame (transparent panes)."""
    def draw(d, im):
        d.rectangle([0, 0, w - 1, h - 1], outline=(150, 110, 60, 255))
        d.rectangle([1, 1, w - 2, h - 2], outline=(110, 80, 40, 255))
        d.line([(w // 2, 1), (w // 2, h - 2)], fill=(150, 110, 60, 255))
        d.line([(1, h // 2), (w - 2, h // 2)], fill=(150, 110, 60, 255))
    return s.drawn(f"{key}{w}x{h}", w, h, draw)


def bolt(s, t, x, seed, h=None, z=28):
    h = h or s.H - 4
    k = bolt_path(s, 9, h, seed=seed)
    s.pic(k, t, t + 0.12, x, h / 2, z=z)
    s.pic(k, t + 0.18, t + 0.4, x, h / 2, fade_out=0.2, z=z)
    s.wash(t, t + 0.1, (190, 190, 255), z=2, fade_out=0.08)


def band(s, a, b, hat=False):
    W, H = s.W, s.H
    s.pic(sky(s, "tr_1lstage", (4, 6, 30), (20, 40, 110)), a, b, W / 2, H / 2, fade_in=0.8, fade_out=0.8, z=1)
    def spot(d, im):
        d.polygon([(W // 2 - 3, 0), (W // 2 + 3, 0), (W // 2 + 14, H - 1), (W // 2 - 14, H - 1)],
                  fill=(40, 70, 150, 255))
    s.pic(s.drawn("tr_1lspot", W, H, spot), a, b, W / 2, H / 2, fade_in=1.0, fade_out=0.8, z=2)
    if hat:                         # the outro: the guitar strummed, then the fiddle from 3:16 (as on the trees)
        fid0 = max(a + 2, 195.5)
        guitar_scene(s, a + 0.4, fid0, W / 2 + 9, H / 2 + 3, f=0.9, tilt=50, key="tr_gtr1l")
        violin_scene(s, fid0, b, W / 2 + 6, vy=H - 11, f=1.0)
    else:
        g = art_big(s, "guitar", 2.0)
        gh = s.size(g)[1]
        s.show(g, a + 0.4, b, W / 2, H - gh / 2, enter="bottom", enter_s=0.6, exit="fade",
               exit_s=0.6, hits=s.cues.bars_in(a + 1.2, b - 0.8), amp=1, z=10)
    if hat:
        s.show(art(s, "hat"), a + 1.2, b, W / 2 - 10, 9, enter="top", enter_s=0.6, exit="fade", exit_s=1.5, z=12)
    rainfall(s, a, b, n=16, z=20)


def build(s):
    c = s.cues
    end = c.duration - 0.1
    W, H = s.W, s.H
    cracks = json.loads(CRACKS.read_text()) if CRACKS.exists() else []
    # intro: the living-room window, rain on the glass, the lamp
    a, b = G_INTRO
    s.pic(sky(s, "tr_1lnight", (4, 4, 18), (20, 24, 60)), a, b, W / 2, H / 2, fade_in=1.5, fade_out=0.5, z=1)
    rainfall(s, a + 0.5, b, n=12, z=3)
    s.pic(window_frame(s, 30, H - 2), a, b, W / 2 + 6, H / 2, fade_in=1.5, fade_out=0.5, z=6)
    lamp = art_big(s, "lamp", 1.5)
    s.show(lamp, a + 2.0, b, 8, H - s.size(lamp)[1] / 2, enter="fade", enter_s=1.5, exit="fade", exit_s=0.5, z=8)
    for k, t in enumerate(t for t in cracks if a <= t < b):
        bolt(s, t, W / 2 + 6 + (-6, 6)[k % 2], seed=k, h=H - 6, z=4)
    # break 1: candles in the window
    for a, b in G_BREAK1:
        s.pic(sky(s, "tr_1lnight", (4, 4, 18), (20, 24, 60)), a, b, W / 2, H / 2, fade_in=0.6, fade_out=0.5, z=1)
        rainfall(s, a, b, n=10, z=3)
        s.pic(window_frame(s, 40, H - 2, key="tr_1lwin2"), a, b, W / 2, H / 2, fade_in=0.6, fade_out=0.5, z=6)
        candle = art_big(s, "candle", 2.0)
        ch_ = s.size(candle)[1]
        for k, x in enumerate((W / 2 - 10, W / 2, W / 2 + 10)):
            s.show(candle, a + 0.6 + k * 0.5, b, x, H - 2 - ch_ / 2, enter="fade", enter_s=0.5, exit="fade",
                   exit_s=0.5, hits=c.beats_in(a + 1.2 + k * 0.3, b - 0.8)[k::3], amp=1, z=10)
        s.twinkle(a + 1, b, (AMBER, (255, 220, 140)), count=6, steps=20, z=9)
    # short gaps in the choruses: a bolt
    for n, (a, b) in enumerate(G_SHORT):
        s.pic(sky(s, "tr_1lstorm", (6, 4, 26), (30, 20, 70)), a, b, W / 2, H / 2, fade_in=0.3, fade_out=0.3, z=1)
        for k, t in enumerate(c.bars_in(a, b - 0.5)):
            bolt(s, t, (10, 38, 24)[(n + k) % 3], seed=20 + n * 4 + k)
        rainfall(s, a, b, n=14, z=3)
    # break 2: the band in the rain
    band(s, *G_BREAK2)
    # outro: the guitar and the hat, the rain easing
    band(s, G_END, end, hat=True)
    for k, t in enumerate(t for t in cracks if G_END <= t < end):
        bolt(s, t, 10, seed=40 + k)
    s.windows = [G_INTRO, *G_BREAK1, *G_SHORT, G_BREAK2, (G_END, c.duration)]

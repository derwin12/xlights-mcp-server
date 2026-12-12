"""Pitbull 'Fireball' - left upper window (Window Frame-Upper-1 Matrix, 13x27): the speakeasy bar.

    python matrix_scenes.py stories/scenes/fireball_window_bar.py F:/ShowFolderQA/Pitbull-Fireball.xsq \
        --model "Window Frame-Upper-1 Matrix" --size 13x27 --out ...

Verse 1 'we gon drink drinks and take shots': a row of shot glasses stacks up, one per 'shot'/'drink' beat, then each
lights on 'fire'. Hooks: a flaming shot - the flame flickers per beat on top of the glass, rings on 'fireball'.
Variety: verse 2 'I saw, I came, I conquered' is a martini glass in a spotlight with bubbles; verse 3 and the bridge
are a microphone in the spotlight with notes on the beats. The end: the last flame burns down to a gold ember.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fireball_common import (AMBER, CREAM, DEEP, EMBER, GOLD, GREEN, NIGHT, RED, WHITE, art, choruses,  # noqa: E402
                             fire_words, times, verses)

PREFIX = "fb_window_bar"
CX = 6


def spot(s, a, b):
    def draw(d, im):
        d.polygon([(5, 0), (7, 0), (12, 26), (0, 26)], fill=(36, 22, 8, 255))
    s.pic(s.drawn("spot13", 13, 27, draw), a, b, CX, 13, fade_in=0.5, fade_out=0.5, z=2)


def flaming_shot(s, a, b, y=20):
    s.show(art(s, "shot"), a, b, CX, y, enter="fade", enter_s=0.4, exit="fade", exit_s=0.4, z=20)
    fl = [art(s, "flame"), art(s, "flame2")]
    beats = [a] + s.cues.beats_in(a + 0.1, b - 0.1) + [b]
    for i, (p, q) in enumerate(zip(beats, beats[1:])):
        s.pic(fl[i % 2], p, q, CX, y - 6, z=22)


def build(s):
    c = s.cues
    end = c.duration - 0.2
    ch = choruses(s)
    vs = verses(s)
    s.wash(0, end, NIGHT, z=0)
    # verse 1: shots line up, light on 'fire'
    a, b = vs[0]
    spot(s, a, b)
    shots = [t for t in c.beats_in(15.4, 18.0)][:3] or [15.5, 16.5, 17.5]
    for i, t in enumerate(shots):
        x = (2, 6, 10)[i]
        s.show(art(s, "shot"), t, b, x + 0.5, 22, enter="top", enter_s=0.25, exit="fade", exit_s=0.3, z=20)
    lit = [t for t in fire_words(s, 17.5, b)]
    fl = [art(s, "flame"), art(s, "flame2")]
    for i, t in enumerate(lit[:3]):
        x = (2, 6, 10)[i]
        for j, tt in enumerate([t] + c.beats_in(t + 0.1, b - 0.2)):
            nx = (c.beats_in(tt + 0.1, b) or [b])[0]
            s.pic(fl[(i + j) % 2], tt, nx, x + 0.5, 16, z=22)
    for t in times(s, "baby", a, b)[::3]:
        s.show(art(s, "heart"), t, t + 0.5, CX + 0.5, 6, enter="pop", enter_s=0.1, exit="fade", exit_s=0.2, z=26)
    # hooks: the flaming shot
    for h in ch:
        flaming_shot(s, h["a"], h["z"])
        for t in h["balls"]:
            s.ring(t, CX, 14, (GOLD, RED, GREEN)[int(t) % 3], r=12, width=2, dur=0.6)
            s.wash(t, t + 0.2, EMBER, z=5, fade_out=0.15)
        for t in h["flames"]:
            s.show(s.word("HOT", GOLD, font=6, shade=DEEP), t, t + 1.5, CX + 0.5, 5, enter="top", z=30)
    # verse 2: martini in the spotlight
    a, b = vs[1]
    spot(s, a, b)
    s.show(art(s, "martini"), a, b, CX + 0.5, 18, enter="fade", enter_s=0.5, exit="fade", exit_s=0.4, z=20)
    bub = s.drawn("bubble", 1, 1, lambda d, im: d.point((0, 0), fill=(255, 240, 170, 255)))
    for k, t in enumerate(c.beats_in(a, b - 1.2)):
        x = CX + (-2, 0, 2, 1)[k % 4]
        s.glide(bub, [(t, x, 16), (t + 1.2, x, 2)], z=22)
    # verse 3, bridge, outro: the mic
    for a, b in vs[2:4]:
        spot(s, a, b)
        s.show(art(s, "mic"), a, b, CX + 0.5, 18, enter="fade", enter_s=0.5, exit="fade", exit_s=0.4,
               hits=c.bars_in(a + 0.5, b), amp=1, z=20)
        for k, t in enumerate(c.beats_in(a, b - 1.6)[::2]):
            x = CX + (-3, 3)[k % 2]
            s.glide(art(s, "note"), [(t, x, 12), (t + 1.6, x + (1, -1)[k % 2], -3)], z=24)
    # outro: the last flame burns down to an ember
    a, b = vs[4]
    flaming_shot(s, a, b - 2.5)
    s.show(s.drawn("ember", 3, 1, lambda d, im: d.line([(0, 0), (2, 0)], fill=AMBER + (255,))), b - 2.5, end,
           CX + 0.5, 14, enter="fade", exit="fade", exit_s=1.5, z=22)
    s.twinkle(a, end, (GOLD, CREAM, WHITE), count=4, z=4)
    s.windows = [(0.0, end)]

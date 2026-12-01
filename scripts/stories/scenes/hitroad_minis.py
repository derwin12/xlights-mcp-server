"""Hit The Road Jack - dual story on Matrix-mini-left + Matrix-mini-right (25x24 each, one stage): the break-up.

    python matrix_scenes.py stories/scenes/hitroad_minis.py F:/ShowFolderQA/2WEI-Hit-The-Road-Jack.xsq \
        --model "Matrix-mini-left,Matrix-mini-right" --out ...

She (black finger waves, rose, red dress) is in the left window, Jack (hat, coat, suitcase) in the right; the wall
between them is the gap things fly across. A new scene each part of the song (user: one scene all song gets old):
  intro       she points him out (hops on the beats); on 'back' a broken heart crosses the wall to him
  hook 1      his suitcase, hat and shoes fly across the wall from her side on each 'hit'
  verse 2     he begs: hearts float from him to her and come back broken; 'what'd you say?' = a '?' over him,
              'hit it' / 'hey' = she dances
  hook 2      he walks out of his window to the right on 'hit the road', comes back each time ('jack')
  break       she dances alone (rose petals), his window is empty with the moon
  hook 3      'no more': she swats each heart he throws back; NO / MORE on the two windows
  verse 4     he peeks in from the edge, she points again
  end         he walks off with the suitcase for good; she waves, a gold star over her
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from hitroad_common import CREAM, DEEP, EMBER, GOLD, NIGHT, RED, WHITE, art, choruses, times, verses  # noqa: E402

PREFIX = "hr_minis"
L, R = "Matrix-mini-left", "Matrix-mini-right"


def build(s):
    c = s.cues
    end = c.duration - 0.2
    ch = choruses(s)
    vs = verses(s)
    lx, ly = s.center(L)
    rx, ry = s.center(R)
    y = ly + 3
    for m in (L, R):
        s.on(m).wash(0, end, NIGHT, z=0, fade_in=2, fade_out=2)
        s.on(m).twinkle(0, end, (WHITE, CREAM), count=3, z=2)
    her, jack = art(s, "her", flip=True), art(s, "jack")
    hx, jx = lx - 2, rx + 2
    mid = (lx + rx) / 2

    def across(key, t, x0, x1, dur=1.4, lift=12, z=25):
        s.glide(key, [(t, x0, y - 6), (t + dur / 2, (x0 + x1) / 2, y - lift), (t + dur, x1, y - 6)], z=z)

    def her_on(a, b, hits=()):
        s.show(her, a, b, hx, y, enter="fade", enter_s=0.4, exit="fade", exit_s=0.3, hits=hits, amp=1, z=20)

    def jack_on(a, b, hits=(), enter="fade"):
        s.show(jack, a, b, jx, y, enter=enter, enter_s=0.5, exit="fade", exit_s=0.3, hits=hits, amp=1, z=20)

    # intro
    a, b = vs[0]
    her_on(a, b, c.bars_in(a + 1, b))
    jack_on(a, b, c.bars_in(a + 1, b)[1::2])
    for t in times(s, "back", a, b):
        across(art(s, "heart_broken"), t, hx + 6, jx - 5)
    # hook 1: his things fly out
    h = ch[0]
    her_on(h["a"], h["z"], h["hits"])
    jack_on(h["a"], h["z"], h["jacks"])
    things = ["suitcase_s", "jack_s", "suitcase_s", "heart_broken"]
    for k, t in enumerate(h["hits"]):
        across(art(s, things[k % 4]), t, hx + 6, jx - 6 + (k % 3) * 2)
    s.ring(h["a"] + 0.2, mid, y - 8, EMBER, r=18, width=2, dur=0.6)
    # verse 2: he begs
    a, b = vs[1]
    her_on(a, b, c.bars_in(a + 1, b))
    jack_on(a, b, c.beats_in(a + 1, b)[::2])
    bars = c.bars_in(a + 1, b - 3)[::2]
    for t in bars:
        across(art(s, "heart"), t, jx - 6, hx + 6, dur=1.2)
        across(art(s, "heart_broken"), t + 1.4, hx + 6, jx - 6, dur=1.2)
    for t in times(s, "what", a, b):
        s.show(s.word("?", GOLD, font=6, shade=RED), t, t + 2.0, jx, y - 10, enter="pop", exit="fade", z=30)
    for t in times(s, "hit", a, b) + times(s, "hey", a, b):
        s.on(L).ring(t, hx, y, GOLD, r=14, width=2, dur=0.6)
    # hook 2: he walks off right and keeps coming back
    h = ch[1]
    her_on(h["a"], h["z"], c.beats_in(h["a"], h["z"])[::2])
    gone = h["hits"] + [h["z"]]
    t = h["a"]
    for g in gone:
        if g - t > 0.8:
            s.glide(jack, [(t, rx + 16, y), (t + 0.6, jx, y), (g, jx, y)], z=20)
        s.glide(jack, [(g, jx, y), (g + 0.6, rx + 16, y)], z=20)
        t = g + 0.9
    for t in h["jacks"]:
        s.on(R).ring(t, rx, y, RED, r=14, width=2, dur=0.5)
    # the break: she dances alone, the moon in his empty window
    a, b = vs[2]
    s.show(her, a, b, hx, y, enter="fade", hits=c.beats_in(a + 0.5, b), amp=2, exit="fade", z=20)
    s.show(art(s, "moon"), a, b, rx, ly - 4, enter="top", exit="fade", z=18)
    for t in c.bars_in(a + 0.5, b - 1):
        s.glide(art(s, "rose"), [(t, hx + 5, y - 9), (t + 1.6, hx + 9, y + 6)], z=24)
    # hook 3: 'no more' - she swats back each heart he throws
    h = ch[2]
    her_on(h["a"], h["z"], h["mores"])
    jack_on(h["a"], h["z"], h["jacks"])
    for t in c.bars_in(h["a"] + 0.5, h["z"] - 2):
        across(art(s, "heart_s"), t, jx - 6, hx + 5, dur=0.9, lift=8)
        across(art(s, "heart_broken"), t + 0.9, hx + 5, jx - 6, dur=0.9, lift=4)
    no, more = s.word("NO", WHITE, font=6, shade=RED), s.word("MORE", GOLD, font=6, shade=DEEP)
    for t in h["mores"]:
        s.pic(no, t - 0.3, t + 0.6, lx, ly - 8, z=30)
        s.pic(more, t, t + 0.8, rx, ly - 8, z=30)
    # verse 4: he peeks in from the edge
    a, b = vs[3]
    her_on(a, b, c.bars_in(a + 0.5, b))
    for t in c.bars_in(a + 0.5, b - 1)[::2]:
        s.glide(jack, [(t, rx + 16, y), (t + 0.5, rx + 8, y), (t + 1.2, rx + 8, y), (t + 1.6, rx + 16, y)], z=20)
    # the big ending (hook 4) and the end: he walks off for good, she waves
    h = ch[3]
    her_on(h["a"], end, c.beats_in(h["a"], end)[::2])
    s.glide(jack, [(h["a"], jx, y), (h["z"] - 4, jx, y), (end - 1.0, rx + 18, y)], z=20)
    s.glide(art(s, "suitcase_s"), [(h["a"], jx + 5, y + 3), (h["z"] - 4, jx + 5, y + 3), (end - 1.0, rx + 23, y + 3)],
            z=21)
    for t in c.bars_in(h["a"], h["z"]):
        s.on(L).ring(t, hx, y, (GOLD, EMBER)[int(t) % 2], r=14, width=2, dur=0.6)
    s.show(art(s, "star_s"), h["z"] - 2, end, hx, ly - 9, enter="pop", z=26)
    s.on(L).twinkle(h["z"] - 2, end, (GOLD, WHITE), count=8, z=4)

"""Hit The Road Jack - left upper window (13x27): her front door.

    python matrix_scenes.py stories/scenes/hitroad_window_door.py F:/ShowFolderQA/2WEI-Hit-The-Road-Jack.xsq \
        --model "Window Frame-Upper-1 Matrix" --size 13x27 --out ...

Verses: the closed door under a porch light that flickers now and then. On every 'back' ('don't you come back') the
door swings open (warm light) and SLAMS on the next beat - white flash, the door jumps. Hook runs: the door stands
open, a suitcase flies out on each 'hit', a red ring on each 'jack'. Variety (user): the second half of verse 2
('what'd you say / hit it / hey') is the telephone ringing off the hook (she won't answer: rings and a '!' on the bars), the instrumental break is a clock ticking down
(time to go). The end: the door shuts for good, the porch light goes out.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from hitroad_common import CREAM, EMBER, GOLD, NIGHT, RED, WHITE, art, choruses, times, verses  # noqa: E402
from opalite_alt import carve  # noqa: E402

PREFIX = "hr_window_door"
CX, DY = 6, 16


def build(s):
    c = s.cues
    end = c.duration - 0.2
    ch = choruses(s)
    vs = verses(s)
    s.wash(0, end, NIGHT, z=0, fade_in=2, fade_out=2)
    closed, opened = art(s, "door_closed"), art(s, "door_open")
    light = art(s, "porch_light")
    # door state over the song: list of (t, open?)
    events = [(0.3, False)]
    for a, b in vs:
        for t in times(s, "back", a, b):
            events += [(t - 0.6, True), (t, False)]
    for h in ch:
        events += [(h["a"], True), (h["z"], False)]
    events.sort()
    slams = []
    for (p, op), (q, _) in zip(events, events[1:] + [(end - 3.0, False)]):
        if q - p < 0.1:
            continue
        s.pic(opened if op else closed, p, q, CX, DY, z=20)
        if not op and p > 1:
            slams.append(p)
    s.pic(closed, end - 3.0, end, CX, DY, fade_out=1.0, z=20)
    for t in slams:
        s.wash(t, t + 0.2, WHITE, z=40, fade_out=0.15)
        s.pic(closed, t, t + 0.12, CX, DY - 1, z=21)
    # porch light: on, flickering on some bars, out at the end
    s.pic(light, 0.3, end - 2.0, CX, 2, fade_in=1.0, z=22)
    for k, b in enumerate(c.bars_in(1, end - 3)):
        if k % 5 == 3:
            s.wash(b, b + 0.12, (0, 0, 0), z=23)
    s.twinkle(0, end, (WHITE, CREAM), count=2, z=1)
    for h in ch:                                     # hook runs: suitcases fly out
        for k, t in enumerate(h["hits"]):
            s.glide(art(s, "suitcase_s"), [(t, CX, DY), (t + 0.6, (14, -2)[k % 2], DY - 9)], z=26)
        for t in h["jacks"]:
            s.ring(t, CX, DY, RED, r=10, width=1, dur=0.5)
        s.twinkle(h["a"], h["z"], (GOLD, EMBER, WHITE), count=5, z=3)

    # variety: verse 2 = the telephone, the instrumental break = the clock
    wins = [(max(vs[1][0], 67.5), vs[1][1]), vs[2]]
    carve(s, wins)
    a, b = wins[0]
    s.wash(a, b, (14, 6, 18), z=0, fade_in=0.4, fade_out=0.4)
    s.show(art(s, "phone"), a, b, CX, 18, enter="fade", hits=c.beats_in(a + 0.5, b - 0.5)[::2], amp=1, z=20)
    bang = s.word("!", GOLD, font=6, shade=RED)
    for k, t in enumerate(c.bars_in(a + 0.5, b - 1)):            # it rings and rings
        s.ring(t, CX, 18, GOLD, r=9, width=1, dur=0.5)
        s.pic(bang, t, t + 0.8, (3, 9)[k % 2], 7, z=24)
    for t in times(s, "back", a, b):
        s.wash(t, t + 0.2, WHITE, z=40, fade_out=0.15)
    a, b = wins[1]
    s.wash(a, b, (6, 6, 16), z=0, fade_in=0.4, fade_out=0.4)
    s.show(art(s, "clock"), a, b, CX, 13, enter="fade", z=20)
    hand = [s.drawn(f"hand{k}", 3, 3, lambda d, im, k=k: d.point([(1, 1), [(1, 0), (2, 1), (1, 2), (0, 1)][k]],
                                                                  fill=(255, 60, 40, 255))) for k in range(4)]
    s.flash(hand, c.beats_in(a + 0.3, b), CX, 13, z=22, end=b)
    for t in times(s, "what", a, b) + times(s, "hit", a, b) + times(s, "hey", a, b):
        s.ring(t, CX, 13, EMBER, r=9, width=1, dur=0.5)

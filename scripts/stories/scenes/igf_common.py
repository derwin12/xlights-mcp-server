"""Shared timing, colours and helpers for The Black Eyed Peas 'I Gotta Feeling (Edit)' (243.3 s after the trim, 129 BPM).

Production: E:/2023/ShowFolder3D/Black Eyed Peas - I Gotta Feeling (2026).xsq
(ShowFolderAI build: Black-Eyed-Peas-I-Gotta-Feeling.xsq). The user chose the band's own 'Edit' upload (2026-12-18)
over the 186 s 'short version' first used (that build is kept as Black-Eyed-Peas-I-Gotta-Feeling-Short.*). No video:
the upload's picture is a still. The story is ONE NIGHT OUT, told across both garage doors (igf_garage.py) with
every other prop its own piece of the night (user picked: weekday countdown, toast + cups, the good-night sky, the
blacklight dance room - the last from the long official video's UV party scene).

Parts (phrases + bars; the build used SongWork/Black-Eyed-Peas-I-Gotta-Feeling/sections.json = these):
  intro (soft vocal intro from 14 s) 0-32.2, hook 1 -46.8, verse 1 (live it up / have a ball / toast) -90.5,
  chant 1 -106.5, hook 2 -135.1, verse 2 (toast) -165.5, chant 2 -179.8, rap -195.0, weekday bridge -211.0,
  final hook -239.7, end -243.3 (trimmed: the upload runs 4 s of silence after the music).
"""

from __future__ import annotations

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from song_palette import load as _load_palette  # noqa: E402

BPM = 129
BEAT = 60 / BPM
INTRO = (0.0, 32.2)
HOOKS = [(32.2, 46.8), (106.5, 135.1), (211.0, 239.7)]
VERSE1 = (46.8, 90.5)
VERSE1A = (46.8, 60.4)                  # 'live it up': the limo
VERSE1B = (60.4, 90.5)                  # 'have a ball' + the first toast
CHANT1 = (90.5, 106.5)
VERSE2 = (135.1, 165.5)
CHANT2 = (165.5, 179.8)
RAP = (179.8, 195.0)
DAYS = (195.0, 211.0)
END = (239.7, 243.3)
CHANTS = [CHANT1, CHANT2, RAP]           # the blacklight dance room
SPANS = HOOKS

# colours (the story.json's: electric green, blacklight cyan / magenta / UV, Christmas red / green, gold)
NEON, CYAN, MAGENTA, UV = (57, 255, 20), (0, 229, 255), (255, 31, 180), (106, 32, 255)
NAVY, RED, GREEN, GOLD = (10, 20, 80), (224, 16, 42), (24, 184, 72), (255, 200, 60)
WHITE, CREAM, SILVER, MOON = (255, 255, 255), (255, 244, 224), (200, 208, 216), (255, 240, 190)
NIGHT, DEEP, STAGE = (4, 6, 24), (12, 8, 40), (6, 6, 20)
# names the copied generic prop scripts expect
HIVIS, ORANGE, PINK, PURPLE, BLUE = NEON, GOLD, MAGENTA, UV, (30, 100, 255)

DAY_NAMES = ["MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN"]


def rnd(t, salt=0):
    v = math.sin(t * 12.9898 + salt * 78.233) * 43758.5453
    return v - math.floor(v)


def times(s, prefix, t0=0.0, t1=1e9):
    return [t for w, t, _ in s.cues.words if w.lower().strip("'\".,!?").startswith(prefix) and t0 <= t < t1]


def nights(s, t0=0.0, t1=1e9):
    """Every sung 'night' (the hook word)."""
    return times(s, "night", t0, t1)


def doits(s, t0=0.0, t1=1e9):
    """The 'let's' of every 'let's do it'."""
    return times(s, "let", t0, t1)


def days(s):
    """[(t, 'MON'...)] - the weekday names sung in the bridge, in order (falls back to one per bar)."""
    keys = {"mon": "MON", "tue": "TUE", "wed": "WED", "thu": "THU", "fri": "FRI", "sat": "SAT", "sun": "SUN"}
    out = []
    for w, t, _ in s.cues.words:
        if DAYS[0] - 0.5 <= t < DAYS[1]:
            k = keys.get(w.lower()[:3])
            if k and w.lower().endswith("day"):
                out.append((t, k))
    if len(out) < 4:
        bars = s.cues.bars_in(*DAYS)
        out = [(bars[i], d) for i, d in enumerate(DAY_NAMES) if i < len(bars)]
    return out


def cups(s):
    """The toast moments in verse 1's second half and verse 2: 'cup' / 'tov' / 'chaim' (one per 2 s at most;
    falls back to two bars of verse 2)."""
    out = []
    for a, b in (VERSE1B, VERSE2):
        for t in sorted(times(s, "cup", a, b) + times(s, "tov", a, b) + times(s, "chaim", a, b)):
            if not out or t - out[-1] > 2.0:
                out.append(t)
    return out or s.cues.bars_in(*VERSE2)[3:7:2]


def choruses(s):
    """The hook sections with the key names the copied generic prop scripts expect."""
    c = s.cues
    out = []
    for a, z in HOOKS:
        z = min(z, c.duration - 1.0)
        bars = c.bars_in(a, z) or [a]
        ns = nights(s, a, z) or bars[::2]
        onyx = bars[min(2, len(bars) - 1)]
        opal1 = bars[len(bars) // 2]
        sky2 = bars[max(0, len(bars) - 2)]
        out.append(dict(a=a, z=z, words=ns, happy=ns, rounds=ns, merry=ns[::2], hits=ns, lightning=a, onyx=onyx,
                        sky1=onyx + 1.0, opal1=opal1, sky2=sky2, opal2=min(sky2 + 1.2, z - 0.3), sunshine=None,
                        sleepless=None))
    return out


def runs(s):
    return [(d["a"], d["z"]) for d in choruses(s)]


def verses(s):
    pts = [0.0] + [x for ab in HOOKS for x in ab] + [s.cues.duration]
    return [(pts[i], pts[i + 1]) for i in range(0, len(pts) - 1, 2) if pts[i + 1] - pts[i] > 1]


def pops(s, t0=0.0, t1=1e9):
    return nights(s, t0, t1)


def part(t):
    """The part name at t: intro / hook / verse / chant / rap / days / end."""
    for name, (a, b) in (("intro", INTRO), ("verse", VERSE1), ("chant", CHANT1), ("verse", VERSE2),
                         ("chant", CHANT2), ("rap", RAP), ("days", DAYS), ("end", END)):
        if a <= t < b:
            return name
    return "hook"


PALETTE = _load_palette("F:/ShowFolderAI/Black-Eyed-Peas-I-Gotta-Feeling.story.json")


if __name__ == "__main__":     # python igf_common.py SEQ -> the hook words found
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    from matrix_scenes import Cues

    class _S:
        pass
    _s = _S()
    _s.cues = Cues.from_xsq(Path(sys.argv[1]))
    print("nights", [round(t, 2) for t in nights(_s)])
    print("days", [(round(t, 2), d) for t, d in days(_s)])
    print("cups", [round(t, 2) for t in cups(_s)])
    print("doits", len(doits(_s)))

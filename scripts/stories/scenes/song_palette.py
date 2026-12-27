"""The song's own colour story for the shared prop scripts (star, poles, spheres, canes, presents, tree layers,
display shockwaves) - user 2026-12-04: the copied prop scripts kept Opalite's / Christmas colours (red / green /
gold, teal / pink / lavender) whatever the song, so every hook looked alike. They now read <name>.story.json, the
same file song_to_package / enhance_layout colour the house with.

    from song_palette import load
    P = load("F:/ShowFolderAI/<Artist>-<Song>.story.json")
    P.verse4         4 colours for verse washes / spirals (verse + pre colours, most saturated first, no white)
    P.verse_pairs    4 pairs for verse two-colour effects
    P.chorus_sets    3 tuples for the 1st / 2nd / later hook runs (chorusA, chorusB, peak megatree colours)
    P.chorus_pairs   3 pairs (the first two of each set, white allowed as the partner)
    P.burst          up to 5 distinct colours from the whole story, for the big hook bursts
    P.glow           the warm finale / highlight colour (first colour of the peak, else chorusA)
    P.sig            the song's signature: its most-used chorus colour that is not white
    P.twinkle(sec)   (white, sparkle colour of that section, + 1-2 of its colours) for twinkles

A missing file falls back to the old Christmas set, so older songs behave as before.
"""

import colorsys
import json
import sys
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from local_paths import local  # noqa: E402

WHITE = (255, 255, 255)
_FALLBACK = {
    "verse": {"megatree": ["#FFC020", "#FF1020", "#20B0FF"]},
    "chorusA": {"megatree": ["#FF1020", "#00C040", "#FFFFFF"]},
    "chorusB": {"megatree": ["#00C040", "#FFC020", "#FF1020"]},
    "peak": {"megatree": ["#FFFFFF", "#FFC020", "#FF1020"]},
}
_ROLES = ("megatree", "trees", "arches", "outline", "flood", "stars", "icicles", "topper")


def _rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def _sat(c):
    _, l, s = colorsys.rgb_to_hls(*(v / 255 for v in c))
    return s if l < 0.8 else 0.0          # cream / ice read as white on LEDs


def _whiteish(c):
    return _sat(c) < 0.3


def _close(a, b, tol=40):
    return sum(abs(x - y) for x, y in zip(a, b)) < tol


def _uniq(cols):
    out = []
    for c in cols:
        if not any(_close(c, o) for o in out):
            out.append(c)
    return out


@dataclass
class SongPalette:
    story: dict
    verse4: list = field(default_factory=list)
    verse_pairs: list = field(default_factory=list)
    chorus_sets: list = field(default_factory=list)
    chorus_pairs: list = field(default_factory=list)
    burst: tuple = ()
    glow: tuple = WHITE
    sig: tuple = WHITE

    def section(self, sec):
        roles = self.story.get(sec) or {}
        return [_rgb(h) for r in _ROLES for h in roles.get(r, []) if isinstance(h, str)]

    def twinkle(self, sec="verse"):
        sp = (self.story.get("sparkle") or {}).get(sec)
        cols = _uniq([c for c in self.section(sec) if not _whiteish(c)])[:2]
        return tuple(_uniq([WHITE] + ([_rgb(sp)] if sp else []) + cols))


def load(path):
    p = local(path)                                                  # songs name the author's folder; look in this computer's
    story = json.loads(p.read_text()) if p.exists() else _FALLBACK
    P = SongPalette(story)

    def mega(sec):
        return [_rgb(h) for h in (story.get(sec) or {}).get("megatree", [])]

    verse = _uniq([c for c in P.section("verse") + P.section("pre") if not _whiteish(c)])
    verse.sort(key=_sat, reverse=True)
    allc = _uniq([c for sec in story if sec != "sparkle" for c in P.section(sec) if not _whiteish(c)])
    while len(verse) < 4:
        verse.append((allc + [WHITE])[len(verse) % max(1, len(allc))] if allc else WHITE)
    P.verse4 = verse[:4]
    v = P.verse4
    P.verse_pairs = [(v[0], v[1]), (v[2], v[3]), (v[1], WHITE), (v[0], v[2])]

    sets = []
    for sec in ("chorusA", "chorusB", "peak"):
        m = _uniq(mega(sec)) or (sets[-1] if sets else [WHITE])
        sets.append(tuple(m))
    P.chorus_sets = sets
    P.chorus_pairs = [tuple(s[:2]) if len(s) > 1 else (s[0], WHITE) for s in sets]

    chorus_cols = [c for sec in ("chorusA", "chorusB", "peak") for c in P.section(sec) if not _whiteish(c)]
    counts = Counter(chorus_cols)
    P.sig = counts.most_common(1)[0][0] if counts else (allc[0] if allc else WHITE)
    burst = _uniq([P.sig] + allc)[:5] or [WHITE]
    P.burst = tuple((burst * 5)[:5])               # always 5 (cycled) so scripts can index it
    pk = [c for c in mega("peak") + mega("chorusA") if not _whiteish(c)]
    P.glow = pk[0] if pk else P.sig
    return P


if __name__ == "__main__":      # python song_palette.py STORY.json - print what the prop scripts will get
    import sys
    P = load(sys.argv[1])
    hx = lambda cs: " ".join("#%02X%02X%02X" % c for c in cs)  # noqa: E731
    print("verse4      ", hx(P.verse4))
    print("chorus_sets ", " | ".join(hx(s) for s in P.chorus_sets))
    print("burst       ", hx(P.burst))
    print("glow / sig  ", hx([P.glow, P.sig]))
    print("twinkle     ", hx(P.twinkle("verse")), "|", hx(P.twinkle("chorusA")))

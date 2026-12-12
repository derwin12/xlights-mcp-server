"""Justin Bieber 'Megamix' - Matrix - 2R (48x32): the DJ deck of the megamix - each song's title up top, flipping
in as the mix moves on, a record spinning (scratched back at each change) and an equalizer jumping on the beats, the
song's own sprite popping on its hook words. Matrix - 1L (48x32, the singing face): small scenes in the gaps where
nobody sings (>= 3 s; the face is set to the sung spans).

    python matrix_scenes.py stories/scenes/bieber_matrices.py SEQ --model "Matrix - 2R" --size 48x32 --overlay --out SEQ
    python matrix_scenes.py stories/scenes/bieber_matrices.py SEQ --model "Matrix - 1L" --size 48x32 --overlay --out SEQ
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bieber_common as BC  # noqa: E402
from bieber_common import (BLOND, CYAN, MINT, NIGHT, PINK, STAGE, WHITE, XRED, YELLOW, art, disco, eq_bars,  # noqa: E402
                           record, sky, stars_bg, times)


def model_arg():
    return sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else ""


ONE_L = "1L" in model_arg()
PREFIX = "jb_mx1l" if ONE_L else "jb_mx2r"
FONT5 = set(" !'ABCDEFGHIJKLMNOPRSTUVWXY")

# the song's sprite and the words that pop it, per song (2R)
POPS = {"hook": ("star", ("strong", "fly", "alive")), "wdym": ("sign", ("mean",)), "waun": ("pin", ("where", "now")),
        "aatw": ("plane", ("world", "around")), "bab": ("balloon", ("beaut", "beat", "go")),
        "bf": ("ring", ("boyfriend", "money", "fire")), "stl": ("heart", ("love", "need", "somebody"))}
LABEL = {"hook": PINK, "wdym": BLOND, "waun": CYAN, "aatw": (40, 208, 48), "bab": (255, 148, 108), "bf": XRED,
         "stl": PINK, "outro": STAGE}


def sung_gaps(c, min_gap=3.0):
    """[(a, b)] stretches of >= min_gap s with no sung word (intro and outro included)."""
    ts = sorted((t, max(e or 0, t + 0.2)) for _, t, e in c.words)
    out, last = [], 0.3
    for a, b in ts:
        if a - last >= min_gap:
            out.append((last + 0.2, a - 0.3))
        last = max(last, b)
    if c.duration - 0.2 - last >= min_gap:
        out.append((last + 0.3, c.duration - 0.2))
    return out


def song_runs():
    """[(song, a, b)] - consecutive parts of one song merged."""
    out = []
    for name, (a, b) in BC.PARTS:
        sg = BC.SONG[name]
        if out and out[-1][0] == sg:
            out[-1] = (sg, out[-1][1], b)
        else:
            out.append((sg, a, b))
    return out


def deck(s):
    c = s.cues
    W, H = s.W, s.H
    end = c.duration - 0.2
    s.pic(sky(s, "dk", NIGHT, (30, 6, 60)), 0.3, end, W / 2, H / 2, fade_in=0.6, fade_out=1.0, z=1)
    rd = 17
    # the record spins all song, scratched back over the first 0.5 s of each song
    starts = [a for _, a, _ in song_runs()][1:]
    t, k = 0.3, 0
    while t < end - 0.05:
        t1 = min(end, t + 0.12)
        back = any(a <= t < a + 0.5 for a in starts)
        k += -3 if back else 1
        sg = BC.song_of(t)
        s.pic(record(s, rd, (k % 20) / 20, LABEL.get(sg, PINK)), t, t1, 1 + rd / 2, H - rd / 2 - 1, z=6)
        t = t1
    # equalizer on the beats
    beats = c.beats_in(0.3, end)
    for j, t in enumerate(beats):
        t1 = beats[j + 1] if j + 1 < len(beats) else end
        lv = [0.2 + 0.8 * abs(((i * 5 + j * 3) % 11) / 10 - 0.5) * 2 for i in range(7)]
        s.pic(eq_bars(s, 26, 13, lv, (CYAN, PINK, WHITE), key="deq"), t, t1, W - 14, H - 7.5, z=6)
    # the titles, flipping in at each song
    for sg, a, b in song_runs():
        a, b = max(a, 0.4), min(b, end)
        l1, l2 = BC.TITLE[sg]
        col = LABEL.get(sg, PINK)
        for j, line in enumerate((l1, l2)):
            txt = "".join(ch for ch in line if ch in FONT5).strip()
            if not txt:
                continue
            key = s.word(txt, WHITE if j == 0 else col, 1, shade=STAGE if j == 0 else (40, 10, 50), font=5)
            s.show(key, a + 0.1 * j, b - 0.05, W / 2, 4 + 7 * j, enter="top", exit="fade", exit_s=0.25, z=10)
        s.ring(a + 0.05, 1 + rd / 2, H - rd / 2 - 1, col, r=14, width=1, dur=0.5, z=12)
        if sg in POPS:
            name, words = POPS[sg]
            pops = sorted(t for w in words for t in times(s, w, a, b))
            last = -9
            for t in pops:
                if t - last < 1.6:
                    continue
                last = t
                if name == "sign":
                    BC.sign_flips(s, t, 13, 18, 26, 23, dur=1.3, z=14)
                    continue
                s.show(art(s, name, 1), t - 0.05, t + 1.3, 26, 18, enter="pop", exit="fade", exit_s=0.2, z=14)
    s.windows = [(0.0, c.duration)]


def gaps_1l(s):
    c = s.cues
    W, H = s.W, s.H
    wins = []
    for j, (a, b) in enumerate(sung_gaps(c)):
        if b - a < 1.5:
            continue
        sg = BC.song_of((a + b) / 2)
        s.pic(stars_bg(s, W, H, seed=40 + j, base=(10, 4, 28)), a, b, W / 2, H / 2, fade_in=0.3, fade_out=0.3, z=2)
        if sg == "bab":
            d = 15
            s.pic(disco(s, d, 0), a, a + 0.6, W / 2, -d, to=(W / 2, H / 2 - 2), z=8)
            for k, t in enumerate(c.beats_in(a + 0.6, b)):
                s.pic(disco(s, d, (k % 16) / 16), t, min(b, t + 0.5), W / 2, H / 2 - 2, z=8)
            s.twinkle(a, b, (PINK, CYAN, WHITE), count=10, z=4)
        elif sg == "bf":
            s.show(art(s, "rose", 2), a, b, W / 2, H / 2, enter="bottom", exit="fade", z=8)
        elif sg == "hook" and a > 100:
            rk = art(s, "rocket", 1)
            rw, rh = s.size(rk)
            s.pic(rk, a, b - 0.8, W / 2, H - rh / 2, z=8)
            s.pic(rk, b - 0.8, b, W / 2, H - rh / 2, to=(W / 2, -rh / 2), z=8)
            s.twinkle(a, b, (WHITE, YELLOW), count=8, z=4)
        else:
            s.show(art(s, "star", 2), a, b, W / 2, H / 2, enter="pop", exit="fade",
                   hits=c.beats_in(a + 0.4, b - 0.3), amp=2, z=8)
            s.twinkle(a, b, (PINK, CYAN), count=8, z=4)
        wins.append((a, b))
    s.windows = wins
    _ = (MINT,)


def build(s):
    if ONE_L:
        gaps_1l(s)
    else:
        deck(s)

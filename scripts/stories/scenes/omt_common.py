"""Shared timing, colours and helpers for Daft Punk 'One More Time' (radio edit, 236 s, 123 BPM).

Production: E:/2023/ShowFolder3D/Daft Punk - One More Time (2026).xsq (ShowFolderAI build: Daft-Punk-One-More-Time.xsq).
No video. The story: a dancing construction worker (omt_worker.py) who keeps ripping off his hi-vis vest - there is
always one more underneath - on Matrix Garage Right. Matrix Garage Left stays EMPTY for this song (user 2026-12-18).

Parts (loudness / bass, snapped to the Bars track):
  intro 0-16.1 (horns, no kick), groove -31.7, hook 1 -63.0, ride (no vocal) -78.6, hook 2 -96.1, breakdown
  (no bass) -136.2, filtered vocal -172.8, build -204.1, final hook -233.4, end -236.1 (fixed.json's last 4 phrases
  were a Whisper mishearing; replaced by the 7.8 s 'one more time / celebrate' cycle shifted on).
  The ShowFolderAI build used SongWork/Daft-Punk-One-More-Time/sections.json (these parts).
"""

from __future__ import annotations

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from song_palette import load as _load_palette  # noqa: E402

BPM = 123
BEAT = 60 / BPM
INTRO = (0.0, 16.11)
GROOVE = (16.11, 31.74)
HOOKS = [(31.74, 62.97), (78.62, 96.06), (204.1, 233.41)]      # full-band vocal sections (the 'choruses')
RIDE = (62.97, 78.62)            # full band, no vocal, between the two hooks
BREAKDOWN = (96.06, 136.23)
FILTERED = (136.23, 172.78)
BUILD = (172.78, 204.1)
END = (233.41, 236.09)
SPANS = HOOKS

# colours
HIVIS, ORANGE, SILVER = (205, 255, 20), (255, 106, 0), (200, 208, 216)
BLUE, PURPLE, PINK, GOLD = (30, 100, 255), (122, 48, 255), (255, 60, 160), (255, 200, 60)
RED, GREEN, WHITE, NAVY = (224, 16, 42), (24, 184, 72), (255, 255, 255), (20, 32, 110)
STAGE, DEEP = (6, 6, 20), (14, 10, 40)
# names the copied generic prop scripts expect
CHICK, CREAM, BUTTER, MAGENTA, CYAN = HIVIS, (255, 244, 224), HIVIS, PINK, (40, 210, 255)
TEAL, LAV, AQUA, PURPLE2, SKY, SP_ORANGE = CYAN, CREAM, WHITE, PURPLE, CREAM, ORANGE
OPAL = (HIVIS, WHITE, RED, GREEN, PINK)

# the vests in the order he wears them: each throw reveals the next; the last one (gold sequins) is the finale
VEST_ORDER = ["lime", "orange", "yellow", "pink", "green", "red", "gold", "sweater"]   # colours in use (throw_plan)


def rnd(t, salt=0):
    v = math.sin(t * 12.9898 + salt * 78.233) * 43758.5453
    return v - math.floor(v)


def times(s, prefix, t0=0.0, t1=1e9):
    return [t for w, t, _ in s.cues.words if w.lower().startswith(prefix) and t0 <= t < t1]


def omt(s, t0=0.0, t1=1e9):
    """Start of every sung 'one more time': the 'one' of a one-more-time run (falls back to 'time' - 2 beats)."""
    out = []
    ws = s.cues.words
    for i, (w, t, _) in enumerate(ws):
        if not (t0 <= t < t1) or not w.startswith("time"):
            continue
        prev = [ws[j][0] for j in range(max(0, i - 2), i)]
        if "more" in prev:
            j = max(j for j in range(max(0, i - 2), i) if ws[j][0] == "more")
            k = j - 1 if j > 0 and ws[j - 1][0] == "one" else j
            out.append(ws[k][1])
    return out


CYCLE = ["lime", "orange", "yellow", "pink", "green", "red"]


def throw_plan(s):
    """Every vest throw as (t, vest taken off, vest underneath), in order (user 2026-12-18):
      hooks 1-2   the first 'one more time' of each hook run, then one every 16 beats at most (6 at most)
      filtered    one; build: one on its first 'one more time'
      flurry      one per bar over the build's last 4 bars before the final (the pile shoots up)
      final       the gold sequins on the final's first downbeat
      sweater     the last 'one more time': he rips off the gold too - a red Christmas sweater underneath"""
    c = s.cues
    ts = []
    for a, b in HOOKS[:-1]:
        last = -99.0
        for t in omt(s, a, b) or c.bars_in(a, b)[:1]:
            if t - last >= 16 * BEAT - 0.1:
                ts.append(t)
                last = t
    ts = ts[:6]
    for a, b in (FILTERED, BUILD):
        hits = omt(s, a, b) or c.bars_in(a, b)[2:3]
        if hits:
            ts.append(hits[0])
    bb = c.bars_in(*BUILD)
    flurry = [t for t in bb[-5:-1] if all(abs(t - u) > 2.5 * BEAT for u in ts)]
    ts += flurry
    ts = sorted(ts)
    plan_, cur = [], CYCLE[0]
    for i, t in enumerate(ts):
        new = CYCLE[(i + 1) % len(CYCLE)]
        plan_.append((t, cur, new))
        cur = new
    fa = HOOKS[-1][0]
    gold_t = (c.bars_in(fa - 0.3, fa + 3) or [fa])[0]
    plan_.append((gold_t, cur, "gold"))
    last = omt(s, gold_t + 4, END[0] - 2 * BEAT)
    if last:
        plan_.append((last[-1], "gold", "sweater"))
    return plan_


def throws(s):
    return [t for t, _, _ in throw_plan(s)]


def landings(s):
    """When each thrown vest lands on the pile (the garage throw: one beat of rip, 0.75 s flight)."""
    return [t + BEAT + 0.75 for t in throws(s)]


def choruses(s):
    """The hook sections with the key names the copied generic prop scripts expect."""
    c = s.cues
    out = []
    for a, z in HOOKS:
        z = min(z, c.duration - 1.0)
        bars = c.bars_in(a, z) or [a]
        ps = omt(s, a, z) or bars
        onyx = bars[min(2, len(bars) - 1)]
        opal1 = bars[len(bars) // 2]
        sky2 = bars[max(0, len(bars) - 2)]
        out.append(dict(a=a, z=z, words=ps, happy=ps, rounds=ps, merry=ps[::2], lightning=a, onyx=onyx,
                        sky1=onyx + 1.0, opal1=opal1, sky2=sky2, opal2=min(sky2 + 1.2, z - 0.3), sunshine=None,
                        sleepless=None))
    return out


def runs(s):
    return [(d["a"], d["z"]) for d in choruses(s)]


def verses(s):
    pts = [0.0] + [x for ab in HOOKS for x in ab] + [s.cues.duration]
    return [(pts[i], pts[i + 1]) for i in range(0, len(pts) - 1, 2) if pts[i + 1] - pts[i] > 1]


def pops(s, t0=0.0, t1=1e9):
    return omt(s, t0, t1)


def clucks(s, t0=0.0, t1=1e9):
    return omt(s, t0, t1)


PALETTE = _load_palette("F:/ShowFolderAI/Daft-Punk-One-More-Time.story.json")


HOOK_MOVES = ["pump", "disco", "running", "kicks", "hands_up", "hips", "star", "pump", "disco", "kicks"]


def worker_key(s, pose, h, vest="lime", frame=0, flip=False):
    """The worker sprite as a registered picture (one per pose / height / vest / sequin frame / flip)."""
    from omt_worker import worker
    fr = frame % 3 if vest == "gold" else 0
    name = f"omt_w{h}_{pose}_{vest}_{fr}{'f' if flip else ''}"
    key = s._key(name)
    if key not in s.images:
        s.image(name, worker(pose, h, vest, frame=fr, flip=flip))
    return key


def vest_key(s, vest, h, frame=0):
    from omt_worker import vest_icon
    name = f"omt_v{h}_{vest}_{frame % 3 if vest == 'gold' else 0}"
    key = s._key(name)
    if key not in s.images:
        s.image(name, vest_icon(h, vest, frame))
    return key


def vest_at(s, t):
    """The vest the big dancer (Garage Right) wears at t - the smaller props follow it."""
    v = CYCLE[0]
    for tt, _, new in throw_plan(s):
        if t >= tt + BEAT:
            v = new
    return v


def plan(s):
    """The song's dance plan [(t0, t1, move, half-beats per pose)] shared by every dancing prop."""
    c = s.cues
    out = [(INTRO[0] + 6.5, INTRO[1], "wave", 2), (GROOVE[0], (GROOVE[0] + GROOVE[1]) / 2, "bounce", 1),
           ((GROOVE[0] + GROOVE[1]) / 2, GROOVE[1], "pump", 1)]
    for hi, (a, b) in enumerate(HOOKS[:2] + [RIDE] + HOOKS[2:]):
        bars = c.bars_in(a, b) + [b]
        for j in range(0, len(bars) - 1, 2):
            out.append((bars[j], bars[min(j + 2, len(bars) - 1)], HOOK_MOVES[(j // 2 + hi * 3) % len(HOOK_MOVES)], 1))
    out.append((BREAKDOWN[0], BREAKDOWN[1], "hips", 2))
    fb = c.bars_in(*FILTERED) + [FILTERED[1]]
    for j in range(0, len(fb) - 1, 4):
        out.append((fb[j], fb[min(j + 4, len(fb) - 1)], ("wave", "disco", "hips", "bounce")[(j // 4) % 4], 2))
    bb = c.bars_in(*BUILD) + [BUILD[1]]
    out.append((BUILD[0], bb[max(0, len(bb) - 3)], "running", 1))
    out.append((bb[max(0, len(bb) - 3)], BUILD[1], "star", 1))
    return sorted(out)


def half_beats(s, t0, t1):
    out = [t for b in s.cues.beats for t in (b, b + BEAT / 2) if t0 - 1e-3 <= t < t1]
    if not out or out[0] > t0 + 0.01:
        out.insert(0, t0)
    return out


def dance(st, s, t0, t1, x, y, h, *, vest=None, flip=False, offset=0, z=20, fade_in=0.0, fade_out=0.0,
          moves=None, skip=()):
    """Dance the shared plan between t0 and t1 at (x, y) on story / stage-part `st`: one pose per half beat
    (2 in slow parts). vest=None follows the big dancer's vest; offset shifts the pose cycle (a crew member
    a half step behind); moves = a fixed move name for the whole span instead of the plan; skip = [(a, b)] gaps."""
    from omt_worker import MOVES
    spans = [(max(a, t0), min(b, t1), mv, per) for a, b, mv, per in plan(s) if b > t0 and a < t1]
    if moves:
        spans = [(t0, t1, moves, 1)]
    filled, t = [], t0
    for a, b, mv, per in spans:
        if a > t + 0.05:
            filled.append((t, a, "bounce", 1))
        filled.append((a, b, mv, per))
        t = max(t, b)
    if t < t1 - 0.05:
        filled.append((t, t1, "bounce", 1))
    n = 0
    for a, b, mv, per in filled:
        poses = MOVES[mv]
        steps = half_beats(s, a, b)[::per]
        for i, u in enumerate(steps):
            v = steps[i + 1] if i + 1 < len(steps) else b
            if any(p - 1e-3 <= u < q for p, q in skip):
                continue
            v = min([p for p, _ in skip if u < p < v] or [v])
            vv = vest or vest_at(s, u)
            st.pic(worker_key(s, poses[(i + offset) % len(poses)], h, vv, n, flip), u, v, x, y,
                   fade_in=fade_in if u == t0 else 0, fade_out=fade_out if v >= t1 - 1e-3 else 0, z=z)
            n += 1


if __name__ == "__main__":     # python omt_common.py SEQ  -> the throw plan + the landing times for add_house_shockwaves
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    from matrix_scenes import Cues

    class _S:
        pass
    _s = _S()
    _s.cues = Cues.from_xsq(Path(sys.argv[1]))
    if "--landings" in sys.argv:
        print(",".join(f"{t:.2f}" for t in landings(_s)))
    else:
        for t, a, b in throw_plan(_s):
            print(f"{t:7.2f}  {a:>7} -> {b}")

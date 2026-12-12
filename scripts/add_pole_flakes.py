"""Snowflakes and stars on the pixel poles (Pole 1..5 = Pole N Sflake 1-3 + Pole N Star) - user 2026-11-30: "need to
map our snowflake effects to our Pixel Pole 1 thru 5 as they are groups of snowflakes ... could use shockwaves".

    python scripts/add_pole_flakes.py SEQ.xsq --chorus "104.8-128.5;..." [--palette-row "Eaves - Icicles"]

The user's own pole moves (pole_flake_moves.json, 137 E:/2023/ShowFolder3D sequences): Shockwaves on the single
snowflakes 7798 (about 0.3 s), on the stars 3286, On flashes on flakes 3171 / stars 2607. Written on the single models,
like his:
  every 2 bars a pattern UP / DOWN the pole (climb bottom -> star, fall star -> bottom, bounce, middle out, sparkle)
  and one ALONG the row (wave left -> right or right -> left, all together, odd / even alternating, outside in,
  centre out) - user 2026-12-02: "always cycling top to bottom ... add some variations". Note the layout numbers the
  flakes top-down (Sflake 1 is the top one). Verses use the gentler mixes; choruses the bigger ones, and the stars
  flash (On) on each downbeat
  after each chorus the bar ends with every flake flashing once
Colours come per bar from the palette row (the icicles' colour story suits snowflakes). Re-running replaces these
rows; run add_end_fade.py afterwards (rows are appended).
"""
import argparse
import collections
import json
import random
from pathlib import Path

from add_spinners_flakes import Writer, timing

MOVES = json.loads((Path(__file__).parent / "pole_flake_moves.json").read_text())
FLAKE_SHOCK = MOVES["Sflake|Shockwave"][0]
STAR_SHOCK = MOVES["Star|Shockwave"][0]
FLAKE_ON = "E_TEXTCTRL_Eff_On_End=0"
STAR_ON = MOVES["Star|On"][0]


# patterns up / down the pole (user 2026-12-02: "always cycling top to bottom - can we add some variations"):
# step = beats since this pole started in the block -> heights to fire (0 bottom flake .. 3 star)
VERT = {
    "climb": lambda k, r: [k % 4],                                   # bottom -> top -> star
    "fall": lambda k, r: [3 - k % 4],                                # star -> top -> bottom
    "bounce": lambda k, r: [(0, 1, 2, 3, 2, 1)[k % 6]],              # up and back down
    "middle_out": lambda k, r: ([1], [0, 2], [3], [])[k % 4],        # middle flake, top + bottom, the star, rest
    "sparkle": lambda k, r: [r.randrange(3)],                        # a random flake each beat
}
# patterns along the row of poles: the beat delay of pole n (None = this pole rests this beat)
ROW = {
    "wave_lr": lambda n, N, k: n,
    "wave_rl": lambda n, N, k: N - 1 - n,
    "together": lambda n, N, k: 0,
    "alternate": lambda n, N, k: 0 if (n % 2) == (k % 2) else None,  # odd / even poles take turns each beat
    "outside_in": lambda n, N, k: min(n, N - 1 - n),
    "center_out": lambda n, N, k: (N - 1) // 2 - min(n, N - 1 - n),
}
VERSE_V, VERSE_R = ["climb", "fall", "climb", "sparkle", "middle_out"], ["wave_lr", "wave_rl", "alternate"]
CHORUS_V, CHORUS_R = ["climb", "fall", "bounce", "middle_out"], ["together", "outside_in", "center_out", "alternate",
                                                                 "wave_lr"]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("xsq")
    ap.add_argument("--chorus", required=True)
    ap.add_argument("--palette-row", default="Eaves - Icicles")
    ap.add_argument("--poles", type=int, default=5)
    ap.add_argument("--seed", help="random seed name (default: the file stem)")
    ap.add_argument("--rain", action="store_true",
                    help="drops like rain all song: each drop runs top -> middle -> bottom flake in ~0.35 s, the "
                         "poles staggered at random (user 2026-12-06, The Thunder Rolls: the flakes 'should start at "
                         "the top and drop down like rain', not blink one per beat)")
    a = ap.parse_args()
    w = Writer(a.xsq)
    bars = timing(w.r, "Bars")
    bars.append(bars[-1] + (bars[-1] - bars[-2]))
    choruses = [tuple(int(float(v) * 1000) for v in s.split("-")) for s in a.chorus.split(";") if s]
    ref_row = next((e for e in w.eff if e.get("name") == a.palette_row), None)
    if ref_row is None:
        ref_row = next(e for e in w.eff if e.get("name") == "Group - Arches")
    pal_marks = sorted((int(f.get("startTime")), f.get("palette")) for f in ref_row.iter("Effect") if f.get("palette"))

    def pal(t):
        return next((p for s, p in reversed(pal_marks) if s <= t + 30), pal_marks[0][1])

    def in_chorus(t):
        return next((k for k, (c0, c1) in enumerate(choruses) if c0 <= t < c1), None)

    poles = [[f"Pole {n} Sflake 1", f"Pole {n} Sflake 2", f"Pole {n} Sflake 3", f"Pole {n} Star"]
             for n in range(1, a.poles + 1)]
    els = {m: w.reset(m) for pole in poles for m in pole}
    # by HEIGHT (layout: Sflake 1 is the top flake, Sflake 3 the bottom, the star above them): level 0 = bottom
    height = [[pole[2], pole[1], pole[0], pole[3]] for pole in poles]
    beats = []
    for i in range(len(bars) - 1):
        beats += [bars[i] + (bars[i + 1] - bars[i]) * k // 4 for k in range(4)]
    beats.append(bars[-1])
    rng = random.Random((a.seed or Path(a.xsq).stem) + "/poles")
    npole = len(poles)
    log = collections.Counter()

    def fire(n, level, t0, beat, p):
        m = height[n][level]
        w.add(els[m], "(whole)", "Shockwave", t0, t0 + min(325 if level < 3 else 500, beat),
              STAR_SHOCK if level == 3 else FLAKE_SHOCK, p)

    if a.rain:
        STEP = 110                                       # ms between flakes in one drop
        last = None
        for j in range(len(beats) - 1):
            t0, t1 = beats[j], beats[j + 1]
            beat = t1 - t0
            ch = in_chorus(t0 + 10)
            p = pal(t0)
            # verses: a drop on 1-2 poles per beat; choruses heavier: a drop every half beat on 2-3 poles
            subs = (0, beat // 2) if ch is not None else (0,)
            for sub in subs:
                k = rng.choice((2, 3)) if ch is not None else rng.choice((1, 1, 2))
                pick = [n for n in rng.sample(range(npole), npole) if n != last][:k]
                for i, n in enumerate(pick):
                    start = t0 + sub + i * rng.randrange(40, 120)
                    for d, level in enumerate((2, 1, 0)):          # top flake -> middle -> bottom
                        fire(n, level, start + d * STEP, 400, p)
                last = pick[-1] if pick else None
                log["rain"] += len(pick)
            if ch is not None and (j % 4 == 0):                    # the stars flash on the chorus downbeats
                for pole in poles:
                    w.add(els[pole[3]], "(whole)", "On", t0, t0 + min(200, beat), STAR_ON, p, layer=1)
        print("  rain drops:", dict(log))
        w.save()
        print(f"{w.count} effects on {len(els)} pole flake/star rows")
        return

    # 2-bar blocks (8 beats), each with a pattern up / down the pole and one along the row of poles
    for blk in range(0, len(beats) - 1, 8):
        ch = in_chorus(beats[blk] + 10)
        vp = rng.choice(CHORUS_V if ch is not None else VERSE_V)
        rp = rng.choice(CHORUS_R if ch is not None else VERSE_R)
        log[f"{vp}/{rp}"] += 1
        for j in range(blk, min(blk + 8, len(beats) - 1)):
            t0, t1 = beats[j], beats[j + 1]
            beat = t1 - t0
            p = pal(t0)
            local = j - blk
            for n in range(npole):
                d = ROW[rp](n, npole, local)
                if d is None:
                    continue
                step = local - d
                if step < 0:
                    continue
                for level in VERT[vp](step, rng):
                    fire(n, level, t0, beat, p)
            if ch is not None:
                if local % 4 == 0:                        # the stars flash on the downbeats
                    for pole in poles:
                        w.add(els[pole[3]], "(whole)", "On", t0, t0 + min(200, beat), STAR_ON, p, layer=1)
                if in_chorus(t1 + 10) is None:            # the chorus ends: every flake flashes once
                    for pole in poles:
                        for m in pole[:3]:
                            w.add(els[m], "(whole)", "On", t0, t0 + min(500, beat), FLAKE_ON, p, layer=1)
    print("  patterns:", dict(log))
    w.save()
    print(f"{w.count} effects on {len(els)} pole flake/star rows")


if __name__ == "__main__":
    main()

"""The two Spiral X NSR trees on their submodels (user 2026-12-02: "add a new option to our skill the Spiral X NSR trees
... make use of them" - they were dark in every pipeline song).

    python scripts/add_nsr_trees.py SEQ.xsq --chorus "a-b;c-d;..." [--hook brightside] [--palette-row "Group - Arches"]
        [--ornaments "#FF1020,#FFC020,..."]   (the ball colours, from the song's theme)

Replaces the rows of Spiral X NSR (Tree) 1 and 2 (the two trees stand one behind the other on the left). Moves are
designed from the parts (spinner_designs.py NSR): climb (light up the spiral to the star, the star bursts),
climb_fast, ball_cascade (ornaments light row by row from the top), front_swoosh, outline_fall, twinkle.

  verses    DECORATING: a tree body (Green Tree, a soft wash in a theme colour that changes per section); the 12 balls light one by one in a random order per tree (user 2026-12-04; was top row
            first), and stay lit to the end of the section - the tree gets decorated as the verse goes; a slow climb
            every 2 bars, the two trees taking turns (call and response)
  choruses  per 2-bar block a stage: both trees climb fast / ball cascade on one, swoosh on the other / outline fall /
            a decorating race (a ball per beat) / call and response; the tree sitting a part out keeps the green body
  --pops    on each word of that track (an instrumental's notes) one ball bursts: white -> its colour with sparks
  --hook    on each hook word both stars burst together (Star + Spiral and Star flash, the only moment the two trees
            do exactly the same thing)
Colours: the spiral and outline take the song's colours per bar from the palette row; the tree body changes colour per section (--body, default the theme ornament colours; the two trees differ), the star
gold / white, and each ball has its own ornament colour (red, gold, silver-blue, green, pink, white, blue, orange;
tree 2 offset) when the tree is decorated and in the race, with Sparkle to music on (user). Fades as on the spinners. Re-run add_end_fade.py afterwards.
"""
import argparse
import collections
import random
import xml.etree.ElementTree as ET
from pathlib import Path

from add_spinners_flakes import Writer, timing
from add_spinner_submodels import with_fade
from spinner_designs import MOVES, BALL_ROWS, ON_DECAY, TWINKLE

TREES = {"T1": "Spiral X NSR (Tree) 1", "T2": "Spiral X NSR (Tree) 2"}
BALLS = [b for row in BALL_ROWS for b in row]
GREEN_BED = "E_TEXTCTRL_ColorWash_Cycles=1.0,T_TEXTCTRL_Fadein=0.50,T_TEXTCTRL_Fadeout=0.50"
VERSE_STAGES = ["decorate_call"]
ORNAMENT_COLOURS = ["#FF1020", "#FFC040", "#A0C8FF", "#00D040", "#FF60B0", "#FFFFFF", "#3050FF", "#FF8020"]
CHORUS_STAGES = ["climb_both", "cascade_swoosh", "outline", "race", "call", "climb_both"]
# --sway (user 2026-12-15, Flo Rida 'My House': "incorporate the outline on the spiral x tree" in the song's sway): a
# vertical line swinging across the Outline left <-> right, the two trees mirrored (one swings left while the other
# swings right)
SWAY = ("E_CHECKBOX_Morph_End_Link=0,E_CHECKBOX_Morph_Start_Link=0,E_CHECKBOX_ShowHeadAtStart=0,E_NOTEBOOK_Morph=Start,"
        "E_SLIDER_MorphAccel=0,E_SLIDER_MorphDuration=60,E_SLIDER_MorphEndLength={h},E_SLIDER_MorphStartLength={h},"
        "E_SLIDER_Morph_Repeat_Count=0,E_SLIDER_Morph_Repeat_Skip=1,E_SLIDER_Morph_Stagger=0,"
        "E_SLIDER_Morph_Start_X1={sx},E_SLIDER_Morph_Start_X2={sx},E_SLIDER_Morph_Start_Y1=0,E_SLIDER_Morph_Start_Y2=100,"
        "E_SLIDER_Morph_End_X1={ex},E_SLIDER_Morph_End_X2={ex},E_SLIDER_Morph_End_Y1=0,E_SLIDER_Morph_End_Y2=100")


def palette_text(*cols, brightness=100, music_sparkle=False):
    btn = list(cols) + ["#FFFFFF"] * (8 - len(cols))
    parts = [f"C_BUTTON_Palette{i + 1}={c}" for i, c in enumerate(btn)]
    parts += [f"C_CHECKBOX_Palette{i + 1}={1 if i < len(cols) else 0}" for i in range(8)]
    parts.append(f"C_SLIDER_Brightness={brightness}")
    if music_sparkle:     # user: the balls' colours sparkle to the music (count = slider x the audio level)
        parts += ["C_CHECKBOX_MusicSparkles=1", "C_SLIDER_SparkleFrequency=150",
                  "C_COLOURPICKERCTRL_SparklesColour=#FFFFFF"]
    return ",".join(parts)


POP_FX = ("E_CHECKBOX_ColorWash_CircularPalette=0,E_CHECKBOX_ColorWash_HFade=0,E_CHECKBOX_ColorWash_VFade=0,"
          "E_TEXTCTRL_ColorWash_Cycles=1.0,T_TEXTCTRL_Fadein=0.00,T_TEXTCTRL_Fadeout=0.35")
POP_MS = 500


def ORNAMENT_HEX(a):
    return a.ornaments.split(",") if a.ornaments else ORNAMENT_COLOURS


def pop_balls(w, els, track, colours, rng, fixed_pal):
    """User (EON Popcorn): "make the balls on the spiral x pop as well .. a little explosion effect on the balls".
    On each word of TRACK one ball bursts: a Color Wash from white into its ornament colour with sparkles, fading
    out over POP_MS. Submodel rows hold one layer, so the ball's own effect is cut around the burst (the part
    before ends at it, the part after starts again behind it). Trees take turns; a tree never bursts the same ball
    as its last three."""
    tr = next((e for e in w.eff if e.get("type") == "timing" and e.get("name") == track), None)
    if tr is None:
        return 0
    L = tr.findall("EffectLayer")
    words = sorted(int(e.get("startTime")) for e in (L[1] if len(L) > 1 else L[0]).iter("Effect"))
    pals = [fixed_pal("#FFFFFF", c) for c in colours]
    for i in range(len(pals)):     # sparkles = the sparks of the burst
        el = w.r.find("ColorPalettes")[int(pals[i])]
        el.text += ",C_SLIDER_SparkleFrequency=200,C_COLOURPICKERCTRL_SparklesColour=#FFFFFF"
    recent = {k: [] for k in els}
    n = 0
    for i, t0 in enumerate(words):
        key = list(els)[i % len(els)]
        choices = [b for b in BALLS if b not in recent[key]]
        ball = rng.choice(choices)
        recent[key] = (recent[key] + [ball])[-3:]
        t1 = t0 + POP_MS
        el = els[key]
        lay = next((l for l in el.findall("SubModelEffectLayer") if l.get("name") == ball), None)
        if lay is None:
            lay = ET.SubElement(el, "SubModelEffectLayer", {"name": ball})
        for f in list(lay):
            a0, a1 = int(f.get("startTime")), int(f.get("endTime"))
            if a1 <= t0 or a0 >= t1:
                continue
            if a1 > t1 and a1 - t1 >= 50:          # the rest of the effect resumes after the burst
                tail = ET.SubElement(lay, "Effect", dict(f.attrib))
                tail.set("startTime", str(t1))
            if a0 < t0 and t0 - a0 >= 50:
                f.set("endTime", str(t0))
            else:
                lay.remove(f)
        k = BALLS.index(ball) + (3 if key == "T2" else 0)
        ET.SubElement(lay, "Effect", {"ref": w.ref(POP_FX), "name": "Color Wash", "startTime": str(t0),
                                      "endTime": str(t1), "palette": pals[k % len(pals)]})
        lay[:] = sorted(lay, key=lambda f: int(f.get("startTime")))
        n += 1
    w.count += n
    return n


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("xsq")
    ap.add_argument("--chorus", required=True)
    ap.add_argument("--hook", help="hook word (prefix): both stars burst together on each")
    ap.add_argument("--hook-times", help="burst times in seconds 'a,b,...' instead of a hook word (instrumentals: "
                    "Popcorn 2k18 bursts on each drop and 8-bar phrase, not on its 366 'pop' notes)")
    ap.add_argument("--palette-row", default="Group - Arches")
    ap.add_argument("--seed")
    ap.add_argument("--body", help="tree-body colours '#hex,...' (default: the --ornaments colours), one per section")
    ap.add_argument("--pops", help="timing track whose words pop the balls (EON Popcorn: 'Lyrics' = the melody's "
                    "notes): on each word one ball explodes, the trees taking turns")
    ap.add_argument("--sway", action="store_true", help="outline sway: a vertical line swinging across each tree's "
                    "Outline per bar in the verses (per beat in a chorus 'sway' stage), the trees mirrored")
    ap.add_argument("--ornaments", help="ball colours from the song's theme, '#hex,#hex,...' (repeats are fine; user: "
                                         "'the colors should go with the theme of the song')")
    a = ap.parse_args()
    layout = ET.parse(Path(a.xsq).parent / "xlights_rgbeffects.xml").getroot()
    models = {m.get("name"): {s.get("name") for s in m.findall("subModel")} for m in layout.find("models")}
    if not all(t in models for t in TREES.values()):
        print("no Spiral X NSR trees in this layout - nothing to do")
        return
    w = Writer(a.xsq)
    bars = timing(w.r, "Bars")
    bars.append(bars[-1] + (bars[-1] - bars[-2]))
    end = bars[-1]
    choruses = [tuple(int(float(v) * 1000) for v in s.split("-")) for s in a.chorus.split(";") if s]
    ref_row = next(e for e in w.eff if e.get("name") == a.palette_row)
    marks = sorted((int(f.get("startTime")), f.get("palette")) for f in ref_row.iter("Effect") if f.get("palette"))
    pals = w.r.find("ColorPalettes")

    def fixed_pal(*cols, brightness=100, music_sparkle=False):
        ET.SubElement(pals, "ColorPalette").text = palette_text(*cols, brightness=brightness,
                                                                music_sparkle=music_sparkle)
        return str(len(pals) - 1)
    # user (2026-12-02): the tree body takes various colours from the song's theme instead of always green - one per
    # section, the two trees different at the same time (dimmed so the balls / spiral stand out)
    body_cols = (a.body.split(",") if a.body else (a.ornaments.split(",") if a.ornaments else ["#00C040"]))
    BODY = [fixed_pal(c, brightness=60) for c in body_cols]
    section_no = [0]
    STAR = fixed_pal("#FFC040", "#FFFFFF")
    # user (2026-12-02): every ball its own ornament colour when the tree is decorated
    ORNAMENT = [fixed_pal(c, music_sparkle=True)
                for c in (a.ornaments.split(",") if a.ornaments else ORNAMENT_COLOURS)]

    def pal(t):
        return next((p for s, p in reversed(marks) if s <= t + 30), marks[0][1])

    def in_chorus(t):
        return next((k for k, (c0, c1) in enumerate(choruses) if c0 <= t < c1), None)

    rng = random.Random((a.seed or Path(a.xsq).stem) + "/nsr")
    els = {k: w.reset(n) for k, n in TREES.items()}

    def put(key, kind, sub, eff, t0, t1, p, st):
        if sub != "(whole)" and sub not in models[TREES[key]]:
            return
        w.add(els[key], sub, eff, int(t0), int(t1), with_fade(st, kind, t1 - t0), STAR if sub == "Star" else p)

    def design(key, name, t0, beat, p):
        beats, fxs = MOVES["NSR"][name]
        for f in fxs:
            put(key, f.kind, f.sub, f.eff, t0 + f.b0 * 4 / beats * beat, t0 + f.b1 * 4 / beats * beat, p, f.settings)

    def body(key, t0, t1):
        k = section_no[0] * 2 + (1 if key == "T2" else 0) * (len(BODY) // 2 or 1)
        put(key, "bed", "Green Tree", "Color Wash", t0, t1, BODY[k % len(BODY)], GREEN_BED)

    def sway(t0, t1, n, head=12):
        """One swing across the Outline (n-th: even = left -> right on tree 1), tree 2 mirrored."""
        for j, key in enumerate(TREES):
            lr = (n + j) % 2 == 0
            put(key, "chase", "Outline", "Morph", t0, t1, pal(t0),
                SWAY.format(h=head, sx=0 if lr else 100, ex=100 if lr else 0))

    stages_pool = CHORUS_STAGES + (["sway", "sway"] if a.sway else [])
    # sections: verse spans between choruses
    marks_t = [bars[0]] + [t for c in choruses for t in c] + [end]
    sections = [(a0, b0, None) for a0, b0 in zip(marks_t[::2], marks_t[1::2])] + \
               [(c0, c1, k) for k, (c0, c1) in enumerate(choruses)]
    log = collections.Counter()
    for s0, s1, ch in sorted(sections):
        section_no[0] += 1
        sb = [t for t in bars if s0 <= t < s1]
        if len(sb) < 1:
            continue
        sb.append(min(s1, end))
        if ch is None:
            # DECORATING: green body all section, a ball per bar (both trees, tree 2 half a bar behind), slow climbs
            for key in TREES:
                body(key, s0, s1)
            # user 2026-12-04 (Frozen): "we place the balls always from the top to the bottom, lets populate them
            # more randomly" - each tree hangs its balls in its own shuffled order, new per section
            order = {key: rng.sample(range(len(BALLS)), len(BALLS)) for key in TREES}
            for k in range(len(sb) - 1):
                b0, b1 = sb[k], sb[k + 1]
                beat = (b1 - b0) / 4
                p = pal(b0)
                if k < len(BALLS):
                    for j, key in enumerate(TREES):
                        t = b0 + j * 2 * beat
                        n = order[key][k]
                        col = ORNAMENT[(n + j * 3) % len(ORNAMENT)]      # each ball its own colour, trees offset
                        # user: once lit, each ball fades off and on at its own random pace - not all on at once
                        while t < s1 - 300:
                            on = rng.uniform(1500, 4000)
                            put(key, "bed", BALLS[n], "On", t, min(t + on, s1), col,
                                "E_TEXTCTRL_Eff_On_End=100,E_TEXTCTRL_Eff_On_Start=100")
                            t += on + rng.uniform(400, 1400)
                if k % 2 == 0:
                    design(("T1", "T2")[(k // 2) % 2], "climb", b0, beat, p)
                if a.sway:
                    sway(b0, b1, k)
                    log["sway"] += 1
                log["decorate"] += 1
            continue
        stages = rng.sample(stages_pool, len(stages_pool))
        for k in range(0, len(sb) - 1, 2):
            b0, b1 = sb[k], sb[min(k + 2, len(sb) - 1)]
            stage = stages[(k // 2) % len(stages)] if k else "climb_both"
            log[stage] += 1
            busy = set()
            for i in range(k, min(k + 2, len(sb) - 1)):
                t0, t1 = sb[i], sb[i + 1]
                beat = (t1 - t0) / 4
                p = pal(t0)
                if stage == "climb_both":
                    design("T1", "climb_fast", t0, beat, p)
                    design("T2", "climb_fast", t0 + beat, beat, p)
                    busy |= {"T1", "T2"}
                elif stage == "cascade_swoosh":
                    design("T1" if i % 2 == 0 else "T2", "ball_cascade", t0, beat, p)
                    design("T2" if i % 2 == 0 else "T1", "front_swoosh", t0, beat, p)
                    busy |= {"T1", "T2"}
                elif stage == "outline":
                    design("T1", "outline_fall", t0, beat, p)
                    busy.add("T1")
                elif stage == "race":                       # a ball per beat, the trees racing (random balls)
                    for j, key in enumerate(TREES):
                        race = rng.sample(range(len(BALLS)), 4)
                        for q in range(4):
                            n = race[q]
                            put(key, "hit", BALLS[n], "On", t0 + q * beat, t0 + (q + 1) * beat,
                                ORNAMENT[(n + j * 3) % len(ORNAMENT)], ON_DECAY)
                    busy |= {"T1", "T2"}
                elif stage == "sway":                       # the outlines swing on the beats, balls on
                    for q in range(4):
                        sway(t0 + q * beat, t0 + (q + 1) * beat, q, head=8)
                    for j, key in enumerate(TREES):
                        body(key, t0, t1)
                    busy |= {"T1", "T2"}
                elif stage == "call":
                    design("T1" if i % 2 == 0 else "T2", "climb", t0, beat, p)
                    busy.add("T1" if i % 2 == 0 else "T2")
            for key in TREES:
                if key not in busy:
                    body(key, b0, b1)
                    design(key, "twinkle", b0, (b1 - b0) / 8, pal(b0))
    if a.hook_times:
        hooks = [int(float(v) * 1000) for v in a.hook_times.split(",") if v.strip()]
        for t in hooks:
            for key in TREES:
                put(key, "hit", "Spiral and Star", "On", t, t + 900, pal(t), ON_DECAY)
        log["hook bursts"] = len(hooks)
    elif a.hook:
        words = next((e for e in w.eff if e.get("type") == "timing" and e.get("name") == "Lyrics"), None)
        hooks = []
        if words is not None:
            L = words.findall("EffectLayer")
            hooks = [int(e.get("startTime")) for e in (L[1] if len(L) > 1 else L[0]).iter("Effect")
                     if (e.get("label") or "").lower().strip(".,!?'\"").startswith(a.hook.lower())]
        for t in hooks:
            for key in TREES:
                put(key, "hit", "Spiral and Star", "On", t, t + 900, pal(t), ON_DECAY)
        log["hook bursts"] = len(hooks)
    if a.pops:
        log["ball pops"] = pop_balls(w, els, a.pops, ORNAMENT_HEX(a), rng, fixed_pal)
    w.save()
    print(f"{w.count} effects on {', '.join(TREES.values())}: {dict(log)}")


if __name__ == "__main__":
    main()

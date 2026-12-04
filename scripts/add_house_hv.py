"""House outline variety: the whole outline takes turns with Group - House Horizontals + Group - House Verticals, and
every stretch uses a different SingleStrand variation (user 2026-12-04: "we are using the house outlines rather than
horizontals and verticals. we should introduce some variety using the outlines or the horizontals along with the
verticals. There are also other variations of the single strand effect we could use").

    python scripts/add_house_hv.py SEQ.xsq --chorus "61.6-101.3;152.4-191.0;191.0-211.6" --story STORY.json [--seed X]

enhance_layout leaves one Left-Right / Right-Left SingleStrand per bar on Group - House Outline all song. This rebuilds
that layer (the outline's other layers - the chorus Twinkle - are kept but cut out wherever H/V take over):
  verses   8-bar phrases rotate: outline ping-pong / H+V call and response (V on beats 1 + 3, H on 2 + 4) /
           outline From Middle <-> To Middle / H+V mirrored sweeps across the house (Per Model Per Preview)
  choruses 4-bar blocks rotate: H+V mirror on every beat / outline From Middle per beat / H 3 chases (Color Mix 3)
           + V Group All chase / Skips on both / Bounce from Left vs Right / outline Dual Chase per beat /
           H To Middle on the beat + V From Middle on the off-beat
The H and V groups together cover the outline's props (all but Eaves - Icicles, which has its own row), so in an
H/V stretch the outline row is empty and nothing fights over the same lights.
Settings are the user's own most-used ones on these three groups (235 of their sequences: chases ~0.5 s per beat on
H/V, H and V on different beats 5 times in 6, Group All on the verticals, 3-chase Color Mix 3 on the horizontals,
Skips band 1 skip 2 advance 4; ~1.65 s per-bar chases, Per Model Single Line, on the outline).
Colours: the song's story.json (song_palette) - verse pairs in the verses, the chorus pairs in the hook runs; H and V
get the pair the other way round. Backs up as .prehv. Run check_xsq_refs.py and add_end_fade.py afterwards.
"""
import argparse
import random
import shutil
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parent / "stories" / "scenes"))
from enhance_layout import Seq, palette_text  # noqa: E402
from song_palette import load  # noqa: E402

OUTLINE, HORIZ, VERT = "Group - House Outline", "Group - House Horizontals", "Group - House Verticals"
TAG = "E_TEXTCTRL_Filter=househv"         # marks our effects so a re-run replaces them


def ss(chase="Left-Right", buf="Per Model Default", mix=40, n=1, fade="From Head", group_all=0, rot="1.0", skips=None):
    st = {"B_CHOICE_BufferStyle": buf, "E_CHECKBOX_Chase_Group_All": group_all, "E_CHOICE_Chase_Type1": chase,
          "E_CHOICE_Fade_Type": fade, "E_CHOICE_SingleStrand_Colors": "Palette", "E_NOTEBOOK_SSEFFECT_TYPE": "Chase",
          "E_SLIDER_Color_Mix1": mix, "E_SLIDER_Number_Chases": n, "E_TEXTCTRL_Chase_Offset": "0.0",
          "E_TEXTCTRL_Chase_Rotations": rot}
    if skips:
        band, skip, adv = skips
        st.update({"E_NOTEBOOK_SSEFFECT_TYPE": "Skips", "E_SLIDER_Skips_BandSize": band,
                   "E_SLIDER_Skips_SkipSize": skip, "E_SLIDER_Skips_StartPos": 1, "E_SLIDER_Skips_Advance": adv,
                   "E_CHOICE_Skips_Direction": "Left"})
    return ",".join(f"{k}={v}" for k, v in sorted(st.items())) + "," + TAG


OL = "Per Model Single Line"
PP = "Per Model Per Preview"
# verticals: a short dash travelling along each vertical (user 2026-12-04, 1:46 of Brightside: "the chase size seems
# too large as now it is a solid color" - a whole-house buffer or a 40-50 % chase lit each one-column vertical solid)
VMIX = 12


def timing(sq, name):
    el = next((e for e in sq.eff if e.get("type") == "timing" and e.get("name") == name), None)
    if el is None:
        sys.exit(f"no '{name}' timing track")
    return sorted({int(e.get("startTime")) for e in el.iter("Effect")})


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("xsq", type=Path)
    ap.add_argument("--chorus", required=True, help="hook runs 'a-b;c-d' in seconds")
    ap.add_argument("--story", required=True, help="the song's <name>.story.json")
    ap.add_argument("--seed", default="")
    a = ap.parse_args()

    backup = a.xsq.with_suffix(".xsq.prehv")
    if not backup.exists():
        shutil.copy2(a.xsq, backup)
    sq = Seq(a.xsq)
    P = load(a.story)
    rng = random.Random(a.seed or a.xsq.stem)
    db = lambda: [e.text or "" for e in sq.db]  # noqa: E731
    beats, bars = timing(sq, "Beats"), timing(sq, "Bars")
    end = max(int(e.get("endTime")) for e in sq.eff.iter("Effect"))
    hooks = [tuple(int(float(v) * 1000) for v in span.split("-")) for span in a.chorus.split(";") if span.strip()]

    rows = {n: sq.layers(n) for n in (OUTLINE, HORIZ, VERT)}
    texts = db()
    for n, el in rows.items():                               # drop our earlier effects, and the outline's chase layer
        for lay in el.findall("EffectLayer"):
            for f in list(lay):
                st = texts[int(f.get("ref"))] if f.get("ref") else ""
                if TAG in st or (n == OUTLINE and f.get("name") == "SingleStrand"):
                    lay.remove(f)
        for lay in el.findall("EffectLayer")[1:]:
            if not len(lay):
                el.remove(lay)
        if el.find("EffectLayer") is None:
            ET.SubElement(el, "EffectLayer")

    pals = {}

    def pal(cols):
        key = tuple(cols)
        if key not in pals:
            pals[key] = len(sq.pals)
            ET.SubElement(sq.pals, "ColorPalette").text = palette_text(*("#%02X%02X%02X" % c for c in cols))
        return str(pals[key])

    out = {n: [] for n in rows}

    def put(row, t0, t1, settings, cols):
        if t1 - t0 >= 60:
            out[row].append((t0, t1, settings, cols))

    def beats_in(t0, t1):
        return [b for b in beats if t0 <= b < t1] or [t0]

    def bars_in(t0, t1):
        return [b for b in bars if t0 <= b < t1] or [t0]

    def nxt(seq, i, t1):
        return seq[i + 1] if i + 1 < len(seq) else t1

    # ------------------------------------------------------------------ patterns (t0, t1, colour pair)
    def o_ping(t0, t1, c):
        bs = bars_in(t0, t1)
        for i, b in enumerate(bs):
            put(OUTLINE, b, nxt(bs, i, t1), ss("Left-Right" if i % 2 == 0 else "Right-Left", OL, 40), c)

    def o_middle(t0, t1, c):
        bs = bars_in(t0, t1)
        for i, b in enumerate(bs):
            put(OUTLINE, b, nxt(bs, i, t1), ss("From Middle" if i % 2 == 0 else "To Middle", OL, 28), c)

    def o_beat_middle(t0, t1, c):
        bs = beats_in(t0, t1)
        for i, b in enumerate(bs):
            put(OUTLINE, b, nxt(bs, i, t1), ss("From Middle", OL, 28), c)

    def o_dual(t0, t1, c):
        bs = beats_in(t0, t1)
        for i, b in enumerate(bs):
            put(OUTLINE, b, nxt(bs, i, t1), ss("Dual Chase", OL, 19), c if i % 2 == 0 else c[::-1])

    def hv_call(t0, t1, c):                                  # V on beats 1 + 3, H on 2 + 4
        bs = beats_in(t0, t1)
        for i, b in enumerate(bs):
            e = nxt(bs, i, t1)
            if i % 2 == 0:
                put(VERT, b, e, ss("Left-Right", group_all=1, mix=VMIX), c)
            else:
                put(HORIZ, b, e, ss("Right-Left", mix=40), c[::-1])

    def hv_sweep(t0, t1, c):                                 # across the whole house, opposite ways, per 2 beats
        bs = beats_in(t0, t1)[::2]
        for i, b in enumerate(bs):
            e = nxt(bs, i, t1)
            lr = "Left-Right" if i % 2 == 0 else "Right-Left"
            rl = "Right-Left" if i % 2 == 0 else "Left-Right"
            put(HORIZ, b, e, ss(lr, PP, 50), c)
            put(VERT, b, e, ss(rl, mix=VMIX), c[::-1])

    def hv_mirror(t0, t1, c):                                # every beat, both, mirrored
        bs = beats_in(t0, t1)
        for i, b in enumerate(bs):
            e = nxt(bs, i, t1)
            put(HORIZ, b, e, ss("Left-Right" if i % 2 else "Right-Left", PP, 40), c)
            put(VERT, b, e, ss("Right-Left" if i % 2 else "Left-Right", mix=VMIX), c[::-1])

    def hv_multi(t0, t1, c):                                 # H 3 chases per bar, V Group All per beat
        bs = bars_in(t0, t1)
        for i, b in enumerate(bs):
            put(HORIZ, b, nxt(bs, i, t1), ss("Right-Left", n=3, mix=3), c)
        ks = beats_in(t0, t1)
        for i, b in enumerate(ks):
            put(VERT, b, nxt(ks, i, t1), ss("Left-Right", group_all=1, mix=VMIX), c[::-1])

    def hv_skips(t0, t1, c):
        bs = bars_in(t0, t1)
        for i, b in enumerate(bs):
            e = nxt(bs, i, t1)
            put(VERT, b, e, ss(skips=(1, 2, 4)), c)
            put(HORIZ, b, e, ss(skips=(1, 3, 1)), c[::-1])

    def hv_bounce(t0, t1, c):
        bs = beats_in(t0, t1)[::2]
        for i, b in enumerate(bs):
            e = nxt(bs, i, t1)
            a_, b_ = ("Bounce from Left", "Bounce from Right") if i % 2 == 0 else ("Bounce from Right", "Bounce from Left")
            put(HORIZ, b, e, ss(a_, mix=50), c)
            put(VERT, b, e, ss(b_, mix=VMIX), c[::-1])

    def hv_tomiddle(t0, t1, c):                              # H on the beat, V on the off-beat
        bs = beats_in(t0, t1)
        for i, b in enumerate(bs):
            e = nxt(bs, i, t1)
            half = b + (e - b) // 2
            put(HORIZ, b, half, ss("To Middle", mix=28, fade="None"), c)
            put(VERT, half, e, ss("From Middle", mix=VMIX, fade="None"), c[::-1])

    VERSE = [o_ping, hv_call, o_middle, hv_sweep]
    CHORUS = [hv_mirror, o_beat_middle, hv_multi, hv_skips, hv_bounce, o_dual, hv_tomiddle]

    # ------------------------------------------------------------------ plan the song
    marks = [0] + [t for h in hooks for t in h] + [end]
    log = []
    vi = ci = 0
    for k, (s0, s1) in enumerate(zip(marks, marks[1:])):
        if s1 - s0 < 300:
            continue
        hook = k % 2 == 1
        bs = bars_in(s0, s1)
        step = 4 if hook else 8
        blocks = [bs[i] for i in range(0, len(bs), step)]
        blocks[0] = s0
        for j, b0 in enumerate(blocks):
            b1 = blocks[j + 1] if j + 1 < len(blocks) else s1
            if hook:
                fn = CHORUS[ci % len(CHORUS)]
                ci += 1
                c = P.chorus_pairs[min(k // 2, len(P.chorus_pairs) - 1)]
            else:
                fn = VERSE[vi % len(VERSE)]
                vi += 1
                c = P.verse_pairs[(vi + rng.randrange(2)) % len(P.verse_pairs)]
            fn(b0, b1, c)
            log.append(f"{b0 / 1000:.1f}-{b1 / 1000:.1f} {fn.__name__}")
        if not hook:
            rest = VERSE[1:]
            rng.shuffle(rest)
            VERSE[1:] = rest

    # ------------------------------------------------------------------ cut the outline's other layers under H/V
    hv = sorted((t0, t1) for n in (HORIZ, VERT) for t0, t1, _, _ in out[n])
    spans = []
    for t0, t1 in hv:
        if spans and t0 <= spans[-1][1] + 600:
            spans[-1][1] = max(spans[-1][1], t1)
        else:
            spans.append([t0, t1])
    cut = 0
    for lay in rows[OUTLINE].findall("EffectLayer"):
        for f in list(lay):
            pieces = [(int(f.get("startTime")), int(f.get("endTime")))]
            for s0, s1 in spans:                             # interval minus each H/V span
                nxt_p = []
                for p0, p1 in pieces:
                    if p1 <= s0 or p0 >= s1:
                        nxt_p.append((p0, p1))
                        continue
                    if s0 - p0 >= 60:
                        nxt_p.append((p0, s0))
                    if p1 - s1 >= 60:
                        nxt_p.append((s1, p1))
                pieces = nxt_p
            if pieces == [(int(f.get("startTime")), int(f.get("endTime")))]:
                continue
            lay.remove(f)
            cut += 1
            for p0, p1 in pieces:
                g = ET.SubElement(lay, "Effect", dict(f.attrib))
                g.set("startTime", str(p0))
                g.set("endTime", str(p1))
        lay[:] = sorted(lay, key=lambda f: int(f.get("startTime")))

    # ------------------------------------------------------------------ write
    counts = {}
    for n, items in out.items():
        # the outline's chase gets its own (new last) layer; H / V rows have just the one
        lay = ET.SubElement(rows[n], "EffectLayer") if n == OUTLINE else rows[n].find("EffectLayer")
        for t0, t1, st, cols in sorted(items):
            ET.SubElement(lay, "Effect", {"ref": str(sq.ref(st)), "name": "SingleStrand", "startTime": str(t0),
                                          "endTime": str(t1), "palette": pal(cols)})
        counts[n] = len(items)
    sq.tree.write(a.xsq, encoding="UTF-8", xml_declaration=True)
    print("\n".join(log))
    print(counts, f"outline effects trimmed under H/V: {cut}")


if __name__ == "__main__":
    main()

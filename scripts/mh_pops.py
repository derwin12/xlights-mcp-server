"""Minimal moving heads: clear MH-1..8 and fire a few short white 'pops' only where the song needs a lift.

    python scripts/mh_pops.py SEQ.xsq --pops "61.2:burst,98.4:cross,150.1:burst:3"

User 2026-12-04 (Straight No Chaser 'Text Me Merry Christmas'): "use minimal moving head effects - only use it when
the sequence really needs a pop!" - enhance_layout puts the heads on every bar of the song; this replaces all of
that with a handful of accents. Each pop is TIME[:STYLE[:SECS[:COLOUR[+COLOUR...]]]] (default burst, 2.0 s, white); several
colours go round the heads in turn. Only white, orange, yellow and iceblue are allowed (the user's choice). The heads have a colour WHEEL: the script stops on a colour that is not on it and
warns when two wheel colours share a DMX value. Pick a different style for every pop in a song, and not last song's set.

  burst  - all heads straight up on a hard flash, the fan bursts outward and fades (a bass-drop style hit)
  cross  - beams lean out to the sides, then sweep in and cross over the middle, fading
  rise   - beams start low and wide, climb to straight up together, a last flash, fade
  fall   - the mirror of rise: beams start straight up and come down low and wide (user 2026-12-06, The Thunder
           Rolls: the heads rise on one 'and the thunder rolls' and "come back down" when the line repeats)
  fan    - a slow open fan that breathes up and down (for a held final note)
  pairN  - only heads 2N+1 and 2N+2 (pair0 = MH-1&2 .. pair3 = MH-7&8): the two beams lean out in a V and flash,
           fading over SECS (user 2026-12-08, Meet Me Next Christmas: MH1&2 -> 3&4 -> 5&6 -> 7&8 across each title
           line, one pair per word)
  blast  - a hard white flash in a fixed open fan, no pan / tilt movement (signature hits like Frozen's door knocks -
           user 2026-12-04: the moving bursts on the knocks read as the heads "on as they move")

More styles (user 2026-12-20: "change up the moving head effects we use", "more variety"):
  wave   - the heads flash one after the other, left to right, each swinging from upright out to the right (waveL = back)
  open   - pairs light from the middle outward (4&5, 3&6, 2&7, 1&8) and stay, leaning wider each time
  close  - the mirror: pairs light from the outside in and end upright
  scissor- odd and even heads lean opposite ways and swap sides, twice
  search - all eight beams parallel, sweeping across the sky and back like searchlights
  trade  - odd and even heads take turns flashing, two fixed poses, one swap per 0.465 s (or BEAT, --beat)
  peak   - a wide V closes until the beams meet in a tent / tree shape over the roof, then holds and fades
  count  - one more head per time: TIME is a list T1/T2/.../T8 and SECS runs from T1; all flash on the last one

Heads are dark everywhere else (a dark effect also runs from the last pop to the end of the sequence); each gap before a pop is a dark linked Moving Head effect (pan / tilt only,
"Link end position to next" on) that moves the head into the pop's start pose while it is off. Backs the file up as .premh. Run check_xsq_refs.py afterwards.
"""
import argparse
import colorsys
import shutil
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from enhance_layout import MH_FRONT, MH_MODELS, MH_PAN, MH_WHITE, Seq, palette_text  # noqa: E402
from video_beams_to_xsq import mh_settings  # noqa: E402


def curve(*pts):
    return "&comma;".join(f"{v}" for p in pts for v in p)


BURST_DIM = curve((0, 1), (0.08, 0.15), (0.16, 1), (0.6, 0.7), (1, 0))
CROSS_DIM = curve((0, 0), (0.15, 1), (0.75, 0.9), (1, 0))
RISE_DIM = curve((0, 0), (0.2, 0.8), (0.75, 1), (0.82, 0.2), (0.9, 1), (1, 0))
FAN_DIM = curve((0, 0), (0.3, 0.8), (0.7, 0.8), (1, 0))
BLAST_DIM = curve((0, 1), (0.35, 0.8), (1, 0))
PAIR_DIM = curve((0, 1), (0.25, 0.85), (0.8, 0.6), (1, 0))


# the only moving head colours (user 2026-12-20: "use only colors bright orange, yellow, ice blue and of course white");
# ice blue = the wheel's cyan slot
HUES = {"white": (0.0, 0.0, 1.0), "orange": (30.118 / 360, 1.0, 1.0), "yellow": (1 / 6, 1.0, 1.0),
        "iceblue": (0.5, 1.0, 1.0)}


def bright(dim):
    """Orange turns brown when dimmed: hold it at full between its flash and its fade."""
    v = dim.split("&comma;")
    return "&comma;".join("1" if i % 2 and float(x) >= 0.5 else x for i, x in enumerate(v))


def check_wheel(show, names):
    """Stop on a colour the MH-1 wheel does not have; warn when another colour sits on the same DMX value."""
    layout = Path(show) / "xlights_rgbeffects.xml"
    if not layout.exists():
        return
    m = next((m for m in ET.parse(layout).getroot().iter("model") if m.get("name") == "MH-1"), None)
    if m is None:
        return
    wheel = []
    for i in range(40):
        c = m.get(f"DmxColorWheelColor{i}")
        if c:
            h, s, _ = colorsys.rgb_to_hsv(*(int(c[k:k + 2], 16) / 255 for k in (1, 3, 5)))
            wheel.append((h if s > 0.2 else None, m.get(f"DmxColorWheelDMX{i}"), c))
    for n in sorted(names):
        want = HUES[n][0] if n != "white" else None
        hit = next((w for w in wheel if (w[0] is None) == (want is None) and (want is None or abs(w[0] - want) < 0.01)),
                   None)               # xLights uses the first match too
        if hit is None:
            sys.exit(f"{n} is not on the MH-1 colour wheel")
        clash = {w[2] for w in wheel if w[1] == hit[1] and w[2] != hit[2]}
        if clash:
            print(f"  WARNING {n} is DMX {hit[1]}, and so is {', '.join(sorted(clash))} - the real head can only show one")


def fan(i):  # -1 (leftmost head) .. +1 (rightmost)
    return (i - 3.5) / 3.5


def lean_pan(t):
    return MH_PAN - MH_FRONT * ((t > 0) - (t < 0))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("xsq", type=Path)
    ap.add_argument("--pops", required=True, help='comma-separated TIME[:STYLE[:SECS[:COLOUR[+COLOUR]]]]')
    ap.add_argument("--beat", type=float, default=0.465, help="seconds per beat, for the trade style")
    a = ap.parse_args()

    backup = a.xsq.with_suffix(".xsq.premh")
    if not backup.exists():          # keep the first backup: a re-run must not overwrite the original heads
        shutil.copy2(a.xsq, backup)
    sq = Seq(a.xsq)
    white = palette_text("#FFFFFF")
    pal = next((i for i, p in enumerate(sq.pals) if p.text == white), None)   # reuse it on a re-run
    if pal is None:
        pal = len(sq.pals)
        ET.SubElement(sq.pals, "ColorPalette").text = white

    rows = {}
    for el in sq.eff.findall("Element"):
        if el.get("type") == "model" and el.get("name") in MH_MODELS:
            rows[el.get("name")] = el
    cleared = 0
    for name in MH_MODELS:
        el = sq.layers(name)
        for lay in el.findall("EffectLayer"):
            cleared += len(lay.findall("Effect"))
            el.remove(lay)
        ET.SubElement(el, "EffectLayer")
        rows[name] = el

    plan = {h: [] for h in range(8)}
    tint = ["white"]

    def emit(h, s, e, t0, t1, dim, p0=None, p1=None):
        s, e = (int(round(v / 25)) * 25 for v in (s, e))
        p0 = lean_pan(t0) if p0 is None else p0
        p1 = lean_pan(t1) if p1 is None else p1
        name = tint[h % len(tint)]
        plan[h].append((s, e, p0, p1, t0, t1, bright(dim) if name == "orange" else dim, HUES[name]))

    def put(h, s, e, settings):
        # mh_settings writes slot 1 / "Heads: 1"; xLights only re-keys that to the fixture when the sequence is opened in
        # the editor - a render / fseq export of the file as written lights MH-1 alone (2026-12-04, Brightside). Write
        # each head's own fixture slot (MH-n = fixture n), as xLights saves them.
        n = h + 1
        if n != 1:
            parts = settings.split(",")
            val = next(p for p in parts if p.startswith("E_TEXTCTRL_MH1_Settings=")).split("=", 1)[1]
            val = val.replace(";Heads: 1", f";Heads: {n}")
            parts = [("E_TEXTCTRL_MH1_Settings=" if p.startswith("E_TEXTCTRL_MH1_Settings=") else
                      f"E_TEXTCTRL_MH{n}_Settings={val}" if p.startswith(f"E_TEXTCTRL_MH{n}_Settings=") else p)
                     for p in parts]
            settings = ",".join(parts)
        ET.SubElement(rows[MH_MODELS[h]].find("EffectLayer"), "Effect", {
            "name": "Moving Head", "startTime": str(s), "endTime": str(e), "ref": str(sq.ref(settings)),
            "palette": str(pal)})

    added, used = [], set()
    for spec in a.pops.split(","):
        parts = spec.strip().split(":")
        times = [float(v) for v in parts[0].split("/")]
        t = times[0]
        style = parts[1] if len(parts) > 1 and parts[1] else "burst"
        secs = float(parts[2]) if len(parts) > 2 else 2.0
        s, e = int(round(t * 1000)), int(round((t + secs) * 1000))
        tint = parts[3].lower().split("+") if len(parts) > 3 else ["white"]
        for n in tint:
            if n not in HUES:
                sys.exit(f"{n} is not a moving head colour here: use {', '.join(HUES)}")
        used |= set(tint)
        heads = range(8)
        if style.startswith("pair"):
            k = int(style[4:])
            heads = (2 * k, 2 * k + 1)
        for h in heads:
            f = fan(h)
            if style.startswith("pair"):
                lean = (-1 if h % 2 == 0 else 1) * 22
                emit(h, s, e, lean * 0.6, lean, PAIR_DIM)
            elif style == "burst":
                emit(h, s, e, 0.0, f * 45, BURST_DIM, MH_PAN, lean_pan(f))
            elif style == "cross":
                emit(h, s, e, f * 40, -f * 25, CROSS_DIM)
            elif style == "rise":
                emit(h, s, e, f * 60, f * 3, RISE_DIM)
            elif style == "fall":
                emit(h, s, e, f * 3, f * 60, RISE_DIM)
            elif style == "blast":
                emit(h, s, e, f * 30, f * 30, BLAST_DIM)
            elif style in ("wave", "waveL"):
                k, d = (h, 1) if style == "wave" else (7 - h, -1)
                step = (e - s) / 10.5                       # overlapping flashes, about three heads lit at a time
                emit(h, s + k * step, s + (k + 3.5) * step, 0.0, d * 35, BLAST_DIM, MH_PAN, lean_pan(d))
            elif style in ("open", "close"):
                ring = int(abs(h - 3.5))                    # 0 = the middle pair .. 3 = the outer pair
                k = ring if style == "open" else 3 - ring
                a0 = s + k * (e - s) * 0.14
                w = (1 if f > 0 else -1) * (8 + ring * 14)
                emit(h, a0, e, w, w if style == "open" else f * 4, curve((0, 1), (0.1, 0.75), (0.65, 0.9), (1, 0)))
            elif style == "scissor":
                w, q = (34 if h % 2 else -34), (e - s) / 2
                emit(h, s, s + q, w, -w, curve((0, 1), (0.5, 0.7), (1, 1)))
                emit(h, s + q, e, -w, w, curve((0, 1), (0.5, 0.8), (1, 0)))
            elif style == "search":
                q = (e - s) / 2
                emit(h, s, s + q, -42, 42, curve((0, 0), (0.12, 1), (1, 1)), MH_PAN, MH_PAN)
                emit(h, s + q, e, 42, -20, curve((0, 1), (0.6, 0.9), (1, 0)), MH_PAN, MH_PAN)
            elif style == "trade":
                n = max(2, round(secs / a.beat))
                for k in range(h % 2, n, 2):
                    w = f * 45 if h % 2 else -f * 30
                    emit(h, s + k * a.beat * 1000, s + (k + 1) * a.beat * 1000, w, w, BLAST_DIM)
            elif style == "peak":
                q = (e - s) * 0.35
                emit(h, s, s + q, f * 50, -f * 24, curve((0, 1), (0.15, 0.7), (1, 1)), MH_PAN, MH_PAN)
                emit(h, s + q, e, -f * 24, -f * 24, curve((0, 1), (0.6, 0.85), (1, 0)), MH_PAN, MH_PAN)
            elif style == "count":
                if len(times) != 8:
                    sys.exit("count needs eight times: T1/T2/.../T8")
                a0, lastt = times[h] * 1000, times[7] * 1000
                if h < 7:
                    emit(h, a0, lastt, f * 38, f * 38, curve((0, 1), (0.15, 0.6), (0.9, 0.55), (1, 0)))
                emit(h, lastt, e, f * 38, f * 38, curve((0, 1), (0.3, 0.8), (1, 0)))
            elif style == "fan":
                emit(h, s, e, f * 15, f * 35, FAN_DIM)
            else:
                sys.exit(f"unknown style {style}")
        added.append(f"{t:.2f}s {style} {secs:g}s {'+'.join(tint)}")
    check_wheel(a.xsq.parent, used)
    links = 0
    end_ms = int(round(float(sq.root.findtext("head/sequenceDuration")) * 1000 / 25) * 25)
    for h, pops in plan.items():
        cursor = 0
        for s, e, p0, p1, t0, t1, dim, col in sorted(pops):
            if s - cursor >= 50:      # dark lead-in: parks the head at the pop's start pose (motors slew - user
                # 2026-12-04: "they need a link mh effect prior to them to get them into place"); pan / tilt only,
                # xLights' "Link end position to next Moving Head effect" on
                put(h, cursor, s, mh_settings(p0, p0, t0, t0, MH_WHITE, "", link=True))
                links += 1
            if s < cursor:
                sys.exit(f"MH-{h + 1}: two pops overlap at {s / 1000:.2f}s")
            put(h, s, e, mh_settings(p0, p1, t0, t1, col, "Dimmer: " + dim))
            cursor, last = e, (p1, t1)
        # close out dark to the end of the sequence, holding the last pop's end pose (user 2026-12-07, Frosty: the
        # heads "ended the sequence in the ON" - with no effect after the last pop the heads' lenses showed lit)
        if pops and end_ms - cursor >= 50:
            put(h, cursor, end_ms, mh_settings(last[0], last[0], last[1], last[1], MH_WHITE, "", link=False))
    sq.tree.write(a.xsq, encoding="UTF-8", xml_declaration=True)
    print(f"cleared {cleared} moving-head effects; {len(added)} pops + {links} linked lead-ins: " + "; ".join(added))


if __name__ == "__main__":
    main()

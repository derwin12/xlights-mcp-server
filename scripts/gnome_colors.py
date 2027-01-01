"""Per-song colours on a singing gnome by colouring its SUBMODELS (user 2026-12-11, Boney M 'Rivers of Babylon': "can
we alter the colors of the gnome? even different shades" -> "we can just not use the state and color the submodels to
provide variations"). No layout change: the Faces effects' "Use State as outline" (the Static state's fixed colours)
and outline are turned off, and each body submodel gets an On effect per song span in its own colour.

    python scripts/gnome_colors.py SEQ.xsq --model "Nelly Gnome" \
        --parts "0-20.4=Hat:#2080D0,Hair:#D8E818,Bows:#10E8A0,Feet:#D85020,Nose:#F0A878,Hi Brim:#2080D0,Lo Brim:#2080D0;..."
    (the brims take the hat's colour - user 2026-12-11)

Submodels (production): Nelly Gnome - Hat, Feet, Nose, Hair, Bows, Lo Brim, Hi Brim (Eyes / Pupils are left to the
Faces + eyes-state layers); Nellis Gnome - nose, body, beard, feet, hat. Spans not listed leave the gnome's body dark.
--sing-track "Lyrics - Lead" --brims "Hi Brim,Lo Brim" (user 2026-12-11: "only lo brim or hi brim - if she is singing it
is hi brim with eyes, if not singing it is lower brim and no eyes"): the first brim is lit only while the gnome sings
(the track's phrases merged across gaps < --sing-gap s), the second only when she doesn't, and the Faces effects
suppress when not singing (no face / eyes). Use the same track and gap for add_gnome_eyes.py.
Re-running replaces the colour effects. Backup .pregnomecolors. Re-run add_end_fade.py after.
"""
import argparse
import re
import shutil
import xml.etree.ElementTree as ET
from pathlib import Path

from add_spinners_flakes import Writer
from add_star_parts import on, palette


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("xsq", type=Path)
    ap.add_argument("--model", default="Nelly Gnome")
    ap.add_argument("--parts", required=True, help="'a-b=Sub:#hex,Sub:#hex;c-d=...' (seconds)")
    ap.add_argument("--fade", type=float, default=0.3)
    ap.add_argument("--sing-track", default="", help="lyric track the gnome sings (brims swap on it)")
    ap.add_argument("--sing-gap", type=float, default=2.0)
    ap.add_argument("--brims", default="Hi Brim,Lo Brim", help="'SINGING,NOT_SINGING' submodels")
    ap.add_argument("--eyes-state", default="", help="time the brims by this state's State effects (add_gnome_eyes)")
    ap.add_argument("--layout", type=Path, help="xlights_rgbeffects.xml to check the names against (default: beside SEQ)")
    a = ap.parse_args()
    spans = []
    for spec in (x for x in a.parts.split(";") if x.strip()):
        span, cols = spec.split("=", 1)
        t0, t1 = (int(float(v) * 1000) for v in span.split("-"))
        spans.append((t0, t1, [c.rsplit(":", 1) for c in cols.split(",")]))
    subs = sorted({s for _, _, sc in spans for s, _ in sc})
    layout = a.layout or a.xsq.parent / "xlights_rgbeffects.xml"
    model = next((m for m in ET.parse(layout).getroot().iter("model") if m.get("name") == a.model), None)
    if model is None:
        ap.error(f"no model '{a.model}' in {layout}")
    have = [s.get("name") for s in model.iter("subModel")]
    if bad := [s for s in subs if s not in have]:                 # xLights asks about each one on opening
        ap.error(f"{a.model} has no submodel {', '.join(bad)} (names are case-sensitive; it has: {', '.join(have)})")
    shutil.copy(a.xsq, a.xsq.with_name(a.xsq.name + ".pregnomecolors"))
    w = Writer(a.xsq)
    el = next(e for e in w.eff if e.get("type") == "model" and e.get("name") == a.model)
    dur = int(float(w.r.findtext("head/sequenceDuration")) * 1000)
    db = list(w.db)
    for f in el.iter("Effect"):                                   # Faces: no state outline, no outline
        if f.get("name") == "Faces":
            st = db[int(f.get("ref"))].text or ""
            st = re.sub(r"E_CHOICE_Faces_UseState=[^,]*", "E_CHOICE_Faces_UseState=", st)
            st = re.sub(r"E_CHECKBOX_Faces_Outline=[^,]*", "E_CHECKBOX_Faces_Outline=0", st)
            if a.sing_track:
                st = re.sub(r"E_CHECKBOX_Faces_SuppressWhenNotSinging=[^,]*", "E_CHECKBOX_Faces_SuppressWhenNotSinging=1", st)
                st = re.sub(r"E_CHECKBOX_Faces_Fade=[^,]*", "E_CHECKBOX_Faces_Fade=1", st)
                # suppressed singing props fade in/out over 120 lead frames (user 2026-12-17)
                st = re.sub(r",?E_SPINCTRL_Faces_LeadFrames=[^,]*", "", st) + ",E_SPINCTRL_Faces_LeadFrames=120"
            f.set("ref", w.ref(st))
    spans = [(t0, min(t1, dur), sc) for t0, t1, sc in spans]
    for sub in subs:                                              # fresh layer per submodel
        for lay in [l for l in el.findall("SubModelEffectLayer") if l.get("name") == sub]:
            el.remove(lay)
        ET.SubElement(el, "SubModelEffectLayer", {"name": sub})
    st = on(fi=a.fade, fo=a.fade)
    sing = []
    if a.sing_track:
        tr = next(e for e in w.eff if e.get("type") == "timing" and e.get("name") == a.sing_track)
        for s0, s1 in sorted((int(e.get("startTime")), int(e.get("endTime"))) for e in tr.find("EffectLayer")):
            if sing and s0 - sing[-1][1] < a.sing_gap * 1000:
                sing[-1][1] = max(sing[-1][1], s1)
            else:
                sing.append([s0 - 100, s1 + 200])
    if a.eyes_state:
        # brims follow the eyes State effects exactly (add_gnome_eyes pads the sung stretches its own way; a Hi Brim
        # ending 0.2 s before the eyes let Nellis's red raised-brim state row show - user, Bieber Megamix 25.5 s)
        sing = sorted([int(e.get("startTime")), int(e.get("endTime"))] for e in el.iter("Effect")
                      if e.get("name") == "State" and
                      f"E_CHOICE_State_StateDefinition={a.eyes_state}," in (db[int(e.get("ref"))].text or "") + ",")
    hi, lo = (a.brims.split(",") + [""])[:2] if a.sing_track else ("", "")

    def pieces(t0, t1, want_sing):
        """Parts of [t0, t1] inside (want_sing) or outside the sung stretches."""
        cuts = [(max(t0, p), min(t1, q)) for p, q in sing if q > t0 and p < t1]
        if want_sing:
            return cuts
        out, t = [], t0
        for p, q in cuts:
            if p > t:
                out.append((t, p))
            t = max(t, q)
        if t < t1:
            out.append((t, t1))
        return out
    n = 0
    for t0, t1, sc in spans:
        for sub, col in sc:
            parts = (pieces(t0, t1, True) if sub == hi else pieces(t0, t1, False) if sub == lo else [(t0, t1)])
            for p, q in parts:
                if q - p >= 150:
                    brim = on(fi=0.15, fo=0 if a.eyes_state and sub == hi else 0.15)  # Hi Brim holds to the end
                    w.add(el, sub, "On", p, q, brim if sub in (hi, lo) else st, palette(w, col))
                    n += 1
    w.save()
    print(f"{a.model}: {n} submodel colour effects on {', '.join(subs)} over {len(spans)} spans (Faces state outline off)")


if __name__ == "__main__":
    main()

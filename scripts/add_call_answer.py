"""Call and answer across the yard (user 2026-12-09, *NSYNC 'Merry Christmas, Happy Holidays'): the left props flash
the CALL colour while the call words are sung, the right props answer in the ANSWER colour, and the centre props
(mega trees / stars) flash gold on the last answer word of each run (the next call is more than --gap s away).

Each prop gets ONE new top layer (On, fades out) - nothing below is touched. It writes SEQ.before-callanswer first
(unless one exists), so reverting is copying that file back.

    python scripts/add_call_answer.py SEQ --call merry,christmas --answer happy,holidays \
        --left "PixTree-1,FlatTree-1" --right "PixTree-3,FlatTree-3" --center "AA Mega Tree" \
        --call-color "#F83020" --answer-color "#30F070" --center-color "#F8A000"
"""

import argparse
import shutil
from pathlib import Path
import xml.etree.ElementTree as ET

SETTINGS = ("E_TEXTCTRL_Eff_On_End=100,E_TEXTCTRL_Eff_On_Start=100,T_CHECKBOX_Canvas=0,T_CHECKBOX_LayerMorph=0,"
            "T_CHOICE_LayerMethod=Normal,T_SLIDER_EffectLayerMix=0,T_TEXTCTRL_Fadein=0.05,T_TEXTCTRL_Fadeout={o}")
PAL = ("C_BUTTON_Palette1={c},C_BUTTON_Palette2=#FFFFFF,C_BUTTON_Palette3=#FFFFFF,C_BUTTON_Palette4=#FFFFFF,"
       "C_BUTTON_Palette5=#FFFFFF,C_BUTTON_Palette6=#FFFFFF,C_BUTTON_Palette7=#FFFFFF,C_BUTTON_Palette8=#FFFFFF,"
       "C_CHECKBOX_Palette1=1,C_CHECKBOX_Palette2=0,C_CHECKBOX_Palette3=0,C_CHECKBOX_Palette4=0,C_CHECKBOX_Palette5=0,"
       "C_CHECKBOX_Palette6=0,C_CHECKBOX_Palette7=0,C_CHECKBOX_Palette8=0,C_SLIDER_SparkleFrequency=0")


def words(root, track):
    el = next(e for e in root.find("ElementEffects") if e.get("type") == "timing" and e.get("name") == track)
    layers = el.findall("EffectLayer")
    lay = layers[1] if len(layers) > 1 else layers[0]
    return [((e.get("label") or "").lower().strip(",.!?'\"()"), int(e.get("startTime")), int(e.get("endTime")))
            for e in lay.findall("Effect")]


def phrases(ws, first, rest):
    """(start, end) of every run of the given words beginning with `first` (e.g. merry -> christmas)."""
    out = []
    for i, (w, s, e) in enumerate(ws):
        if not w.startswith(first):
            continue
        end = e
        for w2, s2, e2 in ws[i + 1:i + 1 + len(rest)]:
            if any(w2.startswith(r) for r in rest) and s2 - end < 600:
                end = e2
        out.append((s, min(end, s + 2500)))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("xsq")
    ap.add_argument("--track", default="Lyrics")
    ap.add_argument("--call", required=True, help="comma list: first word starts the phrase")
    ap.add_argument("--answer", required=True)
    ap.add_argument("--left", required=True)
    ap.add_argument("--right", required=True)
    ap.add_argument("--center", default="")
    ap.add_argument("--call-color", default="#F83020")
    ap.add_argument("--answer-color", default="#30F070")
    ap.add_argument("--center-color", default="#F8A000")
    ap.add_argument("--gap", type=float, default=2.0, help="an answer with no call within this many s ends a run")
    a = ap.parse_args()

    bak = Path(a.xsq + ".before-callanswer")
    if not bak.exists():
        shutil.copyfile(a.xsq, bak)
    tree = ET.parse(a.xsq)
    r = tree.getroot()
    db, pals, eff = r.find("EffectDB"), r.find("ColorPalettes"), r.find("ElementEffects")

    def add(table, tag, text):
        ET.SubElement(table, tag).text = text
        return str(len(table) - 1)

    ws = words(r, a.track)
    call = a.call.lower().split(",")
    ans = a.answer.lower().split(",")
    calls = phrases(ws, call[0], call[1:])
    answers = phrases(ws, ans[0], ans[1:])
    finals = [(e - 100, e + 900) for s, e in answers
              if not any(0 <= cs - e < a.gap * 1000 for cs, _ in calls)]

    def snap(t):
        return int(round(t / 25.0)) * 25

    plan = [(a.left, calls, a.call_color, 0.35), (a.right, answers, a.answer_color, 0.35),
            (a.center, finals, a.center_color, 0.6)]
    report = []
    for models, spans, color, fo in plan:
        ref, pal = add(db, "Effect", SETTINGS.format(o=fo)), add(pals, "ColorPalette", PAL.format(c=color))
        for name in [m.strip() for m in models.split(",") if m.strip()]:
            row = next((x for x in eff if x.get("type") == "model" and x.get("name") == name), None)
            if row is None:
                report.append(f"{name}: no row, skipped")
                continue
            top = ET.Element("EffectLayer")
            row.insert(0, top)
            spans = sorted((snap(s), snap(e)) for s, e in spans)
            spans = [(s, min(e, spans[i + 1][0]) if i + 1 < len(spans) else e) for i, (s, e) in enumerate(spans)]
            for s, e in [(s, e) for s, e in spans if e - s >= 100]:
                ET.SubElement(top, "Effect", {"ref": ref, "name": "On", "startTime": str(s),
                                              "endTime": str(e), "palette": pal})
            report.append(f"{name}: {len(spans)}")
    ET.indent(tree, space="    ")
    with open(a.xsq, "w", encoding="utf-8") as fh:
        fh.write('<?xml version="1.0" encoding="UTF-8"?>\n')
        tree.write(fh, encoding="unicode", xml_declaration=False)
    print(f"calls {len(calls)}, answers {len(answers)}, run ends {len(finals)} "
          f"({', '.join(f'{s / 1000:.1f}' for s, _ in finals)})")
    print("; ".join(report))


if __name__ == "__main__":
    main()

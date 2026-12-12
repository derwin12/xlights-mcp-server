"""Lay one shader unbroken across given spans on model rows' base (bottom) layer, clearing what was there
(user 2026-12-11, Boney M 'Rivers of Babylon': "Kaleidoscope Jewels.fs - can we use this in the sequence?").

    python scripts/put_shader.py SEQ.xsq --shader "Kaleidoscope Jewels" --rows "AA Mega Super Tree" "AA Mega Tree" \
        --spans "141.5-158.5;195-214" [--clear-last 3] [--fade 0.6]

Settings come from shader_pool.json (the shader's entry). Effects on the row's last --clear-last layers that overlap
a span are trimmed around it (the replace_shaders base + accent layers); story layers above are untouched, so keep
the story's scenes out of the spans. Backup .preputshader. Run check_xsq_refs.py after.
"""
import argparse
import json
import shutil
import xml.etree.ElementTree as ET
from pathlib import Path

from add_spinners_flakes import Writer


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("xsq", type=Path)
    ap.add_argument("--shader", required=True)
    ap.add_argument("--rows", nargs="+", required=True)
    ap.add_argument("--spans", required=True)
    ap.add_argument("--clear-last", type=int, default=3)
    ap.add_argument("--fade", type=float, default=0.6)
    a = ap.parse_args()
    pool = json.loads(Path(__file__).with_name("shader_pool.json").read_text(encoding="utf-8"))["shaders"]
    fs = a.xsq.parent / "Shaders" / (a.shader + ".fs")
    if a.shader not in pool or not fs.exists():
        raise SystemExit(f"{a.shader}: not in shader_pool.json or {fs} missing")
    st = (f"E_0FILEPICKERCTRL_IFS={fs.as_posix()}," + pool[a.shader]["settings"]
          + f",T_TEXTCTRL_Fadein={a.fade:.2f},T_TEXTCTRL_Fadeout={a.fade:.2f}")
    spans = [tuple(int(float(v) * 1000) for v in p.split("-")) for p in a.spans.split(";") if p]
    shutil.copy(a.xsq, a.xsq.with_name(a.xsq.name + ".preputshader"))
    w = Writer(a.xsq)
    ref = w.ref(st)
    for row in a.rows:
        el = next((e for e in w.eff if e.get("type") == "model" and e.get("name") == row), None)
        if el is None:
            print(f"{row}: not in the sequence")
            continue
        layers = el.findall("EffectLayer")
        pal = next((e.get("palette") for L in layers for e in L.findall("Effect") if e.get("palette")), "0")
        cut = 0
        for lay in layers[-a.clear_last:]:
            for e in list(lay):
                s0, s1 = int(e.get("startTime")), int(e.get("endTime"))
                for x, y in spans:
                    if s1 <= x or s0 >= y:
                        continue
                    cut += 1
                    if s0 < x and s1 > y:                # straddles: keep the part before, copy the part after
                        tail = ET.SubElement(lay, "Effect", dict(e.attrib))
                        tail.set("startTime", str(y))
                        e.set("endTime", str(x))
                    elif s0 < x:
                        e.set("endTime", str(x))
                    elif s1 > y:
                        e.set("startTime", str(y))
                    else:
                        lay.remove(e)
                        break
                    s0, s1 = int(e.get("startTime")), int(e.get("endTime"))
            for e in list(lay):
                if int(e.get("endTime")) - int(e.get("startTime")) < 50:
                    lay.remove(e)
        base = layers[-1]
        for x, y in spans:
            ET.SubElement(base, "Effect", {"ref": ref, "name": "Shader", "startTime": str(x), "endTime": str(y),
                                           "palette": pal})
        for lay in layers[-a.clear_last:]:
            items = sorted(lay, key=lambda e: int(e.get("startTime")))
            for e in list(lay):
                lay.remove(e)
            lay.extend(items)
        print(f"{row}: {a.shader} over {len(spans)} spans ({cut} effects trimmed)")
    w.save()


if __name__ == "__main__":
    main()

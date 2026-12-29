"""Swap a mega-tree shader for another one in a finished sequence (Pentatonix 12 Days).

The user: Candywrap is too busy on the mega trees - use Black Cherry Cosmos in a light colour instead.
Black Cherry Cosmos has its colours built in (no palette input), so the light look comes from the layer's
colour adjustments (saturation down, value up) on its own palette entry.

    python ptx12_shader_swap.py SEQ.xsq [--from Candywrap.fs] [--to "Black Cherry Cosmos.fs"] [--sat -45] [--val 35]

Every Shader effect on the tree rows whose file ends with --from gets a new EffectDB entry (the --to shader,
same fades) and a new palette entry. Backup: SEQ.preshader (first run only).
"""
import argparse
import os
import re
import shutil

TREES = ("AA Mega Super Tree", "AA Mega Tree")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("seq")
    ap.add_argument("--from", dest="src", default="Candywrap.fs")
    ap.add_argument("--to", default="Black Cherry Cosmos.fs")
    ap.add_argument("--sat", type=int, default=-45, help="Color_SaturationAdjust (-100..100)")
    ap.add_argument("--val", type=int, default=35, help="Color_ValueAdjust (-100..100)")
    ap.add_argument("--hue", type=int, default=0, help="Color_HueAdjust (-100..100)")
    ap.add_argument("--speed", type=int, default=100)
    ap.add_argument("--keep-tint", action="store_true", help="keep the section's Average-blend On tint above it")
    a = ap.parse_args()

    if not os.path.exists(a.seq + ".preshader"):
        shutil.copy2(a.seq, a.seq + ".preshader")
    t = open(a.seq, encoding="utf-8").read()

    m = re.search(r"<EffectDB>(.*?)</EffectDB>", t, re.S)
    db = re.findall(r"<Effect>(.*?)</Effect>", m.group(1), re.S)
    pm = re.search(r"<ColorPalettes>(.*?)</ColorPalettes>", t, re.S)
    pals = re.findall(r"<ColorPalette>(.*?)</ColorPalette>", pm.group(1), re.S)

    folder = os.path.dirname(os.path.abspath(a.seq)).replace("\\", "/")
    fx = (f"E_0FILEPICKERCTRL_IFS={folder}/Shaders/{a.to},E_SLIDER_SHADERXYZZY_mouseX=0,"
          f"E_SLIDER_SHADERXYZZY_mouseY=0,E_SLIDER_Shader_Speed={a.speed},E_TEXTCTRL_Shader_LeadIn=0,"
          "E_TEXTCTRL_Shader_Offset_X=0,E_TEXTCTRL_Shader_Offset_Y=0,E_TEXTCTRL_Shader_Zoom=0,"
          "T_TEXTCTRL_Fadein=0.5,T_TEXTCTRL_Fadeout=0.5")
    pal = ("C_BUTTON_Palette1=#FFFFFF,C_BUTTON_Palette2=#FFFFFF,C_BUTTON_Palette3=#FFFFFF,"
           "C_BUTTON_Palette4=#FFFFFF,C_BUTTON_Palette5=#FFFFFF,C_BUTTON_Palette6=#FFFFFF,"
           "C_BUTTON_Palette7=#FFFFFF,C_BUTTON_Palette8=#FFFFFF,C_CHECKBOX_Palette1=1,"
           f"C_SLIDER_Color_HueAdjust={a.hue},C_SLIDER_Color_SaturationAdjust={a.sat},"
           f"C_SLIDER_Color_ValueAdjust={a.val}")
    if fx in db:
        ref = db.index(fx)
    else:
        db.append(fx)
        ref = len(db) - 1
    if pal in pals:
        pref = pals.index(pal)
    else:
        pals.append(pal)
        pref = len(pals) - 1

    n = 0
    dropped = 0

    def fix_row(row):
        nonlocal n, dropped
        spans = set()

        def sub(e):
            nonlocal n
            tag = e.group(0)
            r = int(re.search(r'ref="(\d+)"', tag).group(1))
            if not (re.search(r"IFS=[^,]*" + re.escape(a.src), db[r]) or r == ref):
                return tag
            n += 1
            spans.add((re.search(r'startTime="(\d+)"', tag).group(1), re.search(r'endTime="(\d+)"', tag).group(1)))
            tag = re.sub(r'ref="\d+"', f'ref="{ref}"', tag)
            return re.sub(r'palette="\d+"', f'palette="{pref}"', tag)

        row = re.sub(r'<Effect [^>]*name="Shader"[^>]*>', sub, row)
        if a.keep_tint:
            return row

        # the base build tints each shader span with an Average-blend On above it; it turns this one flat
        def drop(e):
            nonlocal dropped
            tag = e.group(0)
            st = re.search(r'startTime="(\d+)"', tag).group(1)
            en = re.search(r'endTime="(\d+)"', tag).group(1)
            r = int(re.search(r'ref="(\d+)"', tag).group(1))
            if (st, en) in spans and "LayerMethod=Average" in db[r]:
                dropped += 1
                return ""
            return tag

        return re.sub(r'<Effect [^>]*name="On"[^>]*?(?:/>|>\s*</Effect>)', drop, row)

    for name in TREES:
        pat = re.compile(r'(<Element type="model" name="%s">)(.*?)(</Element>)' % re.escape(name), re.S)
        t = pat.sub(lambda mm: mm.group(1) + fix_row(mm.group(2)) + mm.group(3), t, count=1)

    newdb = "<EffectDB>" + "".join(f"<Effect>{e}</Effect>" for e in db) + "</EffectDB>"
    newpal = "<ColorPalettes>" + "".join(f"<ColorPalette>{p}</ColorPalette>" for p in pals) + "</ColorPalettes>"
    t = re.sub(r"<EffectDB>.*?</EffectDB>", lambda _: newdb, t, count=1, flags=re.S)
    t = re.sub(r"<ColorPalettes>.*?</ColorPalettes>", lambda _: newpal, t, count=1, flags=re.S)
    open(a.seq, "w", encoding="utf-8", newline="").write(t)
    print(f"{n} {a.src} effects -> {a.to} (sat {a.sat}, value {a.val}, hue {a.hue}); {dropped} tint On effects removed")


if __name__ == "__main__":
    main()

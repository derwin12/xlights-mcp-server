"""Spinner / snowflake effects for ShowFolderQA's ChromaFlakes, EFlake46 and SS Spinner L/R (user 2026-11-30: "my 2
chromaflakes and the EFlake along with the 2 SS Spinner L and R are empty").

    python scripts/add_spinners_flakes.py SEQ.xsq --chorus "10.1-31.4;64.3-83.4;..." [--palette-row "Group - Arches"]

Moves and their settings come from the user's own sequences (spinner_flake_moves.json: the most used full settings per
prop/row/effect in F:/ShowFolderQA + E:/2023/ShowFolder3D, 163 ChromaFlake / 110 EFlake / ~210 SS Spinner sequences),
timed to the sequence's Bars/Beats tracks; colours are borrowed per bar from the palette row (the colour story).

ChromaFlakes (L, R ping-pong, same moves, R one beat later): verses - Arms chase, then a Spokes chase (A / B alternating
per bar on both); choruses - a centre Shockwave on their beats and the Inner Star flashing on each one's first beat. EFlake46: verses - Tips fill up on beats 1 and 3, Spokes
chase on 2; choruses - Shockwave on 2 and 4, Spokes chase on 1 and 3. SS Spinner L/R: each section picks two of the
user's favourite chase submodels (L and R mirrored), beats 1-2 / 3-4; choruses add whole-spinner Shockwaves (L on 2/4,
R on 1/3) and the Starburst on the downbeat. Every chorus opens with a Pinwheel on all five, and the bar after a chorus
gets a Ripple on the flakes. Re-running replaces these props' rows.
"""
import argparse
import json
import random
import xml.etree.ElementTree as ET
from pathlib import Path

MOVES = json.loads((Path(__file__).parent / "spinner_flake_moves.json").read_text())
CF = ["ChromaFlake 36 3 Prong - 01L", "ChromaFlake 36 3 Prong - 02R"]
EF = "EFlake46"
SS = ["SS Spinner L", "SS Spinner R"]
SS_CHASES = ["17 Spinners - Short PPD", "33 Outer Swirl Left", "34 Outer Swirl Right", "01 Cascading Arches",
             "08 Big Petals", "13 All Rings", "26 Arrows-Long", "23 Fireworks", "43 Small Hearts", "60 Center Rings"]


def mv(prop, row, eff):
    return MOVES[f"{prop}|{row}|{eff}"]["settings"]


class Writer:
    def __init__(self, path):
        self.path = path
        self.tree = ET.parse(path)
        self.r = self.tree.getroot()
        self.db = self.r.find("EffectDB")
        self.idx = {}
        for i, e in enumerate(self.db):
            self.idx.setdefault(e.text or "", i)
        self.eff = self.r.find("ElementEffects")
        self.disp = self.r.find("DisplayElements")
        self.count = 0

    def ref(self, s):
        if s not in self.idx:
            ET.SubElement(self.db, "Effect").text = s
            self.idx[s] = len(self.db) - 1
        return str(self.idx[s])

    def reset(self, model):
        for el in [e for e in self.eff if e.get("name") == model and e.get("type") == "model"]:
            self.eff.remove(el)
        el = ET.SubElement(self.eff, "Element", type="model", name=model)
        ET.SubElement(el, "EffectLayer")
        ET.SubElement(el, "EffectLayer")
        if not any(d.get("name") == model for d in self.disp):
            ET.SubElement(self.disp, "Element", collapsed="0", type="model", name=model, visible="1", active="1")
        else:
            for d in self.disp:
                if d.get("name") == model:
                    d.set("visible", "1")
        return el

    def add(self, el, row, name, t0, t1, settings, pal, layer=0):
        if t1 - t0 < 50:
            return
        if row == "(whole)":
            lay = el.findall("EffectLayer")[layer]
        else:
            lay = next((l for l in el.findall("SubModelEffectLayer") if l.get("name") == row), None)
            if lay is None:
                lay = ET.SubElement(el, "SubModelEffectLayer", {"name": row})
        if len(lay) and int(lay[-1].get("endTime")) > t0:      # never overlap on one row
            t0 = int(lay[-1].get("endTime"))
            if t1 - t0 < 50:
                return
        ET.SubElement(lay, "Effect", {"ref": self.ref(settings), "name": name, "startTime": str(int(t0)),
                                      "endTime": str(int(t1)), "palette": str(pal)})
        self.count += 1

    def save(self):
        ET.indent(self.tree, space="    ")
        with open(self.path, "w", encoding="utf-8") as fh:
            fh.write('<?xml version="1.0" encoding="UTF-8"?>\n')
            self.tree.write(fh, encoding="unicode", xml_declaration=False)


def timing(r, name):
    el = next(e for e in r.find("ElementEffects") if e.get("type") == "timing" and e.get("name") == name)
    return sorted(int(e.get("startTime")) for e in el.find("EffectLayer"))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("xsq")
    ap.add_argument("--chorus", required=True, help="chorus spans in seconds: 'a-b;c-d;...'")
    ap.add_argument("--palette-row", default="Group - Arches", help="row whose palette (colour story) each bar borrows")
    ap.add_argument("--seed", help="random seed name (default: the file stem) - pass the original name after a rename to keep the same spinner picks")
    a = ap.parse_args()
    w = Writer(a.xsq)
    bars = timing(w.r, "Bars")
    bars.append(bars[-1] + (bars[-1] - bars[-2]))
    choruses = [tuple(int(float(v) * 1000) for v in s.split("-")) for s in a.chorus.split(";") if s]
    ref_row = next(e for e in w.eff if e.get("name") == a.palette_row)
    pal_marks = sorted((int(f.get("startTime")), f.get("palette")) for f in ref_row.iter("Effect") if f.get("palette"))

    def pal(t):
        return next((p for s, p in reversed(pal_marks) if s <= t + 30), pal_marks[0][1])

    def in_chorus(t):
        return next((k for k, (c0, c1) in enumerate(choruses) if c0 <= t < c1), None)

    rng = random.Random((a.seed or Path(a.xsq).stem) + "/spinners")
    els = {m: w.reset(m) for m in CF + [EF] + SS}
    picks, prev = {}, None
    for i in range(len(bars) - 1):
        q = [bars[i] + (bars[i + 1] - bars[i]) * k // 4 for k in range(5)]
        beat = q[1] - q[0]
        p, ch = pal(q[0]), in_chorus(q[0] + 10)
        first = ch is not None and in_chorus(bars[i - 1] + 10) != ch if i else ch is not None
        after = ch is None and i and in_chorus(bars[i - 1] + 10) is not None
        sec = ("c", ch) if ch is not None else ("v", sum(1 for c0, _ in choruses if c0 <= q[0]))
        if sec not in picks:                          # two chase submodels per section, never the last pair
            options = [s for s in SS_CHASES if not prev or s not in prev]
            picks[sec] = rng.sample(options, 2)
            prev = picks[sec]
        sa, sb = picks[sec]
        # ChromaFlakes: L on beats 1/3, R on 2/4
        for side, cf in enumerate(CF):
            el = els[cf]
            b1, b2 = (0, 2) if side == 0 else (1, 3)
            if ch is None:
                w.add(el, "Arms", "SingleStrand", q[b1], q[b1] + min(550, beat), mv("ChromaFlake", "Arms", "SingleStrand"), p)
                # user (Fireball): same moves on both, ping-pong - the spoke half alternates per bar on both flakes
                spoke = "Spokes A" if i % 2 == 0 else "Spokes B"
                w.add(el, spoke, "SingleStrand", q[b2], q[b2] + min(700, beat), mv("ChromaFlake", spoke, "SingleStrand"), p)
            else:
                for b in (b1, b2):
                    w.add(el, "(whole)", "Shockwave", q[b], q[b] + min(400, beat), mv("ChromaFlake", "(whole)", "Shockwave"), p)
                w.add(el, "Inner Star", "On", q[b1], q[b1] + min(350, beat), mv("ChromaFlake", "Inner Star", "On"), p)
            if first:
                w.add(el, "(whole)", "Pinwheel", q[0], bars[i + 1], mv("ChromaFlake", "(whole)", "Pinwheel"), p, layer=1)
            if after:
                w.add(el, "(whole)", "Ripple", q[0], q[0] + min(550, beat * 2), mv("ChromaFlake", "(whole)", "Ripple"), p, layer=1)
        # EFlake46
        el = els[EF]
        if ch is None:
            for b in (0, 2):
                w.add(el, "Tips", "Fill", q[b], q[b] + min(450, beat), mv("EFlake", "Tips", "Fill"), p)
            w.add(el, "Spokes", "SingleStrand", q[1], q[1] + min(600, beat), mv("EFlake", "Spokes", "SingleStrand"), p)
        else:
            for b in (1, 3):
                w.add(el, "(whole)", "Shockwave", q[b], q[b] + min(400, beat), mv("EFlake", "(whole)", "Shockwave"), p)
            for b in (0, 2):
                w.add(el, "Spokes", "SingleStrand", q[b], q[b] + min(600, beat), mv("EFlake", "Spokes", "SingleStrand"), p)
        if first:
            w.add(el, "(whole)", "Pinwheel", q[0], bars[i + 1], mv("EFlake", "(whole)", "Pinwheel"), p, layer=1)
        if after:
            w.add(el, "(whole)", "Ripple", q[0], q[0] + min(400, beat), mv("EFlake", "(whole)", "Ripple"), p, layer=1)
        # SS Spinners: mirrored chase pair; chorus shockwaves + starburst
        for side, ss in enumerate(SS):
            el = els[ss]
            x, y = (sa, sb) if side == 0 else (sb, sa)
            w.add(el, x, "SingleStrand", q[0], q[2], mv("SS Spinner", x, "SingleStrand"), p)
            w.add(el, y, "SingleStrand", q[2], q[4], mv("SS Spinner", y, "SingleStrand"), p)
            if ch is not None:
                for b in ((1, 3) if side == 0 else (0, 2)):
                    w.add(el, "(whole)", "Shockwave", q[b], q[b] + min(500, beat), mv("SS Spinner", "(whole)", "Shockwave"), p)
                w.add(el, "57 Starburst", "On", q[0], q[0] + min(450, beat), mv("SS Spinner", "57 Starburst", "On"), p)
            if first:
                w.add(el, "(whole)", "Pinwheel", q[0], bars[i + 1], mv("SS Spinner", "(whole)", "Pinwheel"), p, layer=1)
    w.save()
    print(f"{w.count} effects on {', '.join(els)}; chase pairs per section: {list(picks.values())[:6]} ...")


if __name__ == "__main__":
    main()

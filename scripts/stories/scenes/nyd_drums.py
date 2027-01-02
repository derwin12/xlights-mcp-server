"""U2 'New Year's Day' - the opening minute moves, and the yard plays the drum beat (user 2026-12-30: "there is a very recognizable
drum beat that is not a part of the sequence intro", "there isnt any sense of movement in the first minute or so").

    python stories/scenes/nyd_drums.py SEQ

1.4 s   a wave of light crosses the whole yard once a bar, left to right and back; the stars tap on the backbeat; 7.9 s three-hit pickup
        Nobody plays before its entrance in nyd_common.ENTER: the opening builds row by row until 30 s
8.6 s   the kit comes in, on the record's own hits (drums.json from drum_hits.py):
        kick   two lights bounce from arch to arch, mirrored, their poles with them; yard borders and floods thump
        snare  white: stars, candy canes, spheres, house outline
        beat   the spiral trees and mini trees fill up one after another; eighths run through the pixel stakes, front to back
        every fourth bar ends with the wave
37.5 s  the same under verse 1, softer: the snare in the verse's colours, the stakes back to front
73.5 s  chorus 1: the house plan takes over
178 s   the guitar solo: every picked note lights a place in the yard, low notes on the left, high notes on the right
Run after rest_props.py, before add_end_fade.py. New rows go in above the last whole-house group. A re-run replaces its own rows' layers.
"""
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import nyd_common as C  # noqa: E402
from matrix_scenes import Cues  # noqa: E402
from nyd_common import CORAL, CRIM, FROST, GOLD, P, TEAL, VIOLET, WHITE  # noqa: E402
from nyd_props import FILL  # noqa: E402
from rob_fx import ON  # noqa: E402

LAST = "99 Whole House w Matrix (last group)"
TAG = "nyd_drums"
STAKES = [f"PixStake-R{k}" for k in range(1, 8)]


class Rows:
    def __init__(self, path):
        self.path, self.tree = path, ET.parse(path)
        r = self.tree.getroot()
        self.db, self.pals, self.eff, self.disp = r.find("EffectDB"), r.find("ColorPalettes"), r.find("ElementEffects"), r.find("DisplayElements")
        self.cache, self.todo, self.new = {}, {}, 0
        lay = ET.parse(Path(path).parent / "xlights_rgbeffects.xml").getroot()
        self.x = {m.get("name"): float(m.get("WorldPosX", 0)) for m in lay.iter("model")}
        self.known = set(self.x) | {g.get("name") for g in lay.iter("modelGroup")}

    def ref(self, el, text):
        if (id(el), text) not in self.cache:
            ET.SubElement(el, "Effect" if el is self.db else "ColorPalette").text = text
            self.cache[id(el), text] = str(len(el) - 1)
        return self.cache[id(el), text]

    def add(self, row, fx, st, a, b, cols, fade=(0, .25), bright=100):
        assert row in self.known, f"not in the layout: {row}"
        if a < C.enters(row) - .1:                                                 # not on stage yet
            return
        a, b = round(a * 40) * 25, round(b * 40) * 25
        if b - a < 50:
            return
        st += f",B_CHECKBOX_OverlayBkg=1,T_TEXTCTRL_Fadein={fade[0]:.2f},T_TEXTCTRL_Fadeout={min(fade[1], (b - a) / 1000):.2f}"
        st = ("B_CHOICE_BufferStyle=Per Model Default," if row.startswith("Group") else "B_CHOICE_BufferStyle=Default,") + st
        pal = ",".join(f"C_BUTTON_Palette{i}=#{c[0]:02X}{c[1]:02X}{c[2]:02X},C_CHECKBOX_Palette{i}=1" for i, c in enumerate(cols, 1)) + f",C_SLIDER_Brightness={bright}"
        self.todo.setdefault(row, []).append((a, b, fx, self.ref(self.db, st), self.ref(self.pals, pal)))

    def write(self):
        n = 0
        for row, fxs in self.todo.items():
            el = next((e for e in self.eff if e.get("type") == "model" and e.get("name") == row), None)
            if el is None:                                                      # a new row, above the last whole-house group
                el = ET.Element("Element", type="model", name=row)
                for par, new in ((self.eff, el), (self.disp, ET.Element("Element", collapsed="0", type="model", name=row, visible="1", active="0"))):
                    kids = [i for i, e in enumerate(par) if e.get("type") == "model" and e.get("name") != LAST]
                    par.insert(kids[-1] + 1, new)
                self.new += 1
            for lay in [x for x in el.findall("EffectLayer") if x.get("layerName") == TAG]:
                el.remove(lay)
            lay = ET.Element("EffectLayer", layerName=TAG)
            el.insert(0, lay)
            fxs.sort()
            for i, (a, b, fx, ref, pal) in enumerate(fxs):
                b = min(b, fxs[i + 1][0]) if i + 1 < len(fxs) else b           # a new hit cuts the tail of the last one
                if b > a:
                    ET.SubElement(lay, "Effect", ref=ref, name=fx, startTime=str(a), endTime=str(b), palette=pal)
                    n += 1
        self.tree.write(self.path, encoding="UTF-8", xml_declaration=True)
        print(f"opening: {n} effects on {len(self.todo)} rows ({self.new} new)")


def main(path):
    r, c = Rows(path), Cues.from_xsq(Path(path))
    on = lambda a, b: ON.format(a=a, b=b)                                        # noqa: E731
    fill = lambda d: FILL.format(d=d, band=0, skip=0, p1=0, p2=100)              # noqa: E731
    by_x = lambda pat: sorted((m for m in r.x if m.startswith(pat)), key=r.x.get)  # noqa: E731
    arches, poles, spirals = by_x("Arches-"), by_x("Pixie Pole "), by_x("Spiral Tree-")
    trees = sorted([m for m in r.x if "360 Mini Tree Coro" in m] + by_x("PixTree-") + by_x("FlatTree-"), key=r.x.get)
    trees = [t for t in trees if not t.endswith("Star")]
    yard = sorted(arches + poles + spirals + trees + [f"Cane-{k}" for k in range(1, 5)], key=r.x.get)
    lo, hi = r.x[yard[0]], r.x[yard[-1]]
    print(f"arches {len(arches)}, poles {len(poles)}, spirals {len(spirals)}, trees {len(trees)}, wave over {len(yard)} props")

    def wave(t, dur, cols, back=False):
        for m in yard:
            u = (r.x[m] - lo) / (hi - lo)
            t0 = t + dur * (1 - u if back else u)
            r.add(m, "On", on(100, 100), t0, t0 + .55, (cols[int(u * 2.99) % len(cols)],), (.08, .4))

    a, kit, v1, end = 1.3, P["riff"][0], P["v1"][0], P["ch1"][0]
    for k, t in enumerate(c.bars_in(a, kit - .2)):
        wave(t, 1.35, ((WHITE, FROST, TEAL), (WHITE, TEAL, VIOLET))[k % 2], k % 2 == 1)

    for t in C.drums("cym", a, 7.8):                                               # the backbeat taps from the start
        for row in ("Group - Stars", "Mega Star", "Mega Super Star", "Group - Pixie Spheres"):
            r.add(row, "On", on(90, 20), t, t + .4, (WHITE,), (0, .3))
    for k, t in enumerate(C.drums("snare", 7.8, 8.5)):                             # the pickup: three hits climb into the kit
        for row in (("Group - PixStakes",), ("Group - Candy Canes", "Group - Pixie Spheres"), ("Group - Stars", "Mega Star", "Mega Super Star"))[k % 3]:
            r.add(row, "On", on(100, 40), t, t + .24, ((TEAL, GOLD, WHITE)[k % 3],), (0, .1))

    bars = c.bars_in(kit - .1, end)
    fills = [t + (bars[1] - bars[0]) / 2 for i, t in enumerate(bars) if i % 4 == 3]
    waving = lambda t: any(f - .05 <= t < f + 1.0 for f in fills)               # noqa: E731
    for k, t in enumerate(fills):
        wave(t, .75, (GOLD, WHITE, CORAL) if t < v1 else (WHITE, TEAL, VIOLET), k % 2 == 1)

    warm, cold = (GOLD, CORAL, CRIM, VIOLET), (TEAL, WHITE, VIOLET, FROST)
    pos, step, last = 0, 1, {}
    for k, t in enumerate(C.drums("kick", kit, end)):
        cols = warm if t < v1 else cold
        r.add("Group - Floods", "On", on(95 if t < v1 else 75, 42), t, t + .3, (VIOLET if t < v1 else TEAL,), (0, .2))
        if waving(t):
            continue
        for m, way in ({arches[pos]: step} if t < 15.8 else {arches[pos]: step, arches[-1 - pos]: -step}).items():   # one light, then two, mirrored
            r.add(m, "Fill", fill("Right" if way > 0 else "Left"), t, t + .42, (cols[k % 4],), (0, .2))
            near = min(poles, key=lambda q: abs(r.x[q] - r.x[m]))
            r.add(near, "Fill", fill("Up"), t, t + .42, (cols[k % 4],), (0, .2))
        r.add("Group - Yard Boarders", "On", on(100, 10), t, t + .3, (cols[k % 4],), (0, .2))
        if not 0 <= pos + step < len(arches):
            step = -step
        pos += step
    for k, t in enumerate(C.drums("cym", kit, end)):                               # the cymbal rides exactly on the backbeat (2 and 4)
        soft = t >= v1
        col = WHITE if not soft else (WHITE, FROST)[k % 2]
        for row in ("Group - Stars", "Group - Pixie Spheres", "Mega Star", "Mega Super Star") + (() if soft else ("Group - House Outline",)):
            r.add(row, "On", on(100, 30), t, t + .32, (col,), (0, .22))
        if not waving(t):
            for i in range(1, 5):
                r.add(f"Cane-{i}", "On", on(100, 30), t, t + .32, (col,), (0, .22))
    beats = c.beats_in(kit - .05, end)
    for k, t in enumerate(beats):
        cols = warm if t < v1 else cold
        q = beats[k + 1] if k + 1 < len(beats) else end
        if not waving(t):
            for i, m in enumerate(spirals):
                if (i - k) % 3 == 0:
                    r.add(m, "Fill", fill("Up"), t, t + 1.1, (cols[(k + i) % 4],), (0, .4))
            for i, m in enumerate(trees):
                if (i - k) % 4 == 0:
                    r.add(m, "Fill", fill("Up"), t, t + 1.1, (cols[(k + i + 1) % 4],), (0, .4))
        for h in range(2):                                                       # eighths through the forest
            j = (2 * k + h) % 7
            m = STAKES[j if t < v1 else 6 - j]
            r.add(m, "On", on(100, 40), t + h * (q - t) / 2, t + h * (q - t) / 2 + .55, (cols[(2 * k + h) // 7 % 4],), (0, .35))
    # ------------------------------------------------ the guitar solo: every pick lights a place in the yard, low notes left, high right
    a, b = P["solo"]
    rows = [sorted(x, key=r.x.get) for x in (arches, spirals, [t for t in trees if "Mini" in t], poles, STAKES)]
    for t, u, v in C.picks(a, b):
        col = (VIOLET, TEAL, CORAL, GOLD, WHITE)[min(4, int(u * 5))]
        for n, x in enumerate(rows):
            m = x[round(u * (len(x) - 1))]
            r.add(m, "Fill" if 0 < n < 4 else "On", fill("Up") if 0 < n < 4 else on(100, 60), t, t + .5, (col,), (0, .3))
        if v > .75:                                                               # the hard picks ring in the stars too
            r.add("Group - Stars", "On", on(100, 30), t, t + .3, (col,), (0, .2))
    r.write()


main(sys.argv[1])

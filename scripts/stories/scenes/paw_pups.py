"""Sequence the three PAW pup props (Chase, Marshall, Rubble - ShowFolderScott Custom models, no submodels).

Each pup gets one row of still Pictures effects ('Scale To Fit', a full-buffer picture of that pup's nodes in a
state - its colours, eyes shut, badge lit, paws lit, siren A/B, all white), cut to the song frame by frame and
merged into runs; brightness per run comes from a palette entry (C_SLIDER_Brightness). Parts per node come from
paw_pup_parts.py.

Story (word times from the Lyrics track of fixed.json): dark intro, all three light on the first 'paw'; 'paw' lights
the paws, 'patrol' the hat badges, 'double' / 'trouble' set off every siren; verses dim with each pup's own job
pattern (Chase police lights, Marshall flicker, Rubble work beacon) and staggered blinks; verse 2 spotlights one pup
per bar, a white flash on 'ryder' and 'pups'; each pup flashes white and lights on its own name in the roll call;
choruses ping-pong by beat; the peak builds with sirens; 'roll' runs a white flash pup to pup; 'go' flashes all.

    python scripts/stories/scenes/paw_pups.py SEQ.xsq [--layout SHOW/xlights_rgbeffects.xml]
        [--words SongWork/<name>/fixed.json]

Close the sequence in xLights first. Re-running replaces its own rows and pictures (PawPups/...). Backup .prepups.
Run add_end_fade.py after (with --also Chase Marshall Rubble) and check_xsq_refs.py.
"""
import argparse
import base64
import io
import random
import shutil
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))
import paw_pup_parts as pp  # noqa: E402

PUPS = ["Chase", "Marshall", "Rubble"]
WORDS = "F:/ShowFolderAI/SongWork/PAW Patrol-Theme Song/fixed.json"

R, B, Y, G = (236, 28, 60), (0, 60, 210), (255, 216, 0), (48, 198, 90)
O, S, W = (240, 102, 60), (54, 168, 216), (255, 255, 255)
TAN, CREAM, BROWN = (200, 110, 40), (255, 200, 140), (150, 70, 20)

COLOURS = {
    "Chase": dict(hat=B, badge=Y, ear=BROWN, head=TAN, muzzle=CREAM, eye=W, pupil=S, collar=B, tag=Y, paw=CREAM),
    "Marshall": dict(hat=R, badge=Y, ear=BROWN, head=W, muzzle=W, eye=W, pupil=S, collar=R, tag=Y, paw=W),
    "Rubble": dict(hat=Y, badge=W, ear=TAN, head=TAN, muzzle=CREAM, eye=W, pupil=S, collar=G, tag=Y, paw=CREAM),
}

INTRO_END, CHORUS1, VERSE1, VERSE2, ROLL, CHORUS2, PEAK, FINAL, END = 1.1, 1.1, 5.3, 9.8, 13.6, 16.9, 27.0, 31.9, 35.6


def state_colours(pup, state, parts):
    """{part: colour} for a state; None = node off."""
    c = dict(COLOURS[pup])
    if state == "blink":
        c["eye"] = c["pupil"] = None
    elif state == "badge":
        c["badge"] = c["tag"] = W
        c["hat"] = tuple(min(255, v + 40) for v in c["hat"])
    elif state == "paws":
        c["paw"] = W
    elif state == "white":
        c = {k: W for k in c}
    elif state in ("sirenA", "sirenB"):
        a = state == "sirenA"
        if pup == "Chase":          # police lights: hat halves red / blue, swapping
            c["hat_l"], c["hat_r"] = (R, B) if a else (B, R)
            c["badge"] = W if a else Y
        elif pup == "Marshall":     # fire flicker: helmet red / orange, badge glowing
            c["hat"] = R if a else O
            c["badge"] = Y if a else W
        else:                       # work beacon: badge flashes orange / white over the yellow hat
            c["badge"] = O if a else W
            c["hat"] = Y if a else (255, 170, 0)
    return c


def picture(pup, state, w, h, parts):
    c = state_colours(pup, state, parts)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    hat_xs = [x for x, _ in parts.get("hat", [])]
    mid = (min(hat_xs) + max(hat_xs)) / 2 if hat_xs else w / 2
    for part, pts in parts.items():
        for x, y in pts:
            col = c.get(part)
            if part == "hat" and "hat_l" in c:
                col = c["hat_l"] if x < mid else c["hat_r"]
            if col is None:
                continue
            d.rectangle([x - 1, y - 1, x + 1, y + 1], fill=col + (255,))
    buf = io.BytesIO()
    im.save(buf, "PNG", optimize=True)
    return base64.b64encode(buf.getvalue()).decode()


def word_times(path):
    import json
    out = []
    for line in json.load(open(path, encoding="utf-8")):
        for wd in line["words"]:
            out.append((wd["w"].strip(".,!?'\"").lower(), wd["s"], wd["e"]))
    return out


def timeline(beats, words, frame):
    """{pup: [(state, bright) per frame]}"""
    n = int(round(END / frame))
    tl = {p: [None] * n for p in PUPS}

    def put(pup, a, b, state, br=100):
        for k in range(max(0, int(a / frame)), min(n, int(b / frame))):
            tl[pup][k] = None if state is None else (state, br)

    def job(pup, a, b, br, every):
        """the pup's own siren pattern from a to b, swapping every `every` s"""
        t, k = a, 0
        while t < b:
            put(pup, t, min(b, t + every), "sirenA" if k % 2 == 0 else "sirenB", br)
            t += every
            k += 1

    bt = [t for t in beats if t >= 0.6]
    beat = (bt[-1] - bt[0]) / (len(bt) - 1)
    rnd = random.Random("paw pups")
    # base layer per part of the song
    for p in PUPS:
        put(p, 1.13, VERSE1, "base", 100)
    for i, p in enumerate(PUPS):     # verse 1: dim, each pup's own job pattern
        put(p, VERSE1, VERSE2, "base", 45)
        job(p, VERSE1 + i * beat * 2, VERSE2, 45, [beat, beat / 4, beat / 2][i])
    for k, t in enumerate(x for x in bt if VERSE2 <= x < ROLL):   # verse 2: one pup per bar in the spotlight
        if k % 4 == 0:
            lit = PUPS[(k // 4) % 3]
            for p in PUPS:
                put(p, t, min(ROLL, t + 4 * beat), "base", 100 if p == lit else 25)
    for p in PUPS:
        put(p, ROLL, CHORUS2, "base", 20)
    for k, t in enumerate(x for x in bt if CHORUS2 <= x < PEAK):  # choruses: ping-pong by beat
        on = PUPS[[0, 1, 2, 1][k % 4]]
        for p in PUPS:
            put(p, t, t + beat, "base", 100 if p == on else 55)
    put_all = lambda a, b, s, br=100: [put(p, a, b, s, br) for p in PUPS]  # noqa: E731
    for i, p in enumerate(PUPS):     # peak: sirens build
        steps = 6
        for s in range(steps):
            a = PEAK + (FINAL - PEAK) * s / steps
            job(p, a, a + (FINAL - PEAK) / steps, 50 + 50 * s // (steps - 1), beat / 2 if i != 1 else beat / 4)
    put_all(FINAL, END, "base")
    put_all(0.0, 1.13, None)
    # blinks: every pup about every 2.5 s, staggered, only on the plain picture
    for i, p in enumerate(PUPS):
        t = 2.0 + i * 0.8
        while t < END - 1:
            k = int(t / frame)
            if tl[p][k] and tl[p][k][0] == "base":
                br = tl[p][k][1]
                put(p, t, t + 0.15, "blink", br)
            t += 2.3 + rnd.random() * 0.8
    # word moments (after the base so they win)
    for wd, s, e in words:
        e = max(e, s + 0.25)
        if wd == "paw":
            put_all(s, e, "paws")
        elif wd == "patrol":
            put_all(s, e, "badge")
        elif wd in ("double", "trouble"):
            for p in PUPS:
                job(p, s, e + beat, 100, beat / 4)
        elif wd in ("ryder", "pups", "big", "go"):
            put_all(s, s + 0.12, "white")
            put_all(s + 0.12, s + 0.12 + 2 * beat, "badge" if wd != "pups" else "base")
        elif wd.capitalize() in PUPS:   # roll call: the named pup lights and stays up with its job pattern
            p = wd.capitalize()
            put(p, s, s + 0.15, "white")
            put(p, s + 0.15, s + 0.15 + beat, "badge")
            job(p, s + 0.15 + beat, CHORUS2, 100, [beat / 2, beat / 4, beat][PUPS.index(p)])
        elif wd == "roll":
            for i, p in enumerate(PUPS):
                put(p, s + i * 0.15, s + i * 0.15 + 0.15, "white")
    # the first 'paw' brings them up with a white flash
    put_all(1.13, 1.25, "white")
    return tl


def runs(seq, frame):
    out, k = [], 0
    while k < len(seq):
        j = k
        while j < len(seq) and seq[j] == seq[k]:
            j += 1
        if seq[k] is not None:
            out.append((int(round(k * frame * 1000)), int(round(j * frame * 1000)), *seq[k]))
        k = j
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("xsq")
    ap.add_argument("--layout")
    ap.add_argument("--words", default=WORDS)
    a = ap.parse_args()
    xsq = Path(a.xsq)
    layout = a.layout or str(xsq.parent / "xlights_rgbeffects.xml")
    bak = xsq.with_suffix(".xsq.prepups")
    if not bak.exists():
        shutil.copy2(xsq, bak)
    tree = ET.parse(xsq)
    r = tree.getroot()
    frame = int(r.find("head/sequenceTiming").text.split()[0]) / 1000
    db, eff, pals = r.find("EffectDB"), r.find("ElementEffects"), r.find("ColorPalettes")
    media = r.find(".//SequenceMedia")
    de = r.find("DisplayElements")
    beats_el = next(e for e in eff if e.get("type") == "timing" and e.get("name") == "Beats")
    beats = sorted(int(x.get("startTime")) / 1000 for x in beats_el.iter("Effect"))
    tl = timeline(beats, word_times(a.words), frame)

    # drop an earlier run's rows and pictures
    for parent in (de, eff):
        for el in [x for x in parent if x.get("type") == "model" and x.get("name") in PUPS]:
            parent.remove(el)
    for node in [x for x in media.findall("Image") if (x.get("path") or "").startswith("PawPups/")]:
        media.remove(node)

    db_ref, pal_ref = {}, {}

    def ref(text, table, cache):
        if text not in cache:
            ET.SubElement(table, "Effect" if table is db else "ColorPalette").text = text
            cache[text] = str(len(table) - 1)
        return cache[text]

    pal_base = pals[0].text
    last_de = next(i for i, x in enumerate(de) if x.get("name", "").startswith("99 Whole House"))
    last_ef = next(i for i, x in enumerate(eff) if x.get("name", "").startswith("99 Whole House"))
    for i, pup in enumerate(PUPS):
        w, h, parts = pp.parts(pup, layout)
        de.insert(last_de + i, ET.Element("Element", collapsed="0", type="model", name=pup, visible="1", active="1"))
        el = ET.Element("Element", type="model", name=pup)
        eff.insert(last_ef + i, el)
        lay = ET.SubElement(el, "EffectLayer")
        used = set()
        for t0, t1, state, br in runs(tl[pup], frame):
            name = f"PawPups/{pup.lower()}_{state}.png"
            if state not in used:
                ET.SubElement(media, "Image", path=name).append(ET.Element("Data"))
                media[-1].find("Data").text = picture(pup, state, w, h, parts)
                used.add(state)
            text = ("E_CHECKBOX_Pictures_PixelOffsets=0,E_CHECKBOX_Pictures_WrapX=0,E_CHOICE_Pictures_Direction=none,"
                    "E_CHOICE_Scaling=Scale To Fit,E_SLIDER_PicturesXC=0,E_SLIDER_PicturesYC=0,"
                    "E_SLIDER_Pictures_EndScale=100,E_SLIDER_Pictures_StartScale=100,"
                    f"E_TEXTCTRL_Pictures_Filename={name},E_TEXTCTRL_Pictures_FrameRateAdj=1.0,"
                    "E_TEXTCTRL_Pictures_Speed=1.0")
            ptext = pal_base.replace("C_SLIDER_Brightness=100", f"C_SLIDER_Brightness={br}")
            ET.SubElement(lay, "Effect", ref=ref(text, db, db_ref), name="Pictures", startTime=str(t0),
                          endTime=str(t1), palette=ref(ptext, pals, pal_ref))
        print(f"{pup} {w}x{h}: {len(lay)} effects, states {sorted(used)}")
    ET.indent(tree, space="    ")
    with open(xsq, "w", encoding="utf-8") as fh:
        fh.write('<?xml version="1.0" encoding="UTF-8"?>\n')
        tree.write(fh, encoding="unicode", xml_declaration=False)


if __name__ == "__main__":
    main()

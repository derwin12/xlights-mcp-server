"""Patient Zero - Matrix Seeds (28x27, middle upper window): a snow globe with a little house inside.

    python matrix_scenes.py stories/scenes/patient_zero_seeds_globe.py F:/ShowFolderQA/Taylor-Swift-Patient-Zero.xsq \
        --model "Matrix Seeds" --size 28x27 --out ...

Snow drifts all song. In the choruses the globe shakes on the beats with coloured sparkle; 'devil'/'halo' put a trident
or halo over the roof; on 'patient zero' the house windows glow red and a ring bursts. In the verses a playing card
flips on 'bet'. Hearts puff out of the chimney on 'loves'; on 'someone' a tiny figure walks up to the door. At the end
the globe settles under a gold star.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from patient_zero_common import GOLD, GREEN, ICE, NIGHT, RED, SNOW, WHITE, art, runs  # noqa: E402

PREFIX = "pz_seeds_globe"
CX, GY = 14, 12            # globe centre
HOUSE_Y = 16


def globe_img(s):
    def draw(d, im):
        d.ellipse([1, 0, 26, 23], outline=(150, 200, 255, 255))           # glass
        d.arc([3, 2, 24, 21], 200, 250, fill=(255, 255, 255, 255))        # glint
        d.rectangle([4, 21, 23, 23], fill=(230, 230, 240, 255))           # snow floor
        d.polygon([(3, 24), (24, 24), (26, 26), (1, 26)], fill=(160, 40, 40, 255))   # base
        d.line([(3, 25), (24, 25)], fill=(255, 200, 30, 255))             # gold band
    return s.drawn("globe", 28, 27, draw)


def build(s):
    """Laid out for 28x27; a taller window (production Matrix Seeds is 28x41) centres the globe vertically."""
    shift = (s.H - 27) // 2
    if shift:
        pic, ring = s.pic, s.ring
        s.pic = lambda key, t0, t1, x, y, *, to=None, **kw: pic(key, t0, t1, x, y + shift,
                                                                 to=(to[0], to[1] + shift) if to else None, **kw)
        s.ring = lambda t, x, y, color, **kw: ring(t, x, y + shift, color, **kw)
    c = s.cues
    end = c.duration - 0.2
    s.wash(0, end, NIGHT, z=0, fade_in=2, fade_out=2)
    globe = globe_img(s)
    s.show(globe, 0.3, end, CX, 13, enter="fade", enter_s=1.5, z=16)
    s.snow(0, end, count=4, speed=5, z=4)
    ch = runs(s)

    # the house: hops with the globe in the choruses, glows red on patient zero
    marks = [1.0] + [t for a, z in ch for t in (a, z)] + [end]
    for i, (a, b) in enumerate(zip(marks, marks[1:])):
        in_chorus = i % 2 == 1
        hits = c.beats_in(a + 0.2, b) if in_chorus else []
        s.show(art(s, "house"), a, b, CX, HOUSE_Y, enter="fade" if i == 0 else None, hits=hits, amp=1, z=20)
        if in_chorus:
            s.twinkle(a, b, (RED, GOLD, GREEN, WHITE), count=14, z=5)
            s.snow(a, b, count=10, speed=18, z=6)
    for a, z in ch:
        pz = c.w("patient", z - 6)
        s.show(art(s, "house_red"), pz, z + 1.0, CX, HOUSE_Y, enter=None, z=21)
        s.ring(pz + 0.2, CX, HOUSE_Y, RED, r=16, width=2, dur=0.9)
        s.show(art(s, "germ_s"), pz, z + 1.0, CX + 8, HOUSE_Y - 8, enter="pop", exit="fade", z=24)
        for word, key, y in (("devil", "trident_s", 5), ("halo", "halo_s", 7)):
            try:
                t = c.w(word, a)
            except KeyError:
                continue
            if t < z:
                s.show(art(s, key), t, t + 2.4, CX, y, enter="top", exit="fade", z=24)
        try:
            t = c.w("party", a)
            if t < z:
                s.ring(t, CX, GY, GOLD, r=18, width=2, dur=0.8)
        except KeyError:
            pass

    for t in [t for w, t, _ in c.words if w.startswith("bet")]:     # playing card flips over
        s.flash([art(s, "card_back"), art(s, "card")], [t, t + 0.35], CX + 7, 9, z=24, end=t + 2.2)

    loves = [t for w, t, _ in c.words if w.startswith("love")]
    for i, t in enumerate(loves):          # hearts from the chimney, out through the glass
        s.glide(art(s, "heart_s"), [(t, CX + 3, HOUSE_Y - 5), (t + 2.4, CX + 2 + (i % 3) * 3, -4)], z=25)

    some = [t for w, t, _ in c.words if w.startswith("someone")]
    if some:                                # a tiny figure walks up to the door
        a = some[0]
        s.glide(art(s, "figure"), [(a, -2, 19), (a + 3.5, CX - 1, 19), (a + 6, CX - 1, 19)], z=23)
        s.ring(a + 3.6, CX, HOUSE_Y + 2, GOLD, r=8, width=1, dur=0.6)

    # the end: the snow settles, a star on top
    t = end - 9
    s.show(art(s, "star_s"), t, end, CX, 1, enter="top", z=25)
    s.twinkle(t, end, (GOLD, WHITE), count=6, z=5)

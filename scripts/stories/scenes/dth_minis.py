"""There I Ruined It 'Deck the Halls (War Pigs)' - Matrix-mini-left / -right (25x24 each) as one stage: two amp
cabinets that play catch.

    python matrix_scenes.py stories/scenes/dth_minis.py SEQ --model "Matrix-mini-left,Matrix-mini-right" --out SEQ

  intro  a speaker in each window pumping on the beats, a lightning bolt jumping across on each riff hit
  v1     a bauble tossed from window to window on the bars, holly in the corners from 'holly'
  hey    lightning bolts in both
  fala   FA (left) / LA (right) popping on the syllables, notes bouncing across
  xs     chestnuts tossed across on the beats; from 'frost' a snowball instead; the igloo (right) on 'eskimos'
  outro  both speakers pumping, out
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import dth_common as DC  # noqa: E402
from dth_common import BRASS, NIGHT, RUST, VIOLET, WHITE, WINE, art, part, sky, speaker, times  # noqa: E402

PREFIX = "dth_minis"
L, R = "Matrix-mini-left", "Matrix-mini-right"
BACK = {"intro": (NIGHT, (40, 8, 60)), "v1": ((20, 10, 26), (50, 40, 60)), "hey": (NIGHT, (60, 10, 90)),
        "fala": (DC.OXBLOOD, (90, 10, 50)), "xs": ((14, 6, 30), (40, 20, 50)), "outro": (NIGHT, (50, 6, 70))}


def build(s):
    c = s.cues
    end = c.duration - 0.2
    sl, sr = s.on(L), s.on(R)
    both = (sl, sr)
    W, H = sl.W, sl.H
    SW = s.W
    y0 = s.center(L)[1] - H / 2
    xl, xr = s.center(L)[0], s.center(R)[0]
    frame = sl.drawn("dth_mframe", W, H, lambda d, im: d.rectangle([0, 0, W - 1, H - 1], outline=(70, 70, 84, 255)))
    for name, (a, b) in DC.PARTS:
        a, b = max(a, 0.15), min(b, end)
        top, bot = BACK[name]
        for st in both:
            st.pic(sky(st, f"m{name}", top, bot), a, b, W / 2, H / 2, fade_in=0.3, fade_out=0.3, z=1)
            st.pic(frame, a, b, W / 2, H / 2, fade_in=0.3, fade_out=0.3, z=30)

    def pump(a, b):
        bt = c.beats_in(a, b)
        for j, t in enumerate(bt):
            t1 = bt[j + 1] if j + 1 < len(bt) else b
            for k, st in enumerate(both):
                big = (j + k) % 2 == 0
                st.pic(speaker(st, 17, 1.0 if big else 0.3), t, t1, W / 2, H / 2, z=10)

    a, b = part("intro")
    pump(0.15, 7.0)
    bolt = art(s, "bolt", 1)
    for j, t in enumerate(DC.RIFF + DC.FILL):
        x0, x1 = (xl, xr) if j % 2 == 0 else (xr, xl)
        s.pic(bolt, t, t + 0.5, x0, y0 + H / 2, to=(x1, y0 + H / 2), z=20)

    a, b = part("v1")
    bau = s.drawn("dth_mbau", 5, 6, lambda d, im: (d.rectangle([2, 0, 2, 0], fill=BRASS + (255,)),
                                                    d.ellipse([0, 1, 4, 5], fill=DC.RED + (255,))))
    bars = c.bars_in(a, b)
    for j, t in enumerate(bars):
        t1 = bars[j + 1] if j + 1 < len(bars) else b
        x0, x1 = (xl, xr) if j % 2 == 0 else (xr, xl)
        s.glide(bau, [(t, x0, y0 + H * 0.7), (t + (t1 - t) * 0.5, (x0 + x1) / 2, y0 + 2),
                      (t1, x1, y0 + H * 0.7)], z=20)
    ho = art(s, "holly", 1)
    for t in times(s, "holly", a, b)[:1]:
        sl.show(ho, t, b, 6, 5, enter="pop", exit="fade", z=22)
        sr.show(ho, t + 0.2, b, W - 6, 5, enter="pop", exit="fade", z=22)

    a, b = part("hey")
    for j, t in enumerate(times(s, "oh", a, b) + times(s, "lord", a, b) + times(s, "yeah", a, b)):
        for st in both:
            st.show(art(st, "bolt", 2), t, t + 0.6, W / 2, H / 2, enter="pop", exit="fade", exit_s=0.2, z=20)
            st.wash(t, t + 0.1, WHITE, z=25, fade_out=0.08)

    a, b = part("fala")
    fa = times(s, "fa", a, b)
    syl = sorted(fa + times(s, "la", a, b))
    for j, t in enumerate(syl):
        nxt = syl[j + 1] if j + 1 < len(syl) else b
        isfa = any(abs(t - u) < 0.02 for u in fa)
        st = sl if isfa else sr
        key = st.word("FA" if isfa else "LA", BRASS if isfa else WHITE, 1, shade=RUST if isfa else WINE, font=6)
        st.show(key, t - 0.03, max(nxt, t + 0.4), W / 2, H / 2, enter="pop", exit="fade", exit_s=0.1, z=20)
    nt = art(s, "note", 1)
    for j, t in enumerate(c.bars_in(a, b)):
        s.pic(nt, t, t + 1.8, -3, y0 + 5, to=(SW + 3, y0 + 4), z=12)

    a, b = part("xs")
    nut = art(s, "chestnut", 2)
    ball = s.drawn("dth_msnowball", 5, 5, lambda d, im: d.ellipse([0, 0, 4, 4], fill=(235, 245, 255, 255)))
    t_frost = DC.first(s, "frost", a, b, b)
    t_esk = DC.first(s, "eskimo", a, b, b)
    bt = c.beats_in(a, t_esk)[::2]
    for j, t in enumerate(bt):
        t1 = bt[j + 1] if j + 1 < len(bt) else t_esk
        x0, x1 = (xl, xr) if j % 2 == 0 else (xr, xl)
        key = ball if t >= t_frost else nut
        s.glide(key, [(t, x0, y0 + H * 0.75), (t + (t1 - t) * 0.5, (x0 + x1) / 2, y0 + 3),
                      (t1, x1, y0 + H * 0.75)], z=20)
    sl.show(art(sl, "fire1", 2), a + 0.2, t_frost, W / 2, H - 8, enter="bottom", exit="fade", z=8)
    for st in both:
        st.snow(t_frost, end, count=3, speed=8, z=4)
    ig = DC.art_big(sr, "igloo", 1.3)
    iw, ih = sr.size(ig)
    sr.show(ig, t_esk, end, W / 2, H - ih / 2 - 1, enter="bottom", exit="fade", z=10)
    sl.show(art(sl, "candle", 2), t_esk + 0.2, end, W / 2, H / 2 + 2, enter="pop", exit="fade", z=10)

    a, b = part("outro")
    _ = (VIOLET,)
    s.windows = [(0.0, c.duration)]

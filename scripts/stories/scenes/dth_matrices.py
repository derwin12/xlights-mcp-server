"""There I Ruined It 'Deck the Halls (War Pigs)' - Matrix - 2R (48x32): the metal stage. The title in iron letters
(DECK THE / HALLS) over a riffing equalizer in the intro, two amp stacks with the flying-V between them in the
stanza (lights on the stage on 'deck' / 'holly' / 'carol'), lightning on the shout, a FA-LA-LA marquee walking
across on the syllables, then the fire, the frosted window, the choir of candles and the igloo for The Christmas
Song lines, and the guitar on the last 'yeah'.
Matrix - 1L (48x32, the singing face): the intro only (nobody sings before 11.4 s) - an amp pumping and lightning.

    python matrix_scenes.py stories/scenes/dth_matrices.py SEQ --model "Matrix - 2R" --size 48x32 --overlay --out SEQ
    python matrix_scenes.py stories/scenes/dth_matrices.py SEQ --model "Matrix - 1L" --size 48x32 --overlay --out SEQ
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import dth_common as DC  # noqa: E402
from dth_common import (BRASS, HOLLY, NIGHT, RUST, STEEL, VIOLET, WHITE, WINE, art, eq_bars, garland,  # noqa: E402
                        lightning_pic, part, sky, speaker, stone_wall, times)


def model_arg():
    return sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else ""


ONE_L = "1L" in model_arg()
PREFIX = "dth_mx1l" if ONE_L else "dth_mx2r"


def build(s):
    (one_l if ONE_L else two_r)(s)


def one_l(s):
    c = s.cues
    W, H = s.W, s.H
    X = W / 2
    b = c.words[0][1] - 0.3 if c.words else 11.0
    s.pic(sky(s, "l1", NIGHT, (40, 8, 60)), 0.15, b, X, H / 2, fade_in=0.3, fade_out=0.3, z=1)
    bt = c.beats_in(0.15, 7.0)
    for j, t in enumerate(bt):
        t1 = bt[j + 1] if j + 1 < len(bt) else 7.0
        s.pic(speaker(s, 21, 1.0 if j % 2 == 0 else 0.3), t, t1, X, H / 2, z=10)
    for j, t in enumerate(DC.RIFF + DC.FILL):
        s.pic(lightning_pic(s, 16, H, 80 + j), t, t + 0.4, X + (8 if j % 2 else -8), H / 2, fade_out=0.15, z=20)
    s.letters("WAR", DC.FILL[0], b, X, H / 2, color=WHITE, shade=WINE, font=6, scale=2, enter="pop",
              exit="fade", z=30)
    s.windows = [(0.0, b)]


def two_r(s):
    c = s.cues
    W, H = s.W, s.H
    X, end = W / 2, c.duration - 0.2

    # intro: title over an equalizer
    a, b = part("intro")
    s.pic(sky(s, "r_in", NIGHT, (40, 8, 60)), 0.15, b, X, H / 2, fade_in=0.3, z=1)
    bt = c.beats_in(0.15, b)
    for j, t in enumerate(bt):
        t1 = bt[j + 1] if j + 1 < len(bt) else b
        lv = [0.15 + 0.85 * abs(((i * 7 + j * 3) % 10) / 9 - 0.5) * 2 for i in range(12)]
        s.pic(eq_bars(s, W, 10, lv, key="req"), t, t1, X, H - 5, z=8)
    s.letters("DECK THE", 0.3, b, X, 6, color=WHITE, shade=VIOLET, font=6, enter="drop", stagger=0.1,
              motion="alternate", hits=DC.RIFF[1:] + DC.FILL, amp=1, exit="fade", z=30)
    s.letters("HALLS", DC.RIFF[1], b, X, 15, color=BRASS, shade=WINE, font=6, scale=1, enter="drop", stagger=0.1,
              motion="alternate", phase=1, hits=DC.RIFF[2:] + DC.FILL, amp=1, exit="fade", z=30)
    for j, t in enumerate(DC.RIFF):
        s.wash(t, t + 0.12, VIOLET, z=3, fade_out=0.1)

    # v1: the stage in the hall - amps, the flying-V, garland
    a, b = part("v1")
    s.pic(stone_wall(s, W, H, seed=9), a, b, X, H / 2, fade_in=0.4, fade_out=0.3, z=1)
    amp = art(s, "amp")
    aw, ah = s.size(amp)
    for x in (aw / 2 + 2, W - aw / 2 - 2):
        s.pic(amp, a, b, x, H - ah / 2, fade_in=0.4, fade_out=0.3, z=8)
        s.pic(amp, a, b, x, H - ah * 1.5, fade_in=0.4, fade_out=0.3, z=8)
    g = art(s, "guitar")
    gw, gh = s.size(g)
    s.show(g, a + 0.3, b, X, H - gh / 2 - 1, enter="bottom", exit="fade", hits=c.beats_in(a + 1, b - 0.5)[::2],
           amp=1, z=10)
    gl = garland(s, W, sag=3)
    s.pic(gl, DC.first(s, "halls", a, b, a), b, X, 3, fade_in=0.4, fade_out=0.3, z=12)
    for t in times(s, "deck", a, b) + times(s, "holly", a, b) + times(s, "carol", a, b) + times(s, "jolly", a, b):
        s.ring(t, X, H * 0.55, BRASS, r=W * 0.6, width=1, dur=0.6, z=14)

    # hey: lightning
    a, b = part("hey")
    s.pic(sky(s, "r_hey", NIGHT, (60, 10, 90)), a, b, X, H / 2, fade_out=0.2, z=1)
    for j, t in enumerate(times(s, "oh", a, b) + times(s, "lord", a, b) + times(s, "yeah", a, b)):
        for k in (0, 1):
            s.pic(lightning_pic(s, 16, H, 90 + j * 2 + k), t + 0.05 * k, t + 0.45, X + (k * 2 - 1) * 12, H / 2,
                  fade_out=0.15, z=20)
        s.wash(t, t + 0.12, WHITE, z=26, fade_out=0.08)

    # fala: a marquee of FA LA LA walking across
    a, b = part("fala")
    s.pic(sky(s, "r_fa", DC.OXBLOOD, (90, 10, 50)), a, b, X, H / 2, fade_in=0.2, fade_out=0.2, z=1)
    fa = times(s, "fa", a, b)
    syl = sorted(fa + times(s, "la", a, b))
    for j, t in enumerate(syl):
        nxt = syl[j + 1] if j + 1 < len(syl) else b
        isfa = any(abs(t - u) < 0.02 for u in fa)
        key = s.word("FA" if isfa else "LA", BRASS if isfa else WHITE, 2 if isfa else 1,
                     shade=RUST if isfa else WINE, font=6)
        k = 0 if isfa else 1 + (j % 4)
        x = 10 + k * 7 if not isfa else 10
        s.show(key, t - 0.03, max(nxt + 0.2, t + 0.5), x if not isfa else X, H * (0.5 if isfa else 0.3 + 0.12 * (j % 3)),
               enter="pop", exit="fade", exit_s=0.12, z=30)
    s.twinkle(a, b, (HOLLY, BRASS), count=8, z=3)

    # xs: fire, then frost, the choir, the igloo
    a, b = part("xs")
    t_jack = DC.first(s, "jack", a, b, a + 5)
    t_yule = DC.first(s, "yuletide", t_jack, b, t_jack + 5)
    t_folks = DC.first(s, "folks", t_yule, b, b - 4)
    s.pic(sky(s, "r_xs1", (14, 6, 30), (70, 20, 20)), a, t_jack, X, H / 2, fade_in=0.3, z=1)
    keys = [art(s, "fire1", 2), art(s, "fire2", 2)]
    fw, fh = s.size(keys[0])
    s.flash(keys, [a + 0.2 + 0.22 * k for k in range(int((t_jack - a - 0.4) / 0.22))], X, H - fh / 2, z=10,
            end=t_jack)
    nut = art(s, "chestnut", 2)
    for j, t in enumerate(c.beats_in(a + 1.0, t_jack - 0.6)[::2]):
        x = X + (-8, 0, 8)[j % 3]
        s.glide(nut, [(t, x, H - fh), (t + 0.3, x, H - fh - 8), (t + 0.6, x, H - fh)], z=12)
    s.pic(sky(s, "r_xs2", (10, 20, 60), (40, 60, 110)), t_jack, b, X, H / 2, z=1)
    s.show(art(s, "flake", 3), DC.first(s, "frost", a, b, t_jack + 0.5), t_yule, X, H / 2, enter="pop",
           exit="fade", z=12)
    s.snow(t_jack, end, count=6, speed=8, z=4)
    cn = art(s, "candle", 2)
    cw, ch = s.size(cn)
    for k in range(5):
        x = W * (k + 1) / 6
        s.show(cn, t_yule + 0.1 * k, t_folks, x, H - ch / 2, enter="bottom", exit="fade",
               hits=c.beats_in(t_yule + 0.5, t_folks - 0.4)[k % 2::2], amp=1, z=10)
    ig = art(s, "igloo", 2)
    iw, ih = s.size(ig)
    s.show(ig, t_folks, b, X, H - ih / 2, enter="bottom", exit="fade", z=10)

    # outro: the guitar on 'yeah'
    a, b = part("outro")
    s.pic(sky(s, "r_out", NIGHT, (50, 6, 70)), a, end, X, H / 2, fade_out=0.2, z=1)
    s.show(DC.art_big(s, "guitar", 1.45), DC.first(s, "yeah", a, b, a), DC.FINAL, X, H / 2, enter="pop", exit=None,
           hits=[h for h in DC.HITS if h < DC.FINAL - 0.2][::2], amp=1, z=12)
    DC.smash(s, "guitar", DC.FINAL, X, H / 2, f=1.45, spread=30, dur=end - DC.FINAL)
    DC.sparks(s, DC.FINAL, X, H / 2, n=16, spread=20, dur=end - DC.FINAL, seed=6)
    s.pic(lightning_pic(s, 16, H, 99), DC.first(s, "yeah", a, b, a), DC.first(s, "yeah", a, b, a) + 0.5, X + 14,
          H / 2, fade_out=0.15, z=20)
    _ = (STEEL,)
    s.windows = [(0.0, c.duration)]

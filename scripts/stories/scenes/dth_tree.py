"""There I Ruined It 'Deck the Halls (War Pigs)' - moments on the mega trees (--overlay, over the native layers from
replace_shaders.py; the layers are cut only inside each scene). Words as stacked letters, objects at most ~half the
tree wide (a 360 tree shows ~16 of 32 strings to the street); lightning and backgrounds go all the way round.

    python matrix_scenes.py stories/scenes/dth_tree.py SEQ --model "AA Mega Super Tree" --size 32x75 --overlay --out SEQ
    python matrix_scenes.py stories/scenes/dth_tree.py SEQ --model "AA Mega Tree" --size 28x50 --overlay --out SEQ

  intro  lightning on each riff hit; from 6.97 s (when they are heard) two hoops of sleigh bells shaken on each jingle, gold sparkle, lightning + a ring on each riff hit; D-E-C-K drops
         in stacked as 'deck' is sung
  v1     a holly sprig grows on 'holly'; the Santa hat lands on the tree's top on 'apparel'; notes rise on 'carol'
  hey    lightning round the cone on every shouted word
  fala   FA / LA popping up the tree, one syllable per step, the tree flashing wine / holly behind
  xs     the fire at the base with chestnuts hopping on 'chestnuts' / 'fire'; Jack Frost's snowflake on 'frost';
         a choir of three candles on 'choir'; the igloo on 'eskimos'
  outro  the flying-V on 'yeah', a last strike
"""
import sys
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import dth_common as DC  # noqa: E402
from dth_common import (BRASS, HOLLY, NIGHT, PURPLE, RUST, VIOLET, WHITE, WINE, fit, lightning_pic, part,  # noqa: E402
                        times)

PREFIX = "dth_tree"


def build(s):
    c = s.cues
    W, H = s.W, s.H
    X = W / 2
    Y = lambda f: H * f                                   # noqa: E731
    FW = 17 if W >= 30 else 15
    FY = round(0.7 * H / W, 2)
    big = lambda name, k=1.0, **kw: fit(s, name, FW * k, fmax=3.0, fy=FY, **kw)   # noqa: E731
    G = round(Y(0.86))
    end = c.duration - 0.25
    wins = []

    def scene(a, b, fn):
        b = min(b, end)
        if b - a < 0.3 or not all(b <= p or a >= q for p, q in wins):
            return
        wins.append((a, b))
        fn(a, b)

    def strike(t, seed, dur=0.4, x=None):
        lp = lightning_pic(s, 12, H, seed)
        s.pic(lp, t, t + dur, X if x is None else x, H / 2, fade_out=0.15, z=24)

    def stack(word, t0, t1, col, shade, enter="drop"):
        """A word as letters stacked top to bottom."""
        step = 8 if H >= 60 else 7
        y0 = Y(0.5) - step * (len(word) - 1) / 2
        for i, ch in enumerate(word):
            s.letters(ch, t0 + i * 0.1, t1, X, y0 + i * step, color=col, shade=shade, font=6, enter=enter,
                      exit="fade", z=30)

    # ---------------- intro
    a, b = part("intro")
    def bells(p, q, ys=(0.27, 0.69)):
        """Sleigh bells, only where they are heard (6.97 s to the first word): two hoops of small jingle bells
        shaken on each jingle (the hoops shake opposite ways, the bells turning round the hoop), gold sparkle."""
        d = 13 if W >= 30 else 10
        ts = [t for t in DC.JINGLE if p <= t < q] or [p]
        for i, yf in enumerate(ys):
            x = X + (-2, 2)[i % 2]
            for k, (a0, b0) in enumerate(zip(ts, ts[1:] + [q])):
                sh = 1 if (k + i) % 2 else -1
                mid = a0 + min(0.1, (b0 - a0) / 2)           # a quick shake on the jingle, then it settles
                if k == 0:
                    s.pic(DC.sleighbells(s, d, 0, FY, 0), a0, mid, x, Y(yf), scale=(20, 110), z=20)
                else:
                    s.pic(DC.sleighbells(s, d, 20 * k + 15 * sh, FY, sh), a0, mid, x + sh, Y(yf), z=20)
                s.pic(DC.sleighbells(s, d, 20 * k, FY, 0), mid, b0, x, Y(yf), fade_out=0.25 if b0 == q else 0, z=20)
        s.twinkle(p, q, (BRASS, WHITE, DC.YELLOW), count=10, z=12, fade=0.3)

    t_deck = DC.first(s, "deck", 0, 20, b)               # DECK stacks up as the word is sung (user: was too soon)
    for j, t in enumerate(DC.RIFF):                       # short windows: the tree's own layers show between
        scene(t, t + 0.6, lambda p, q, j=j: (strike(p, 5 + j, x=X + (8 if j % 2 else -8)),
                                              s.wash(p, p + 0.1, VIOLET, z=2, fade_out=0.08)))
    scene(DC.JINGLE[0] - 0.02, t_deck - 0.1, bells)
    scene(t_deck - 0.05, DC.first(s, "holl", t_deck, 30, t_deck + 2.6) - 0.3,
          lambda p, q: (s.wash(p, q, NIGHT, z=1, fade_in=0.15), stack("DECK", p, q, WHITE, VIOLET)))

    # ---------------- v1
    a, b = part("v1")
    for t in times(s, "holl", a, b)[:1]:
        scene(t - 0.2, t + 2.6, lambda p, q: (
            s.show(big("holly", 0.8), p, q, X, Y(0.45), enter="pop", exit="fade", hits=c.beats_in(p + 0.4, q - 0.4),
                   amp=2, z=20),
            s.twinkle(p, q, (HOLLY, DC.RED), count=8, z=10)))
    for t in times(s, "apparel", a, b):
        def hat(p, q):
            h = big("hat", 0.7)
            hw, hh = s.size(h)
            s.pic(h, p, p + 0.6, X, -hh / 2, to=(X, hh / 2), z=22)
            s.show(h, p + 0.6, q, X, hh / 2, enter=None, exit="fade", hits=c.beats_in(p + 0.8, q - 0.3), z=22)
        scene(t - 0.2, t + 2.4, hat)
    for t in times(s, "carol", a, b):
        def notes(p, q):
            nt = big("note", 0.45)
            for k in range(4):
                x = X + (-4, 4, -2, 3)[k]
                s.glide(nt, [(p + 0.3 * k, x, H + 6), (p + 0.3 * k + 1.6, x, -6)], z=22)
        scene(t - 0.1, t + 2.6, notes)

    # ---------------- hey
    a, b = part("hey")

    def hey(p, q):
        for j, t in enumerate(times(s, "oh", a, b) + times(s, "lord", a, b) + times(s, "yeah", a, b)):
            for k, x in enumerate((X - 8, X + 8)):
                strike(t + 0.05 * k, 40 + j * 2 + k, x=x)
            s.wash(t, t + 0.12, WHITE, z=26, fade_out=0.08)
        s.wash(p, q, (30, 6, 50), z=1, fade_out=0.2)
    scene(a, b, hey)

    # ---------------- fala
    a, b = part("fala")

    def fala(p, q):
        fa = times(s, "fa", a, b)
        syl = sorted(fa + times(s, "la", a, b))
        for j, t in enumerate(syl):
            nxt = syl[j + 1] if j + 1 < len(syl) else q
            txt = "FA" if any(abs(t - u) < 0.02 for u in fa) else "LA"
            y = Y(0.75 - 0.12 * (j % 5))
            key = s.word(txt, BRASS if txt == "FA" else WHITE, 1, shade=RUST if txt == "FA" else WINE, font=6)
            s.show(key, t - 0.03, max(nxt + 0.2, t + 0.5), X, y, enter="pop", exit="fade", exit_s=0.15, z=30)
            s.wash(t, nxt, WINE if j % 2 else (30, 70, 20), z=2)
    scene(a, b, fala)

    # ---------------- xs
    a, b = part("xs")
    t_ch = DC.first(s, "chestnut", a, b, a)

    def fire(p, q):
        keys = [big("fire1", 0.9), big("fire2", 0.9)]
        fw, fh = s.size(keys[0])
        ts = [p + 0.22 * k for k in range(int((q - p) / 0.22))]
        s.flash(keys, ts, X, G - fh / 2 + 4, z=18, end=q)
        nut = big("chestnut", 0.4)
        for j, t in enumerate(c.beats_in(p + 0.3, q - 0.7)[::2]):
            x = X + (-4, 0, 4)[j % 3]
            s.glide(nut, [(t, x, G - fh), (t + 0.3, x, G - fh - 10), (t + 0.6, x, G - fh)], z=20)
        s.wash(p, q, (40, 10, 4), z=1, fade_in=0.3, fade_out=0.3)
    scene(max(a, t_ch - 0.1), DC.first(s, "jack", a, b, t_ch + 5) - 0.1, fire)
    for t in times(s, "frost", a, b):
        scene(t - 0.1, t + 3.0, lambda p, q: (
            s.show(big("flake", 0.8), p, q, X, Y(0.4), enter="pop", exit="fade", z=20),
            s.ring(p + 0.2, X, Y(0.4), DC.PAL["C"], r=W, width=2, dur=0.7, z=21),
            s.snow(p, q, count=8, speed=10, z=12)))
    for t in times(s, "choir", a, b):
        def choir(p, q):
            cn = big("candle", 0.25)
            cw, ch = s.size(cn)
            for k, x in enumerate((X - 6, X, X + 6)):
                s.show(cn, p + 0.12 * k, q, x, G - ch / 2, enter="bottom", exit="fade",
                       hits=c.beats_in(p + 0.5, q - 0.4)[k % 2::2], amp=2, z=20)
            s.twinkle(p, q, (BRASS, WHITE), count=6, z=10)
        scene(t - 0.2, t + 1.6, choir)
    for t in times(s, "eskimo", a, b):
        scene(t - 0.1, b, lambda p, q: (
            s.show(big("igloo", 1.0), p, q, X, G - s.size(big("igloo", 1.0))[1] / 2, enter="bottom", exit="fade",
                   z=20),
            s.snow(p, q, count=10, speed=10, z=12)))

    # ---------------- outro
    a, b = part("outro")
    t = DC.first(s, "yeah", a, b, a + 0.1)

    def outro(p, q):
        F = DC.FINAL
        s.show(big("guitar", 1.0), t, F, X, Y(0.5), enter="pop", exit=None,
               hits=[h for h in DC.HITS if h < F - 0.2][::2], amp=2, z=20)
        f = max(1.0, min(3.0, FW / len(DC.rows_of("guitar")[0])))
        DC.smash(s, "guitar", F, X, Y(0.5), f=f, fy=FY, spread=20, dur=q - F)
        DC.sparks(s, F, X, Y(0.5), n=14, spread=14, dur=q - F, seed=7)
        for j, h in enumerate(DC.HITS):                   # the hammered ending: a ring per hit, growing
            s.ring(h, X, Y(0.5), (BRASS, VIOLET)[j % 2], r=6 + j * 1.5, width=1, dur=0.2, z=18)
        strike(t, 99)
        s.wash(p, q, (20, 4, 34), z=1, fade_out=0.2)
    scene(a, end, outro)
    s.windows = wins

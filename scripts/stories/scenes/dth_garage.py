"""There I Ruined It 'Deck the Halls (War Pigs)' - the two garage doors (no video: the video is a DAW screen), one
story across both. Run once per door; things that cross leave the left door's right edge and enter the right door's
left edge.

    python matrix_scenes.py stories/scenes/dth_garage.py SEQ --model "Matrix Garage Left"  --size 48x27 --out SEQ
    python matrix_scenes.py stories/scenes/dth_garage.py SEQ --model "Matrix Garage Right" --size 66x44 --out SEQ

  intro  a dark stage: an amp stack on each door, speakers pumping on the riff, lightning forking down on each riff
         hit (door by door); DECK (left) / HALLS (right) drop in letter by letter on the pick-up hits
  v1     the great hall: stone walls, a holly garland swags in on 'deck' / 'halls', holly sprigs pop on 'holly',
         candles light along the floor on 'season' / 'jolly', a Santa hat drops on 'apparel', notes fly across both
         doors on 'carol'
  hey    lightning on both doors on each shouted word, a white flash
  fala   an equalizer pumping on the beats; every FA / LA pops in, the syllables trading doors and stepping across
  xs     the room by the fire: the fire (left) with chestnuts hopping on 'chestnuts' / 'roasting', the frosted window
         (right) and Jack Frost's snowflake on 'frost', a choir of candles on 'choir', the igloo on 'eskimos'
  outro  the flying-V on 'yeah' (right), the amp (left), one last strike, out
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import dth_common as DC  # noqa: E402
from dth_common import (BRASS, HOLLY, NIGHT, OXBLOOD, PURPLE, RUST, STEEL, VIOLET, WHITE, WINE, art, eq_bars,  # noqa: E402
                        garland, lightning_pic, part, sky, speaker, stone_wall, times)


def model_arg():
    return sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else ""


SIDE = "right" if "Right" in model_arg() else "left"
PREFIX = f"dth_garage_{SIDE}"
L = SIDE == "left"


def build(s):
    c = s.cues
    W, H = s.W, s.H
    X, end = W / 2, c.duration - 0.2
    SC = 2 if H >= 40 else 1

    def spr(name, **kw):
        return art(s, name, SC, **kw)

    def bg(key, a, b, top, bot, fi=0.4, fo=0.4):
        s.pic(sky(s, key, top, bot), a, b, X, H / 2, fade_in=fi, fade_out=fo, z=1)

    def cross(key, t0, t1, y, z=20):
        w, h = s.size(key)
        tm = (t0 + t1) / 2
        if L:
            s.pic(key, t0, tm, -w / 2, y, to=(W + w / 2, y), z=z)
        else:
            s.pic(key, tm + 0.08, t1, -w / 2, y, to=(W + w / 2, y), z=z)

    def strike(t, seed, dur=0.35, z=24):
        lp = lightning_pic(s, min(W, 20 * SC), H, seed)
        s.pic(lp, t, t + dur, X + (seed % 3 - 1) * W * 0.2, H / 2, fade_out=0.15, z=z)

    # ---------------- intro: the stage, amps pumping, lightning on the riff
    a, b = part("intro")
    a = 0.15
    bg("gintro", a, b, NIGHT, (40, 8, 60), fi=0.3, fo=0)
    amp = spr("amp")
    aw, ah = s.size(amp)
    ax = W * 0.25 if L else W * 0.75
    s.pic(amp, a, b, ax, H - ah / 2, fade_in=0.3, z=8)
    s.pic(amp, a, b, ax, H - ah * 1.5, fade_in=0.3, z=8)
    hits = [t for t in c.beats_in(a, 7.0)]
    sd = 7 * SC
    for j, t in enumerate(hits):
        t1 = hits[j + 1] if j + 1 < len(hits) else 7.0
        s.pic(speaker(s, sd, 1.0), t, min(t1, t + 0.2), W * (0.65 if L else 0.35), H * 0.62, z=9)
        s.pic(speaker(s, sd, 0.2), min(t1, t + 0.2), t1, W * (0.65 if L else 0.35), H * 0.62, z=9)
    for j, t in enumerate(DC.RIFF):
        if (j % 2 == 0) == L:
            strike(t, 11 + j)
            s.ring(t + 0.05, X, H * 0.2, VIOLET, r=W * 0.6, width=1, dur=0.5, z=23)
    word = "DECK" if L else "HALLS"
    ts = DC.FILL
    s.letters(word, ts[0] if L else ts[1], b, X, H * 0.3, color=WHITE, shade=VIOLET, font=6, scale=SC,
              enter="drop", stagger=0.08, motion="alternate", hits=c.beats_in(ts[1], b), amp=SC, exit="fade", z=30)

    # ---------------- v1: the great hall gets decked
    a, b = part("v1")
    wall = stone_wall(s, W, H, seed=4 if L else 7)
    s.pic(wall, a, b, X, H / 2, fade_in=0.4, fade_out=0.3, z=1)
    t_deck = DC.first(s, "deck", a, b, a + 0.2) if L else DC.first(s, "halls", a, b, a + 1.5)
    gw = garland(s, W, sag=3 * SC)
    gww, gwh = s.size(gw)
    s.pic(gw, t_deck, t_deck + 0.5, X, -gwh / 2, to=(X, gwh / 2), z=10)
    s.pic(gw, t_deck + 0.5, b, X, gwh / 2, fade_out=0.3, z=10)
    hol = spr("holly")
    hw, hh = s.size(hol)
    for t in times(s, "holl", a, b) + times(s, "boughs", a, b):
        for dx in ((0.2, 0.8) if L else (0.15, 0.5, 0.85)):
            s.show(hol, t + dx * 0.3, b, W * dx, gwh + hh / 2, enter="pop", exit="fade", z=12)
    cn = spr("candle")
    cw, ch = s.size(cn)
    marks = times(s, "season", a, b) + times(s, "jolly", a, b)
    n = 3 if L else 4
    for k in range(n):
        t = (marks[0] if marks else a + 6) + k * 0.25
        x = W * (k + 1) / (n + 1)
        s.show(cn, t, b, x, H - ch / 2, enter="bottom", exit="fade", hits=c.beats_in(t + 0.5, b)[k % 2::2],
               amp=1, z=14)
    if L:
        for t in times(s, "apparel", a, b):
            hat = spr("hat")
            s.pic(hat, t, t + 0.5, W * 0.5, -6 * SC, to=(W * 0.5, H * 0.55), z=16)
            s.show(hat, t + 0.5, b, W * 0.5, H * 0.55, enter=None, exit="fade",
                   hits=c.beats_in(t + 0.8, b), amp=SC, z=16)
    nt = spr("note")
    for j, t in enumerate(times(s, "carol", a, b) + times(s, "ancient", a, b)):
        cross(nt, t, t + 2.4, H * (0.35 + 0.12 * (j % 3)), z=20)
        cross(nt, t + 0.4, t + 2.8, H * (0.5 - 0.1 * (j % 2)), z=20)

    # ---------------- hey: lightning on every shouted word
    a, b = part("hey")
    bg("ghey", a, b, NIGHT, (60, 10, 90), fi=0.05, fo=0.2)
    for j, t in enumerate(times(s, "oh", a, b) + times(s, "lord", a, b) + times(s, "yeah", a, b)):
        strike(t, 31 + j * 2 + (0 if L else 1), dur=0.45)
        s.wash(t, t + 0.12, WHITE, z=26, fade_out=0.08)
    s.letters("LORD" if L else "YEAH!", DC.first(s, "lord", a, b, a + 0.4), b - 0.1, X, H * 0.5, color=WHITE,
              shade=VIOLET, font=6, scale=SC if L else 1, enter="pop", stagger=0.05, motion="jumble", amp=SC,
              hits=c.beats_in(a, b), exit="fade", z=30)

    # ---------------- fala: FA / LA trading doors over an equalizer
    a, b = part("fala")
    bg("gfala", a, b, OXBLOOD, (90, 10, 50), fi=0.2, fo=0.2)
    beats = c.beats_in(a, b)
    eh = round(H * 0.35)
    for j, t in enumerate(beats):
        t1 = beats[j + 1] if j + 1 < len(beats) else b
        lv = [0.2 + 0.8 * abs(((i * 5 + j * 3 + (0 if L else 4)) % 9) / 8 - 0.5) * 2 for i in range(12)]
        s.pic(eq_bars(s, W, eh, lv, key="geq"), t, t1, X, H - eh / 2, z=8)
    syl = sorted(times(s, "fa", a, b) + times(s, "la", a, b))
    for j, t in enumerate(syl):
        if (j % 2 == 0) != L:
            continue
        nxt = syl[j + 1] if j + 1 < len(syl) else b
        txt = "FA" if any(abs(t - u) < 0.02 for u in times(s, "fa", a, b)) else "LA"
        k = (j // 2) % 3
        x = W * (0.25 + 0.25 * k)
        key = s.word(txt, BRASS if txt == "FA" else WHITE, SC, shade=WINE if txt != "FA" else RUST, font=6)
        s.show(key, t - 0.03, max(nxt + 0.25, t + 0.5), x, H * 0.38, enter="pop", exit="fade", exit_s=0.15, z=30)
    s.twinkle(a, b, (HOLLY, BRASS), count=6, z=3)

    # ---------------- xs: the fire, Jack Frost, the choir, the igloo
    a, b = part("xs")
    bg("gxs", a, b, (14, 6, 30), (60, 20, 30) if L else (20, 30, 70))
    if L:
        keys = [spr("fire1"), spr("fire2")]
        fw, fh = s.size(keys[0])
        ts = [a + 0.2 + 0.22 * k for k in range(int((b - a - 0.4) / 0.22))]
        s.flash(keys, ts, X, H - fh / 2, z=10, end=b - 0.2)
        nut = spr("chestnut")
        for j, t in enumerate(times(s, "chestnut", a, b) + times(s, "roast", a, b) + times(s, "fire", a, b)):
            for k in range(3):
                x = X + (k - 1) * 6 * SC
                s.glide(nut, [(t + 0.1 * k, x, H - fh), (t + 0.1 * k + 0.3, x, H - fh - 7 * SC),
                              (t + 0.1 * k + 0.6, x, H - fh)], z=12)
        s.ring(DC.first(s, "fire", a, b, a + 4), X, H - fh / 2, DC.FLAME, r=W * 0.5, width=1, dur=0.6, z=13)
    else:
        win = s.drawn(f"dth_gwin{W}x{H}", round(W * 0.4), round(H * 0.55), lambda d, im: (
            d.rectangle([0, 0, im.width - 1, im.height - 1], fill=(10, 20, 60, 255), outline=(120, 80, 40, 255)),
            d.line([(im.width // 2, 0), (im.width // 2, im.height - 1)], fill=(120, 80, 40, 255)),
            d.line([(0, im.height // 2), (im.width - 1, im.height // 2)], fill=(120, 80, 40, 255))))
        ww, wh = s.size(win)
        wx, wy = W * 0.3, H * 0.38
        s.pic(win, a + 0.2, b - 0.2, wx, wy, fade_in=0.4, fade_out=0.4, z=4)
        fl = s.drawn("dth_gflake", 1, 1, lambda d, im: d.point((0, 0), fill=(255, 255, 255, 255)))
        for k in range(int((b - a - 1.5) / 0.3)):
            t = a + 0.4 + k * 0.3
            x = wx - ww / 2 + 2 + (k * 7) % (ww - 3)
            s.glide(fl, [(t, x, wy - wh / 2 + 1), (t + 1.6, x + 1, wy + wh / 2 - 2)], z=5)
        for t in times(s, "frost", a, b):
            fk = spr("flake")
            s.show(fk, t - 0.05, t + 3.2, W * 0.72, H * 0.35, enter="pop", exit="fade", z=20)
            s.ring(t + 0.2, W * 0.72, H * 0.35, DC.PAL["C"], r=W * 0.45, width=1, dur=0.7, z=21)
        for t in times(s, "eskimo", a, b):
            ig = spr("igloo")
            iw, ih = s.size(ig)
            s.show(ig, t - 0.05, b, W - iw / 2 - 2, H - ih / 2, enter="bottom", exit="fade", z=18)
        for t in times(s, "nose", a, b):
            s.ring(t, W * 0.72, H * 0.35, WHITE, r=W * 0.3, width=1, dur=0.5, z=21)
    cn = spr("candle")
    cw, chh = s.size(cn)
    t_esk = DC.first(s, "eskimo", a, b, b)
    for t in times(s, "choir", a, b):
        n = 4 if L else 6
        for k in range(n):
            x = W * (k + 1) / (n + 1)
            if (not L and k < 2) or (L and k in (1, 2)):
                continue
            s.show(cn, t + 0.08 * k, min(b, t_esk if not L else t + 4.5), x, H - chh / 2 - (0 if L else 0), enter="pop", exit="fade",
                   hits=c.beats_in(t + 0.4, t + 4.0)[k % 2::2], amp=SC, z=16 if L else 19)
    s.snow(a + 1.0, b, count=4 if L else 6, speed=8, z=2)

    # ---------------- outro: the flying-V, the amp, a last strike
    a, b = part("outro")
    bg("gout", a, end, NIGHT, (50, 6, 70), fi=0.1, fo=0.2)
    if L:
        am = spr("amp")
        ah2 = s.size(am)[1]
        s.show(am, a, end, X, H - ah2 / 2, enter="bottom", exit="fade", z=10)
        s.show(am, a + 0.15, end, X, H - ah2 * 1.5, enter="top", exit="fade", z=10)
        for j, h in enumerate(DC.HITS[::2]):              # the amps pump on the hammered hits
            s.ring(h, X, H - ah2, (BRASS, VIOLET)[j % 2], r=ah2 + j, width=SC, dur=0.2, z=11)
        DC.sparks(s, DC.FINAL, X, H - ah2 * 1.5, n=14, spread=W * 0.4, dur=end - DC.FINAL, seed=3)
        DC.sparks(s, DC.FINAL, X, H - ah2 / 2, n=12, spread=W * 0.35, dur=end - DC.FINAL, seed=4)
    else:
        gt = spr("guitar")
        s.show(gt, DC.first(s, "yeah", a, b, a + 0.1), DC.FINAL, X, H / 2, enter="pop", exit=None,
               hits=[h for h in DC.HITS if h < DC.FINAL - 0.2][::2], amp=SC, z=20)
        DC.smash(s, "guitar", DC.FINAL, X, H / 2, f=SC, spread=W * 0.55, dur=end - DC.FINAL)
        DC.sparks(s, DC.FINAL, X, H / 2, n=16, spread=W * 0.4, dur=end - DC.FINAL, seed=5)
    strike(DC.first(s, "yeah", a, b, a + 0.1), 77 if L else 78, dur=0.5)
    s.ring(DC.first(s, "yeah", a, b, a + 0.1) + 0.1, X, H / 2, VIOLET, r=W * 0.8, width=SC, dur=0.8, z=25)

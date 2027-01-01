"""'Friends In Low Places' - Matrix - 2R (48x32): from the black-tie party down to the Oasis, all song.

    python matrix_scenes.py stories/scenes/flp_2r.py SEQ --model "Matrix - 2R" --size 48x32 --out SEQ

  intro     the stage: a spotlight, the hat
  verse 1   the black-tie party: a ballroom with a chandelier; the boots stomp in on 'boots', a bow tie on 'tie';
            champagne glasses on a tray, two of them clink on 'toast'
  chorus 1  outside the Oasis at night: the neon OASIS sign flickers on, BAR below it; the whiskey bottle and a
            beer mug on 'whiskey' / 'beer'; a burst on 'okay'
  break     the electric solo on stage: the red electric guitar between two amp stacks, notes floating up
  verse 2   goodnight: the moon over the party; the saloon doors swing open on 'door'
  choruses  inside the bar: a counter, mugs slide along it on the beat, bottles on the shelf, the jukebox glows,
            OASIS in neon above; mugs clink on 'low'
  the end   the hat tips goodbye
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from flp_common import (BEER, BREAK, NEON, STAGE, WHISKEY, WHITE, amp, art, art_big, choruses, crowd, sky,
                        times)  # noqa: E402

PREFIX = "flp_2r"


def neon(s, text, a, b, x, y, col=NEON, shade=WHITE, font=6, z=12):
    """A neon word that buzzes on, blinks now and then."""
    w = s.word(text, col, font=font, shade=shade)
    t, k = a, 0
    while t < b - 0.05:
        dur = (2.1, 0.12, 1.3, 0.1, 2.8, 0.15)[k % 6]
        if k % 2 == 0:
            s.pic(w, t, min(b, t + dur), x, y, fade_in=0.2 if k == 0 else 0, z=z)
        t += dur
        k += 1
    return s.size(w)


def chandelier(s):
    def draw(d, im):
        d.line([(7, 0), (7, 2)], fill=(200, 170, 80, 255))
        d.line([(1, 4), (13, 4)], fill=(200, 170, 80, 255))
        d.line([(3, 3), (11, 3)], fill=(200, 170, 80, 255))
        for x in (1, 4, 7, 10, 13):
            d.point((x, 5), fill=(255, 240, 180, 255))
            d.point((x, 6), fill=(255, 220, 120, 255))
    return s.drawn("flp_chand", 15, 7, draw)


def counter(s):
    W = s.W

    def draw(d, im):
        d.rectangle([0, 0, W - 1, 1], fill=(170, 110, 50, 255))
        d.rectangle([0, 2, W - 1, 7], fill=(90, 50, 20, 255))
        for x in range(3, W, 8):
            d.line([(x, 3), (x, 7)], fill=(60, 32, 12, 255))
    return s.drawn(f"flp_counter{W}", W, 8, draw)


def shelf(s):
    W = s.W

    def draw(d, im):
        d.line([(0, 6), (W - 1, 6)], fill=(110, 64, 28, 255))
        for k, x in enumerate(range(2, W - 2, 5)):
            col = ((30, 120, 60), (174, 90, 36), (66, 108, 162))[k % 3]
            d.rectangle([x, 2, x + 1, 5], fill=col + (255,))
            d.point((x, 1), fill=col + (255,))
    return s.drawn(f"flp_shelf{W}", W, 7, draw)


def keys(s):
    W = s.W

    def draw(d, im):
        d.rectangle([0, 0, W - 1, 5], fill=(235, 235, 240, 255))
        for x in range(0, W, 3):
            d.line([(x, 0), (x, 5)], fill=(120, 120, 130, 255))
        for k, x in enumerate(range(2, W, 3)):
            if k % 7 not in (2, 6):
                d.rectangle([x, 0, x + 1, 2], fill=(10, 10, 18, 255))
    return s.drawn(f"flp_keys{W}", W, 6, draw)


def build(s):
    c = s.cues
    end = c.duration - 0.1
    W, H = s.W, s.H
    ch = choruses(s)
    # intro: the stage
    a, b = 0.3, 6.9
    s.pic(sky(s, "flp_2rstage", (6, 2, 18), (30, 12, 60)), a, b, W / 2, H / 2, fade_in=1.0, z=1)

    def beam(d, im):
        for y in range(H):
            half = 2 + y * 0.35
            d.line([(round(W / 2 - half), y), (round(W / 2 + half), y)], fill=(70, 60, 110, 255))
    s.pic(s.drawn("flp_2rbeam", W, H, beam), a + 0.5, b, W / 2, H / 2, fade_in=0.8, z=2)
    s.glide(art(s, "hat", 2), [(a + 1.0, W / 2, -8), (a + 2.4, W / 2, H / 2 + 2), (b, W / 2, H / 2 + 2)], z=10)

    # verse 1: the black-tie party
    a, b = 6.9, ch[0]["a"]
    s.pic(sky(s, "flp_2rhall", (30, 14, 50), (60, 30, 70)), a, b, W / 2, H / 2, fade_in=0.5, z=1)
    s.pic(chandelier(s), a, b, W / 2, 4, fade_in=0.5, z=3)
    floor = s.drawn(f"flp_2rfloor{W}", W, 3, lambda d, im: [d.point((x, y), fill=((90, 70, 40), (60, 44, 24))[(x + y) % 2]
                                                                     + (255,)) for x in range(W) for y in range(3)])
    s.pic(floor, a, b, W / 2, H - 1.5, z=3)
    boot = (times(s, "boot", a, b) or [a + 3.6])[0]
    tie = (times(s, "tie", a, b) or [boot + 2.8])[0]
    bt = art(s, "boot", 1)
    bw, bh = s.size(bt)
    s.glide(bt, [(boot - 0.6, -bw, H - 3 - bh / 2), (boot, 12, H - 3 - bh / 2), (b, 12, H - 3 - bh / 2)], z=10)
    for t in c.beats_in(boot, tie + 6):
        s.ring(t, 12, H - 3, (140, 84, 40), r=6, width=1, dur=0.3, z=9)
    s.show(art(s, "bowtie", 2), tie - 0.1, tie + 4.0, 34, 14, enter="pop", exit="fade", z=12)
    gl = (times(s, "glass", a, b) or times(s, "champagne", a, b) or [a + 24])[0]
    toast = (times(s, "toast", a, b) or [gl + 4])[0]
    g = art(s, "glass", 1)
    gw, gh = s.size(g)
    for k, x in enumerate((26, 33, 40)):
        s.show(g, gl - 0.2 + k * 0.15, b, x, H - 3 - gh / 2 - 6, enter="bottom", exit="fade", z=11)
    s.glide(g, [(toast - 0.6, 20, H - 3 - gh / 2 - 6), (toast, 24, H - 3 - gh / 2 - 8), (b, 24, H - 3 - gh / 2 - 8)],
            z=12)
    spark = s.drawn("flp_clink", 5, 5, lambda d, im: (d.line([(2, 0), (2, 4)], fill=(255, 255, 255, 255)),
                                                      d.line([(0, 2), (4, 2)], fill=(255, 255, 255, 255))))
    s.show(spark, toast, toast + 0.6, 26, H - 3 - gh - 10, enter="pop", exit="fade", exit_s=0.3, z=13)

    # chorus 1: outside the Oasis
    h = ch[0]
    a, b = h["a"], h["z"]
    s.pic(sky(s, "flp_2rnight", (4, 2, 14), (20, 10, 34)), a, b, W / 2, H / 2, fade_in=0.4, z=1)

    def bar_front(d, im):
        d.rectangle([2, 12, W - 3, H - 1], fill=(60, 36, 18, 255))
        d.rectangle([20, 20, 27, H - 1], fill=(30, 16, 6, 255))
        for x in (6, 34):
            d.rectangle([x, 18, x + 7, 24], fill=(220, 170, 80, 255))
    s.pic(s.drawn(f"flp_2rbar{W}x{H}", W, H, bar_front), a, b, W / 2, H / 2, fade_in=0.4, z=3)
    neon(s, "OASIS", a + 0.3, b, W / 2, 6)
    for t in h["low"]:
        s.wash(t, t + 0.25, (80, 10, 50), z=2, fade_out=0.2)
    wh = times(s, "whiskey", a, b)[:1]
    be = times(s, "beer", a, b)[:1]
    for t in wh:
        s.show(art(s, "bottle", 1), t - 0.1, t + 4.0, 9, 21, enter="pop", exit="fade", z=12)
    for t in be:
        s.show(art(s, "mug", 1), t - 0.1, t + 4.0, 38, 21, enter="pop", exit="fade",
               hits=c.beats_in(t + 0.3, t + 3.6), amp=1, z=12)
    for t in times(s, "okay", a, b):                  # sung out ~2.7 s: a star over the bar, rings on the beats
        for r in [t] + c.beats_in(t + 0.3, t + 2.1):
            s.ring(r, W / 2, 14, BEER, r=30, width=2, dur=0.7, z=14)
        s.show(art(s, "star", 2), t, t + 2.7, W / 2, 14, enter="pop", exit="fade", z=15)

    # the break: the band
    a, b = h["z"], BREAK[1]
    s.pic(sky(s, "flp_2rstage", (6, 2, 18), (30, 12, 60)), a, b, W / 2, H / 2, fade_in=0.5, z=1)
    for x in (6, W - 6):                                     # amp stacks either side (electric, not piano)
        amp(s, a, b, x, beats=c.beats_in(a + 0.5, b - 0.3)[::2])
    from thunder_common import guitar_scene
    guitar_scene(s, a + 0.5, b, W / 2, H / 2 - 3, f=0.8, tilt=28, key="flp_gtr2r", electric=True)
    note = art(s, "note", 1)
    for k, t in enumerate(c.beats_in(a + 0.5, b - 1.5)[::2]):
        x = (8, 40, 14, 34, 20)[k % 5]
        s.glide(note, [(t, x, H - 8), (t + 1.6, x + (2 if k % 2 else -2), 4)], z=8)

    # verse 2: goodnight, the door
    a, b = BREAK[1], ch[1]["a"]
    s.pic(sky(s, "flp_2rhall", (30, 14, 50), (60, 30, 70)), a, b, W / 2, H / 2, fade_in=0.5, z=1)
    s.pic(chandelier(s), a, b, W / 2, 4, z=3)
    s.pic(floor, a, b, W / 2, H - 1.5, z=3)
    gn = (times(s, "goodnight", a, b) or [a + 12])[0]
    moon = s.drawn("flp_moon", 7, 7, lambda d, im: (d.ellipse([0, 0, 6, 6], fill=(255, 240, 200, 255)),
                                                    d.ellipse([2, -1, 8, 5], fill=(0, 0, 0, 0))))
    s.show(moon, gn - 0.2, gn + 3.5, 40, 7, enter="fade", exit="fade", z=6)
    dt = (times(s, "door", a, b) or [gn + 3.7])[0]
    light = s.drawn("flp_2rdoorlight", 14, 22, lambda d, im: d.rectangle([0, 0, 13, 21], fill=(255, 220, 140, 255)))
    s.pic(light, dt, b, W / 2, H - 3 - 11, fade_in=0.5, z=7)
    half = s.drawn("flp_2rhalfdoor", 7, 12, lambda d, im: (d.rectangle([0, 0, 6, 11], fill=(140, 84, 40, 255)),
                                                          [d.line([(0, y), (6, y)], fill=(84, 48, 20, 255))
                                                           for y in (2, 5, 8)]))
    y = H - 3 - 13
    s.glide(half, [(dt - 2, W / 2 - 3.5, y), (dt, W / 2 - 3.5, y), (dt + 0.4, W / 2 - 10, y), (b, W / 2 - 10, y)], z=9)
    s.glide(half, [(dt - 2, W / 2 + 3.5, y), (dt, W / 2 + 3.5, y), (dt + 0.4, W / 2 + 10, y), (b, W / 2 + 10, y)], z=9)

    # the last choruses: inside the bar
    a, b = ch[1]["a"], end
    s.pic(sky(s, "flp_2rin", (16, 6, 30), (50, 26, 14)), a, b, W / 2, H / 2, fade_in=0.4, fade_out=2.0, z=1)
    s.pic(shelf(s), a, b, W / 2, 12, fade_in=0.4, fade_out=2.0, z=3)
    s.pic(counter(s), a, b, W / 2, H - 4, fade_in=0.4, fade_out=2.0, z=3)
    sign_end = 216.0
    neon(s, "OASIS", a + 0.3, sign_end, W / 2 - 6, 5, font=5)
    jb = art(s, "jukebox", 1)
    jw, jh = s.size(jb)
    s.pic(jb, a, sign_end, W - 1 - jw / 2, H - 8 - jh / 2 + 1, fade_in=0.4, fade_out=0.6, z=4)
    for k, t in enumerate(c.beats_in(a, sign_end)[::4]):            # the jukebox's window glows on the bars
        s.wash(t, t + 0.3, (60, 20, 40), z=2, fade_out=0.25)
    mug = art(s, "mug", 1)
    mw, mh = s.size(mug)
    for k, t in enumerate(c.bars_in(a + 1, ch[-1]["a"] - 3)[::2]):    # a mug slides along the counter
        y = H - 8 - mh / 2
        s.glide(mug, [(t, -mw, y), (t + 1.2, 18 + (k % 3) * 4, y), (t + 2.6, 18 + (k % 3) * 4, y)], z=6)
    for h in ch[1:]:
        for t in h["low"]:
            s.ring(t, W / 2 - 6, 5, NEON, r=18, width=2, dur=0.5, z=14)
    # the sing-along finale: the crowd at the bar, mugs up on every 'friends' and 'low'
    la = ch[-1]["a"]
    ups = sorted(times(s, "friend", la, sign_end) + times(s, "low", la, sign_end))
    crowd(s, la - 0.3, sign_end, 6, raise_at=ups, z=8)
    # the end: the hat tips goodbye
    a = sign_end
    s.wash(a, end, (6, 3, 16), z=5, fade_in=0.6, fade_out=1.0)
    hat = art(s, "hat", 2)
    s.glide(hat, [(a, W / 2, -8), (a + 1.2, W / 2, H / 2), (end - 2.0, W / 2, H / 2), (end - 1.7, W / 2, H / 2 - 3),
                  (end - 1.4, W / 2, H / 2), (end, W / 2, H / 2)], z=10)
    s.windows = [(0.0, end)]

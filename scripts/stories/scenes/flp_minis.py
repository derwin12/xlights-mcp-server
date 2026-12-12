"""'Friends In Low Places' - Matrix-mini-left / Matrix-mini-right (25x24 each): two friends at the bar, one per window.

    python matrix_scenes.py stories/scenes/flp_minis.py SEQ --model "Matrix-mini-left,Matrix-mini-right" --out SEQ

  intro     a spotlight in each window
  verse 1   the boot stomps on the left on 'boots', the bow tie on the right on 'tie'; a champagne glass in each
            window, they lean in and clink across the gap on 'toast'
  choruses  (1 and 2) a beer mug in each window, lifting on the beats; on each 'low' they clink across the gap (a white
            flash on the inner edges); the whiskey bottle on the left on 'whiskey', a fresh mug on the right on 'beer'
  break     the electric solo: a red electric guitar in each window, both playing; notes float up
  verse 2   the moon on the left on 'goodnight', the saloon doors swing open on the right on 'door'
  ch. 3+4   a line dancer in each window, in step with the garage door, walking off with them at the end
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from flp_common import BREAK, WHITE, art, choruses, sky, times  # noqa: E402

PREFIX = "flp_minis"
L, R = "Matrix-mini-left", "Matrix-mini-right"


def build(s):
    c = s.cues
    end = c.duration - 0.1
    sl, sr = s.on(L), s.on(R)
    W, H = sl.W, sl.H
    ch = choruses(s)
    both = (sl, sr)
    for st in both:
        st.pic(sky(st, "flp_minibg", (12, 4, 24), (44, 22, 12)), 0.3, end, W / 2, H / 2, fade_in=1.0, fade_out=1.5,
               z=1)

    # intro: a spotlight in each window
    def beam(d, im):
        for y in range(H):
            half = 1 + y * 0.3
            d.line([(round(W / 2 - half), y), (round(W / 2 + half), y)], fill=(60, 50, 96, 255))
    for k, st in enumerate(both):
        st.pic(st.drawn("flp_minibeam", W, H, beam), 0.6 + k * 0.4, 6.9, W / 2, H / 2, fade_in=0.6, fade_out=0.4, z=2)

    # verse 1
    a, b = 6.9, ch[0]["a"]
    boot = (times(s, "boot", a, b) or [a + 3.6])[0]
    tie = (times(s, "tie", a, b) or [boot + 2.8])[0]
    sl.show(art(sl, "boot", 1), boot - 0.1, boot + 6.0, W / 2, H - 8, enter="bottom", exit="fade",
            hits=c.beats_in(boot, boot + 5.6), amp=1, z=10)
    sr.show(art(sr, "bowtie", 2), tie - 0.1, tie + 4.5, W / 2, H / 2, enter="pop", exit="fade", z=10)
    gl = (times(s, "glass", a, b) or times(s, "champagne", a, b) or [a + 24])[0]
    toast = (times(s, "toast", a, b) or [gl + 4])[0]
    g = art(sl, "glass", 1)
    gw, gh = sl.size(g)
    y = H / 2 + 2
    t1 = toast + 2.5
    sl.glide(g, [(gl, W / 2, H + gh), (gl + 0.6, W / 2, y), (toast - 0.4, W / 2, y), (toast, W - gw / 2, y - 2),
                 (t1, W - gw / 2 - 2, y)], z=10)
    sr.glide(art(sr, "glass", 1, flip=True), [(gl + 0.3, W / 2, H + gh), (gl + 0.9, W / 2, y), (toast - 0.4, W / 2, y),
                                             (toast, gw / 2, y - 2), (t1, gw / 2 + 2, y)], z=10)
    spark = s.drawn("flp_clink", 5, 5, lambda d, im: (d.line([(2, 0), (2, 4)], fill=(255, 255, 255, 255)),
                                                      d.line([(0, 2), (4, 2)], fill=(255, 255, 255, 255))))
    sl.show(spark, toast, toast + 0.5, W - 3, y - gh / 2 - 3, enter="pop", exit="fade", z=12)
    sr.show(spark, toast, toast + 0.5, 3, y - gh / 2 - 3, enter="pop", exit="fade", z=12)

    # choruses: mugs clink across the gap
    mug_l, mug_r = art(sl, "mug", 1), art(sr, "mug", 1, flip=True)
    mw, mh = sl.size(mug_l)
    my = H - 3 - mh / 2
    for h in ch[:2]:                                # choruses 3 and 4 dance (below)
        a, z = h["a"], min(h["z"], 216.0)
        cuts = [(t - 0.3, t + 0.5) for t in h["low"] if a < t < z]
        marks = [a] + [x for cut in cuts for x in cut] + [z]
        for k, (p, q) in enumerate(zip(marks[::2], marks[1::2])):      # the resting mugs, gone while they clink
            beats = c.beats_in(p, q)
            first, last = k == 0, k == len(cuts)
            for st, m in ((sl, mug_l), (sr, mug_r)):
                st.show(m, p, q, W / 2, my, enter="bottom" if first else None, exit="fade" if last else None,
                        hits=beats, amp=1, z=10)
        for t in h["low"]:
            sl.glide(mug_l, [(t - 0.3, W / 2, my), (t, W - mw / 2, my - 2), (t + 0.5, W / 2, my)], z=11)
            sr.glide(mug_r, [(t - 0.3, W / 2, my), (t, mw / 2, my - 2), (t + 0.5, W / 2, my)], z=11)
            sl.show(spark, t, t + 0.4, W - 3, my - mh / 2 - 3, enter="pop", exit="fade", z=12)
            sr.show(spark, t, t + 0.4, 3, my - mh / 2 - 3, enter="pop", exit="fade", z=12)
        for t in times(s, "whiskey", a, z)[:1]:
            sl.show(art(sl, "bottle", 1), t - 0.1, t + 2.6, 5, 9, enter="top", exit="fade", z=9)
        for t in times(s, "beer", a, z)[:1]:
            sr.show(art(sr, "star", 1), t, t + 1.2, W - 5, 6, enter="pop", exit="fade", z=9)

    # line dancers: chorus 3 (user 2026-12-06: "at 3mins or so on the garage left matrix are dancers .. can we put
    # them on the mini matrices") and the sing-along finale - a dancer in each window, in step with the garage door,
    # walking in on the first 'friends', tipping the hat through 'okay', walking off with the garage dancers
    from flp_garage_left import ROUTINE, pose
    yy = H - 1 - 15 / 2
    for h in ch[2:]:
        z = min(h["z"], c.duration - 0.6)
        lz = z - 2.0                                       # the garage dancers walk off over the last 2 s
        fr = times(s, "friend", h["a"], lz)
        meet = fr[0] if fr else h["a"] + 1.6
        la = max(h["a"] - 0.5, meet - 2.0)
        beats = c.beats_in(meet - 0.05, lz)
        tips = times(s, "okay", h["a"], lz)
        for who, st in ((2, sl), (3, sr)):
            st.glide(pose(st, who, "hat", "down", "apart", flip=who == 3),
                     [(la, (-6, W + 6)[who - 2], yy), (meet, W / 2, yy)], z=10)
            off = 0
            for k, (t, t1) in enumerate(zip(beats, beats[1:] + [lz])):
                torso, legs, flip, dx = ROUTINE[k % len(ROUTINE)]
                head = "hat"
                off = 0 if k % len(ROUTINE) == 0 else off + dx * 0.5
                if any(c0 - 0.25 <= t < c0 + 2.7 for c0 in tips):
                    head, torso, legs, dx = "tip", "up", "together", 0
                st.pic(pose(st, who, head, torso, legs, flip=flip), t, t1, W / 2 + off, yy, z=10)
            steps = [lz + k * 0.25 for k in range(8)]          # walk off outward
            for k, t in enumerate(steps):
                x = W / 2 + off + ((-1, 1)[who - 2]) * (W / 2 + 6 - off * (1, -1)[who - 2]) * (k + 1) / len(steps)
                st.pic(pose(st, who, "hat", "down", ("apart", "together")[k % 2], flip=who == 2), t, t + 0.25, x, yy,
                       z=10)

    # the break: the electric solo, a guitar in each window
    a, b = ch[0]["z"], BREAK[1]

    from thunder_common import guitar_scene
    for k, st in enumerate(both):                            # an electric guitar in each window, both playing
        guitar_scene(st, a + 0.3 + k * 0.3, b, W / 2, H / 2, f=0.7, tilt=28, key="flp_gtrmini", electric=True)
    note = art(sl, "note", 1)
    for k, t in enumerate(c.beats_in(a + 1.0, b - 1.5)[::4]):
        st = both[k % 2]
        st.glide(note, [(t, (4, 20)[k % 2], H - 6), (t + 1.6, (6, 18)[k % 2], 1)], z=9)

    # verse 2: goodnight / the door
    a, b = BREAK[1], ch[1]["a"]
    gn = (times(s, "goodnight", a, b) or [a + 12])[0]
    moon = s.drawn("flp_moon", 7, 7, lambda d, im: (d.ellipse([0, 0, 6, 6], fill=(255, 240, 200, 255)),
                                                    d.ellipse([2, -1, 8, 5], fill=(0, 0, 0, 0))))
    sl.show(moon, gn - 0.2, b - 0.3, W / 2, 7, enter="fade", exit="fade", z=8)
    dt = (times(s, "door", a, b) or [gn + 3.7])[0]
    light = s.drawn("flp_minidoorlight", 11, 16, lambda d, im: d.rectangle([0, 0, 10, 15], fill=(255, 220, 140, 255)))
    sr.pic(light, dt, b - 0.3, W / 2, H - 9, fade_in=0.5, fade_out=0.3, z=7)
    half = s.drawn("flp_minihalf", 5, 9, lambda d, im: (d.rectangle([0, 0, 4, 8], fill=(140, 84, 40, 255)),
                                                       [d.line([(0, yy), (4, yy)], fill=(84, 48, 20, 255))
                                                        for yy in (2, 4, 6)]))
    for sgn in (-1, 1):
        sr.glide(half, [(dt - 2, W / 2 + sgn * 2.5, H - 10), (dt, W / 2 + sgn * 2.5, H - 10),
                        (dt + 0.4, W / 2 + sgn * 8, H - 10), (b - 0.3, W / 2 + sgn * 8, H - 10)], z=9)

    s.windows = [(0.0, end)]

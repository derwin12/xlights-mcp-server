"""'You Spin Me Round x Big and Chunky' - Matrix-mini-left + Matrix-mini-right (25x24 each, one stage): the hippo couple.

    python matrix_scenes.py stories/scenes/spin_minis.py SEQ --model "Matrix-mini-left,Matrix-mini-right" --out SEQ

Him in the left window, her in the right; the wall between is the gap things fly across. A new scene per song part:
  (variations, user: the hippo couple, the chipmunk DJ + penguin, lion + zebra, giraffe + penguin take turns)
  'I want your love'   he sings (bobs on 'want'), a heart crosses the wall to her on every 'love'
  'you spin me round'  both spin: their sprites flip left/right on every beat, rings on 'round'
  the verse            'the way they walk': she walks across into his window and back; 'eat a shark' = a fin
                       crosses the wall; 'I love every inch' = hearts both ways
  chunky chant         both bounce on the beats, CHUNKY / PLUMPY on their windows
  'say my name'        she sings it to him (NAME pops over him), hearts back and forth
  end                  Santa hat on him, a gold star over her
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from spin_common import CREAM, CYAN, DEEP, GOLD, GREEN, NIGHT, PINK, PURPLE, RED, WHITE, art, times  # noqa: E402

PREFIX = "spin_minis"
L, R = "Matrix-mini-left", "Matrix-mini-right"


def build(s):
    c = s.cues
    end = c.duration - 0.2
    lx, ly = s.center(L)
    rx, ry = s.center(R)
    y = ly + 2
    for m in (L, R):
        s.on(m).wash(0, end, NIGHT, z=0, fade_in=2, fade_out=2)
        s.on(m).twinkle(0, end, (GOLD, CREAM, PINK), count=3, z=2)
    him, her = art(s, "hippo"), art(s, "hippo_girl", flip=True)
    himf, herf = art(s, "hippo", flip=True), art(s, "hippo_girl")

    def across(key, t, x0, x1, dur=1.2, lift=9, z=25):
        s.glide(key, [(t, x0, y - 5), (t + dur / 2, (x0 + x1) / 2, y - lift), (t + dur, x1, y - 5)], z=z)

    def pair(a, b, hits_him=(), hits_her=()):
        s.show(him, a, b, lx, y, enter="fade", enter_s=0.3, exit="fade", exit_s=0.2, hits=hits_him, amp=1, z=20)
        s.show(her, a, b, rx, y, enter="fade", enter_s=0.3, exit="fade", exit_s=0.2, hits=hits_her, amp=1, z=20)

    def duo(lkey, rkey, a, b, hits_l=(), hits_r=()):
        """any two characters in the two windows (user: variations on the minis)"""
        s.show(lkey, a, b, lx, y, enter="fade", enter_s=0.3, exit="fade", exit_s=0.2, hits=hits_l, amp=1, z=20)
        s.show(rkey, a, b, rx, y, enter="fade", enter_s=0.3, exit="fade", exit_s=0.2, hits=hits_r, amp=1, z=20)

    def words(text, ts, col, side, dur=0.8):
        for t in ts:
            for m in side:
                st = s.on(m)
                st.show(s.word(text, col, font=6, shade=DEEP), t, t + dur, st.W / 2, 4, enter="pop", enter_s=0.1,
                        exit="fade", exit_s=0.15, z=30)

    # 'I want your love'
    a, b = 0.4, 30.0
    h1 = c.bars_in(14.0, 16.0)[0] if c.bars_in(14.0, 16.0) else 15.0
    pair(a, h1, times(s, "want", a, h1), c.bars_in(a, h1))
    duo(art(s, "chipmunk"), art(s, "penguin", flip=True), h1, b, times(s, "want", h1, b), c.bars_in(h1, b))
    for t in times(s, "love", a, b):
        across(art(s, "heart"), t, lx + 6, rx - 6)
    # spin: sprites flip every beat
    a, b = 30.0, 37.0
    beats = [a] + c.beats_in(a + 0.1, b - 0.1) + [b]
    for i, (p, q) in enumerate(zip(beats, beats[1:])):
        s.pic((him, himf)[i % 2], p, q, lx, y, z=20)
        s.pic((her, herf)[i % 2], p, q, rx, y, z=20)
    for n, t in enumerate(times(s, "round", a, b)):
        for m, x in ((L, lx), (R, rx)):
            st = s.on(m)
            st.ring(t, st.W / 2, st.H / 2, (PINK, CYAN, GOLD)[n % 3], r=14, width=2, dur=0.4)
    # the verse: she walks over and back
    a, b = 37.0, 71.9
    s.show(him, a, b, lx, y, enter="fade", exit="fade", exit_s=0.2, hits=c.bars_in(a, b), amp=1, z=20)
    mid = 54.5
    s.glide(her, [(a, rx, y), (mid - 2.5, rx, y), (mid, lx + 10, y), (66.0, lx + 10, y), (68.5, rx, y), (b, rx, y)],
            z=21)
    for k, t in enumerate(c.bars_in(a, mid - 6.5)):      # the parade crosses from window to window
        key = art(s, ("lion", "zebra", "giraffe", "penguin", "chipmunk")[k % 5])
        s.glide(key, [(t, lx - 16, y + 1), (t + 6.0, rx + 16, y + 1)], z=19)
    for t in times(s, "shark", a, b):
        s.glide(art(s, "fin"), [(t, rx + 8, y + 6), (t + 1.6, lx - 8, y + 6)], z=26)
    for t in times(s, "love", a, b) + times(s, "inch", a, b):
        across(art(s, "heart"), t, lx + 6, rx - 6)
        across(art(s, "heart"), t + 0.3, rx - 6, lx + 6)
    # chunky chant
    a, b = 71.9, 99.3
    bt = c.beats_in(a, b)
    duos = [(him, her), (art(s, "lion"), art(s, "zebra", flip=True)), (art(s, "giraffe"), art(s, "penguin", flip=True))]
    marks = [a] + c.bars_in(a + 0.5, b)[3::4] + [b]
    for k, (p, q) in enumerate(zip(marks, marks[1:])):
        lk, rk = duos[k % len(duos)]
        duo(lk, rk, p, q, [x for x in bt[::2] if p <= x < q], [x for x in bt[1::2] if p <= x < q])
    words("CHUNKY", times(s, "chunky", a, b)[::2], PURPLE, (L,), 0.5)
    words("PLUMPY", times(s, "plumpy", a, b)[::2], PINK, (R,), 0.5)
    # say my name
    a, b = 99.3, end - 6
    duo(art(s, "chipmunk"), her, a, b, [t for t in times(s, "say", a, b)], c.bars_in(a, b))
    words("NAME", times(s, "name", a, b)[::2], GOLD, (L,), 0.9)
    for k, t in enumerate(times(s, "say", a, b)[::2]):
        x0, x1 = (rx - 6, lx + 6) if k % 2 == 0 else (lx + 6, rx - 6)
        across(art(s, "heart"), t, x0, x1)
    # end
    a = end - 6
    # user (option 3): she is drawn small in the finale so the gold star sits clearly above her
    s.show(him, a, end, lx, y, enter="fade", enter_s=0.3, exit="fade", exit_s=0.2, hits=c.bars_in(a, end), amp=1,
           z=20)
    s.show(art(s, "hippo_girl_s", 2, flip=True), a, end, rx, y + 5, enter="fade", enter_s=0.3, exit="fade",
           exit_s=0.2, hits=c.bars_in(a, end), amp=1, z=20)
    s.show(art(s, "santa"), a, end, lx, y - 10, enter="top", exit="fade", exit_s=1.0, z=22)
    st = s.on(R)
    st.show(art(s, "star"), a, end, st.W / 2, 4, enter="pop", exit="fade", exit_s=1.0, z=26)
    for m in (L, R):
        s.on(m).twinkle(a, end, (RED, GREEN, GOLD, WHITE), count=8, z=4)
    s.windows = [(0.0, end)]

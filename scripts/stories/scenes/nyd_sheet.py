"""Contact sheet of the 'New Year's Day' art: python nyd_sheet.py OUT.png"""
import sys

from PIL import Image

import nyd_common as C

out = Image.new("RGB", (1900, 1500), (24, 24, 40))
x = y = 6
rowh = 0


def add(im, z):
    global x, y, rowh
    im = im.resize((im.width * z, im.height * z), Image.NEAREST)
    if x + im.width > 1894:
        x, y, rowh = 6, y + rowh + 6, 0
    out.paste(im, (x, y), im)
    x += im.width + 6
    rowh = max(rowh, im.height)


for n, _ in C.CITIES:
    add(C.city_im(n, 66, 30, 1), 5)
for k in range(4):
    add(C.horse_im(26, k), 5)
add(C.horse_im(13, 1), 6)
add(C.counter_im(1983, 47, 20, C.TEAL), 5)
add(C.counter_im(1999, 47, 20, C.TEAL, .5), 5)
add(C.globe_im(30, 10, False, .2), 5)
add(C.globe_im(30, 140), 5)
add(C.globe_im(30, -90, True), 5)
add(C.village_im(66, 26), 4)
for p in ("up", "wave", "link", "spark"):
    add(C.pal_im(24, p, C.CRIM, C.TEAL), 5)
add(C.crowd_im(66, 24, 0, (C.WHITE, C.STEEL), True), 5)
add(C.paper_im(40, 34), 4)
add(C.wall_im(66, 44, .8), 3)
add(C.sun_im(66, 30, 12, 0), 4)
add(C.lantern_im(14), 6)
add(C.bloom_im(28, 41, .8), 5)
add(C.bell_im(17, 27, 1), 6)
add(C.flag_im(13, 27, 1), 6)
for k in range(4):
    add(C.burst_im(26, k, C.CRIM), 4)
add(C.aurora_im(66, 44, 0), 4)
add(C.aurora_im(32, 75, 3, True), 3)
add(C.heart_line_im(66, 44, 16, 1.0), 3)
add(C.fir_im(20), 5)
out.save(sys.argv[1])

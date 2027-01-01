"""Contact sheet of the art: python adv_sheet.py OUT.png"""
import sys
from PIL import Image
import adv_common as C
out = Image.new("RGB", (1500, 1180), (24, 24, 40))
x = y = 6
rowh = 0


def add(im, z):
    global x, y, rowh
    im = im.resize((im.width * z, im.height * z), Image.NEAREST)
    if x + im.width > 1494:
        x, y, rowh = 6, y + rowh + 6, 0
    out.paste(im, (x, y), im)
    x += im.width + 6
    rowh = max(rowh, im.height)


for n in C.ITEMS:
    add(C.item_im(n, 26, 0), 4)
for pose in ("stand", "point", "cheer"):
    add(C.pip_im(32, 1, pose), 5)
add(C.calendar_im(66, 44, 9), 5)
add(C.door_im(38, 38, C.SKY), 4)
for t in ("horse", "goose", "hare", "bear"):
    add(C.toy_im(t, 16), 6)
for k in (0, 1):
    add(C.nutcracker_im(16, 20, k), 6)
    add(C.nutcracker_im(8, 40, k), 5)
add(C.clock_im(17, 27, 1, .5), 6)
add(C.fireplace_im(150, 100, 0), 2)
add(C.big_tree_im(32, 75), 4)
add(C.big_tree_im(28, 50, two=True), 4)
add(C.present_cone_im(32, 75), 4)
out.save(sys.argv[1])

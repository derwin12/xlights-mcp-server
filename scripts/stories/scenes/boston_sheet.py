"""Contact sheet of the 'Boston' art: python boston_sheet.py OUT.png"""
import sys
from PIL import Image
import boston_common as C
out = Image.new("RGB", (1500, 1150), (24, 24, 40))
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


add(C.train_im(17, 2, 1), 5)
add(C.city_im(66, 34), 5)
add(C.piano_im(28, 34, 1), 6)
add(C.person_im(20, 0, C.RED, C.DENIM, C.HAIR), 6)
add(C.person_im(20, 1, C.GREEN, C.BLUE, C.GOLD), 6)
add(C.house_im(15, 25, C.BRICK), 6)
add(C.pine_im(20), 5)
add(C.pine_im(30, 1, True), 5)
add(C.skater_im(18, 0, C.RED, C.BLUE, C.GREEN), 6)
add(C.skater_im(18, 1, C.GREEN, C.DENIM, C.RED), 6)
add(C.list_im(30, 40, 3), 5)
add(C.gift_im(12, C.GREEN, C.GOLD), 6)
add(C.heart_im(14), 6)
add(C.lighthouse_im(13, 27, 1), 7)
add(C.skates_im(17, 27, 1), 7)
add(C.traps_im(28, 41, 5, 1), 6)
add(C.duck_im(16, 0, C.RED), 6)
add(C.duck_im(9, 1, C.GREEN, True), 6)
add(C.crossing_im(16, 20, 0), 7)
add(C.cone_tree_im(32, 75), 4)
add(C.bulbs_im(32, 75), 4)
add(C.lighthouse_im(20, 75, 1), 4)
out.save(sys.argv[1])

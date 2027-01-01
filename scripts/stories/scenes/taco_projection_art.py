"""The paintings of the 'Its Raining Tacos' (Christmas version) projector video (AI pictures, scripts/ai_image.py -> Cloudflare; free daily allowance).

    python taco_projection_art.py [NAME ..]          a picture that exists is kept: move it away to get a new one
WIDE are backgrounds, CAST the food on a plain magenta screen, because of the lettuce (cut out in code). All designs are our own.
"""
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import cv2
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import local_paths  # noqa: E402
from ai_image import generate  # noqa: E402

ART = local_paths.WORK / "Projection-Playlist/tacos/art"
STYLE = (" Very wide panoramic funny cartoon picture book painting, broad bold simple shapes, rich saturated glowing colors, strong contrast, "
         "no people, no animals, no text, no letters, no frame.")
WIDE = {
    "village": "Snowy village at night, cozy little houses with glowing yellow windows and colored lights along the horizon, deep blue sky, smooth bright blue snow field in the lower half.",
    "room": "Bright cozy living room lit by warm golden light, big brick fireplace with a warm fire, bright red wall with green garlands and golden lights, no furniture, wide bright honey colored wooden floor in the lower half.",
    "fiesta": "Mexican town plaza at dusk, colorful houses in turquoise, pink and orange, strings of colorful paper banners and lanterns across a violet sky, smooth orange tiled ground in the lower half.",
    "sky": "High above soft glowing clouds, deep blue starry sky without moon, flat wide sea of fluffy bright blue, pink and violet clouds in the lower half.",
    "street": "Bright winter town street in daylight, colorful shops with snowy roofs and striped awnings along the horizon, turquoise sky, smooth pale blue snowy road in the lower half.",
    "workshop": "Toy workshop at the north pole, bright green wall with two long shelves of big colorful wrapped presents, warm lamps, red and white checkered floor in the lower half, the painting fills the whole picture to every edge.",
    "cheese": "Dream landscape made of yellow cheese, cheese mountains with round holes on the horizon, orange sky, smooth melted golden cheese lake in the lower half.",
    "square": "Snowy town square at night with rows of tall decorated fir trees full of colorful glowing lights and golden stars on the horizon, dark blue sky, smooth violet blue snow in the lower half.",
}
BACK = ", whole object visible, one single object, isolated on a plain flat bright magenta pink background, no shadow, no text."
TOY = " Cute happy cartoon character with big friendly eyes and a smile, glossy picture book painting, simple rounded shape, front view" + BACK
THING = " Glossy cartoon picture book painting, simple bold shapes, bright colors" + BACK
CAST = {
    "taco": "Crunchy yellow taco shell seen from the side, full of green lettuce, red tomato and yellow cheese." + THING,
    "happy": "Crunchy yellow taco full of green lettuce, red tomato and yellow cheese, the face is on the shell." + TOY,
    "santa": "Crunchy yellow taco full of green lettuce and tomato, wearing a red Santa hat and a fluffy white beard, the face is on the shell." + TOY,
    "deer": "Crunchy yellow taco full of green lettuce, with brown reindeer antlers and a round red nose, the face is on the shell." + TOY,
    "elf": "Crunchy yellow taco full of green lettuce and tomato, wearing a pointed green elf hat with a golden bell, the face is on the shell." + TOY,
    "avocado": "Half an avocado wearing a red striped winter scarf." + TOY,
    "tomato": "Round red tomato wearing a white knitted winter hat." + TOY,
    "sauce": "Red hot sauce bottle with a yellow cap and a green bow." + TOY,
    "cheesy": "Yellow wedge of cheese with round holes." + TOY,
    "sleigh": "Big red and gold Santa sleigh seen from the side, piled high with yellow tacos, front of the sleigh pointing to the right, empty of people." + THING,
    "truck": "Turquoise and red food truck seen from the side with a striped awning, snow on its roof, a giant taco on top, colored lights, driving to the right." + THING,
    "stocking": "Red Christmas stocking with white fluffy top, two yellow tacos sticking out of it." + THING,
    "tree": "Decorated green Christmas tree with a golden star on top, little yellow tacos as ornaments, red pot." + THING,
    "bell": "Shiny golden bell with a big red bow on top." + THING,
}
SEEDS = {"workshop": 23, "room": 12, "sky": 12}


MOONS = {"fiesta": (.195, .32, 34)}                                  # a little moon that would sit on a head: painted over


def make(name):
    out = ART / f"{name}.png"
    if not out.exists():
        w = name in WIDE
        generate(WIDE[name] + STYLE if w else CAST[name], size=(1920, 800) if w else (768, 768), seed=SEEDS.get(name, 11)).save(out)
        if name in MOONS:
            im, (x, y, r) = cv2.imread(str(out)), MOONS[name]
            m = np.zeros(im.shape[:2], np.uint8)
            cv2.circle(m, (round(x * im.shape[1]), round(y * im.shape[0])), r, 255, -1)
            cv2.imwrite(str(out), cv2.inpaint(im, m, 9, cv2.INPAINT_TELEA))
    return name


if __name__ == "__main__":
    ART.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(4) as ex:
        print(*ex.map(make, sys.argv[1:] or [*WIDE, *CAST]))

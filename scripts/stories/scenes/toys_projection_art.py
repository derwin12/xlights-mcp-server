"""The paintings of the 'Youve Got a Friend in Me' projector video (AI pictures, scripts/ai_image.py -> Cloudflare; free daily allowance).

    python toys_projection_art.py [NAME ..]          a picture that exists is kept: move it away to get a new one
CAST is a toy box of our own design on a plain green or magenta screen (cut out in code): no characters from any film.
"""
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import cv2
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import local_paths  # noqa: E402
from ai_image import generate  # noqa: E402

ART = local_paths.WORK / "Projection-Playlist/friend/art"
LOOK = " Original toy design, warm glossy picture book painting, simple bold rounded shapes, whole object visible, one single object, isolated on a plain flat bright "
MAGENTA, GREEN = (LOOK + c + " background, no shadow, no text, no letters." for c in ("magenta pink", "green"))
STYLE = (" Very wide panoramic picture book painting, broad bold simple shapes, rich saturated glowing colors, strong contrast, "
         "no people, no animals, no text, no letters, no frame, the painting fills the whole picture to every edge.")
WIDE = {
    "bedroom": "Cozy attic bedroom at night, deep blue wooden wall with a big round window full of moonlight and stars, patchwork quilt bed, smooth blue moonlit wooden floor in the lower half.",
    "shelf": "Warm playroom wall in teal with long wooden shelves full of colorful books and boxes, glowing yellow paper lanterns, smooth warm honey wooden floor in the lower half.",
    "hills": "Toy landscape sewn from felt and fabric, round green and turquoise quilted hills with button flowers and felt trees on the horizon, bright blue evening sky with a golden glow, smooth green felt meadow in the lower half.",
    "city": "City skyline built from giant colorful wooden building blocks, arches, towers and triangle roofs along the horizon, deep violet evening sky, smooth royal blue carpet in the lower half.",
    "fort": "Inside a big blanket fort at night, hanging quilts in red, orange and gold lit warmly from within, strings of small golden lights, soft pile of pillows along the horizon, smooth dark red carpet in the lower half.",
    "party": "Playroom decorated for a party at night, purple wall with rows of colorful triangle flags, balloons and strings of glowing colored lights, smooth shiny violet floor in the lower half.",
}
CAST = {
    "bear": "Patchwork rag teddy bear sewn from honey brown, cream and blue checked cloth squares, one button eye and one stitched eye, blue knitted scarf, kind smile, standing, front view." + GREEN,
    "monkey": "Sock monkey plush toy knitted from grey and cream wool, big red smile, red and white striped knitted hat, long arms, standing, front view." + GREEN,
    "fox": "Knitted fox plush toy, bright orange and cream wool, teal sweater with a white snowflake, happy face, sitting, front view, no tail visible." + MAGENTA,
    "penguin": "Round plush penguin toy, navy blue and white, orange beak and feet, big red earmuffs, happy face, standing, front view." + GREEN,
    "horse": "Wooden rocking horse toy, white with brown spots, red saddle, golden yarn mane, on blue curved rockers, seen from the side facing right." + GREEN,
    "jack": "Jack-in-the-box toy, a happy smiling puppet with a yellow and blue jester hat on a spring, popping out of a red box with yellow stars, front view." + GREEN,
    "duck": "Wooden pull-along duck toy on four red wheels, painted white and yellow with an orange beak, seen from the side facing right." + MAGENTA,
    "dino": "Knitted wool long-neck dinosaur toy, orange with cream stripes, tiny blue bobble hat, happy face, standing, seen from the side facing right." + GREEN,
    "elephant": "Grey corduroy elephant plush toy with polka dot ears, sitting, happy face, front view." + GREEN,
    "top": "Spinning top toy, tin, with red, yellow and blue stripes and a wooden handle." + GREEN,
    "train": "Wooden toy steam train engine, red and blue with yellow wheels, seen from the side facing right." + GREEN,
    "wagon": "Open wooden toy train wagon, yellow with red wheels, filled with colorful balls, seen from the side." + GREEN,
    "drum": "Toy drum, red and white with golden ropes and two wooden drum sticks on top." + GREEN,
    "blocks": "Small tower of four colorful wooden building blocks with a star, a heart, a moon and a circle painted on them." + GREEN,
    "ball": "Big beach ball toy with orange, white and turquoise segments." + MAGENTA,
}
SEEDS = {"fox": 14}


STICKS = [(.300, .248, .376, .490), (.448, .225, .508, .435), (.587, .205, .652, .425), (.695, .310, .772, .540)]      # stray sticks in the city's sky


def clean_sky(out):
    """Cover each stick with the sky of the same height, taken at the clear left edge."""
    im = cv2.imread(str(out))
    h, w = im.shape[:2]
    sky = np.median(im[:, int(.012 * w):int(.045 * w)], 1)
    sky[int(.47 * h):] = sky[int(.47 * h)]
    m = np.zeros((h, w), np.uint8)
    for x0, y0, x1, y1 in STICKS:
        cv2.line(m, (int(x0 * w), int(y0 * h)), (int(x1 * w), int(y1 * h)), 255, 15)
    f = cv2.GaussianBlur(m, (0, 0), 2)[..., None] / 255.0
    cv2.imwrite(str(out), im * (1 - f) + sky[:, None] * f)


def make(name):
    out = ART / f"{name}.png"
    if not out.exists():
        w = name in WIDE
        generate(WIDE[name] + STYLE if w else CAST[name], size=(1920, 800) if w else (768, 768), seed=SEEDS.get(name, 11)).save(out)
        if name == "city":
            clean_sky(out)
    return name


if __name__ == "__main__":
    ART.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(4) as ex:
        print(*ex.map(make, sys.argv[1:] or [*WIDE, *CAST]))

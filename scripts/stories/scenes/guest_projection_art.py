"""The paintings of the 'Be Our Guest' projector video (AI pictures, scripts/ai_image.py -> Cloudflare; free daily allowance).

    python guest_projection_art.py [NAME ..]          a picture that exists is kept: move it away to get a new one
WIDE are backgrounds, CAST the tableware on a plain green screen (cut out in code). All designs are our own, none is a film character.
"""
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import local_paths  # noqa: E402
from ai_image import generate  # noqa: E402

ART = local_paths.WORK / "Projection-Playlist/guest/art"
STYLE = (" Very wide panoramic fairy tale book painting, broad bold simple shapes, rich saturated glowing colors, strong contrast, "
         "no people, no animals, no text, no letters, no frame.")
WIDE = {
    "castle": "Grand fairy tale castle with many pointed towers and warm glowing windows on a hill at night, deep blue starry sky, calm lake in the lower half with golden reflections.",
    "curtain": "Closed theater curtain of rich crimson velvet with gold trim filling the upper part, polished golden wooden stage floor in the lower part, warm footlights.",
    "hall": "Magnificent golden castle ballroom, tall arched windows with deep blue night outside, golden columns, crystal chandeliers, shining amber marble floor in the lower half with reflections.",
    "table": "Long royal banquet table seen from the front, royal blue tablecloth with gold trim filling the lower half, row of lit candles and golden dishes along the table edge, dark crimson wall behind.",
    "sunset": "Paris at pink and violet sunset, Eiffel Tower and old rooftops along the river, river in the lower half with pink and gold reflections.",
    "sweets": "Dream landscape made of giant colorful cakes, cupcakes, cream swirls and strawberries on the horizon, pink sky, smooth pastel frosting ground in the lower half.",
    "dusty": "Old forgotten castle ballroom at night, cold blue moonlight through tall arched windows, cobwebs, covered furniture, dusty blue floor in the lower half.",
    "kitchen": "Cozy castle kitchen, shining copper pots on the wall, big glowing fireplace, shelves with blue china, warm wooden floor in the lower half.",
    "tea": "Bright turquoise tea room, one long wall with a long shelf of colorful teapots, warm golden lamps, pink and white checkered floor in the lower half.",
}
TOY = (" Cute happy cartoon character with big friendly eyes and a smile, glossy fairy tale book painting, simple rounded shape, front view, whole object visible, "
       "one single object, isolated on a plain flat bright green background, no shadow, no text.")
FOOD = " Glossy fairy tale book painting, simple bold shapes, bright colors, one single object, whole object visible, isolated on a plain flat bright green background, no shadow, no text."
CAST = {
    "candle": "Silver candelabra with three lit white candles with big yellow flames, red bow tie on its stem." + TOY,
    "teapot": "Round turquoise porcelain teapot with orange flowers and a gold lid." + TOY,
    "cup": "Small orange porcelain teacup with white dots." + TOY,
    "plate": "Round dinner plate character: the white plate itself has two big eyes and a smiling mouth, wide gold and royal blue rim." + TOY,
    "fork": "Shiny golden fork standing upright." + TOY,
    "spoon": "Shiny silver spoon standing upright." + TOY,
    "clock": "Small round red alarm clock with two bells on top and little feet." + TOY,
    "soup": "Steaming golden soup bowl with orange tomato soup and herbs." + FOOD,
    "stew": "Copper pot full of beef stew with carrots, steam." + FOOD,
    "cheese": "Big yellow wedge of cheese with holes." + FOOD,
    "souffle": "Tall golden cheese souffle in a white ramekin." + FOOD,
    "pie": "Round cherry pie with lattice crust, one slice cut." + FOOD,
    "pudding": "Wobbly caramel pudding on a small plate with a cherry on top." + FOOD,
    "cake": "Three layer birthday style cake with pink frosting and strawberries." + FOOD,
    "glass": "Golden goblet full of sparkling red grape juice." + FOOD,
    "napkin": "White cloth napkin folded like a bow tie with gold edge." + FOOD,
}

SEEDS = {"plate": 23, "tea": 5}

MAGENTA = ("teapot", "soup")                      # these have green or turquoise in them


def make(name):
    out = ART / f"{name}.png"
    if not out.exists():
        w = name in WIDE
        text = WIDE[name] + STYLE if w else CAST[name]
        if name in MAGENTA:
            text = text.replace("bright green background", "bright magenta pink background")
        generate(text, size=(1920, 800) if w else (768, 768), seed=SEEDS.get(name, 11)).save(out)
    return name


if __name__ == "__main__":
    ART.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(4) as ex:
        print(*ex.map(make, sys.argv[1:] or [*WIDE, *CAST]))

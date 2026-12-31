"""The paintings of the Pictures Of You projector video (AI pictures, scripts/ai_image.py -> Cloudflare; free daily allowance).

    python poy_projection_art.py [NAME ..]          a picture that exists is kept: move it away to get a new one
WIDE are the backgrounds (what moves is drawn by projection_pictures.py), PHOTO the pictures inside the instant photos.
"""
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import local_paths  # noqa: E402
from ai_image import generate  # noqa: E402

ART = local_paths.WORK / "Projection-Playlist/pictures/art"
STYLE = (" Very wide panoramic oil painting, straight level horizon exactly at half height, broad bold simple shapes, rich saturated glowing colors, "
         "strong contrast, no people, no animals, no text, no letters, no frame.")
SMALL = " Close-up oil painting, one big simple subject filling the picture, centered, bold shapes, bright saturated colors, strong contrast, no text, no letters, no frame, no border."
WIDE = {
    "intro": "Quiet lake at blue twilight, indigo and violet sky, first stars, soft lights of a far shore on the horizon, reflections in the water in the lower half.",
    "JAN": "January: snowy fir forest along the horizon in clear blue morning light, sparkling blue snowfield in the lower half.",
    "FEB": "February: frozen pond at rose pink and magenta dusk, snowy banks on the horizon, pink light on the ice in the lower half.",
    "MAR": "March: vivid emerald green Irish hills on the horizon, fresh bright green meadow in the lower half, bright teal sky with white clouds.",
    "APR": "April: grey blue rain clouds with a bright rainbow, blossoming pink cherry trees along the horizon, shining wet lake in the lower half.",
    "MAY": "May: sunny meadow full of large pink, yellow and white flowers in the lower half, gentle hills on the horizon, clear bright blue sky.",
    "JUN": "June: tropical beach, brilliant turquoise sea on the horizon, bright golden sand and shallow turquoise water in the lower half, sunny blue sky.",
    "JUL": "July: seaside amusement pier with a lit ferris wheel on the horizon at hot pink and orange sunset, sea in the lower half with pink reflections.",
    "AUG": "August: deep blue summer sea in the lower half with sun glitter, small rocky islands on the horizon, golden afternoon sky.",
    "SEP": "September: apple orchard rows on the horizon in golden light, red apples and golden grass in the lower half, warm yellow sky.",
    "OCT": "October: pumpkin field with many large glowing orange pumpkins in the lower half, bare trees on the horizon, purple dusk sky with a big moon.",
    "NOV": "November: blazing orange and red autumn forest along the horizon, mirrored in a calm lake in the lower half, soft violet sky.",
    "DEC": "December: snowy village with colorful Christmas lights and lit fir trees along the horizon, blue snow with warm light in the lower half, deep blue starry night.",
    "sea": "Dark violet stormy sea at night in the lower half, magenta and indigo clouds, one band of rose light along the horizon.",
    "count": "Snowy town square at night, old houses with golden windows along the horizon, deep indigo starry sky, smooth violet snow with gold light in the lower half.",
    "newyear": "Harbor town at night with thousands of golden and pink lights along the horizon, deep indigo sky, calm water with long gold and pink reflections in the lower half, no fireworks.",
}
PHOTO = {
    "camera": "Vintage silver and black instant camera with a big blue glass lens, front view, isolated on a plain flat bright green background.",
    "p_JAN": "Smiling snowman with orange carrot nose and red scarf, blue background.",
    "p_FEB": "Big glossy red heart, pink background.",
    "p_MAR": "One big green four leaf clover, dark teal background.",
    "p_APR": "One open red umbrella in blue rain.",
    "p_MAY": "One big pink daisy flower with yellow center, sky blue background.",
    "p_JUN": "Big golden sun with rays over a turquoise sea.",
    "p_JUL": "Ice cream cone with pink and mint scoops, bright yellow background.",
    "p_AUG": "One sailboat with white sails on a deep blue sea.",
    "p_SEP": "One shiny red apple with a green leaf, golden background.",
    "p_OCT": "One glowing carved jack-o-lantern pumpkin with a friendly smile, purple background.",
    "p_NOV": "One big orange maple leaf, dark blue background.",
    "p_DEC": "Decorated Christmas tree with colorful lights and a gold star, night blue background.",
}


SEEDS = {"DEC": 12}                                                 # the first try had a line across the sky


def make(name):
    out = ART / f"{name}.png"
    if not out.exists():
        wide = name in WIDE
        generate((WIDE[name] + STYLE) if wide else PHOTO[name] + SMALL, size=(1920, 800) if wide else (768, 768), seed=SEEDS.get(name, 1989)).save(out)
    return name


if __name__ == "__main__":
    ART.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(4) as ex:
        print(*ex.map(make, sys.argv[1:] or [*WIDE, *PHOTO]))

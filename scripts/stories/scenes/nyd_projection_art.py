"""The painted backgrounds of the New Year's Day projector video (AI pictures, scripts/ai_image.py -> Cloudflare; free daily allowance).

    python nyd_projection_art.py [NAME ..]          a picture that exists is kept: move it away to get a new one
Pictures only have what stands still. Everything that moves (snow, fireworks, years, city names) is drawn by projection_newyear.py.
"""
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import local_paths  # noqa: E402
from ai_image import generate  # noqa: E402

ART = local_paths.WORK / "Projection-Playlist/newyear/art"
STYLE = (" Very wide panoramic oil painting, straight level horizon exactly at half height, broad bold simple shapes, rich saturated glowing colors, "
         "strong contrast, no people, no animals, no text, no letters, no signs, no frame.")
CITY = " at night across dark calm water, lit golden, tall against a deep {} sky, low city lights along the shore, long colorful light reflections on the water in the lower half, no fireworks."
PROMPTS = {
    "aurora": "Vast flat snowfield at night under a teal and violet aurora, dark fir trees along the horizon, glowing blue snow in the lower half.",
    "plain": "Wide snowy plain in cold blue moonlight, distant white mountains on the horizon, violet and frost blue sky with stars, smooth snow drifts in the lower half.",
    "village": "Snowy village with glowing golden windows along the horizon at night, violet sky with stars, smooth blue snow in the lower half.",
    "violet": "Frozen lake at night, glowing violet and gold clouds, low dark hills on the horizon, the ice in the lower half mirrors the violet and gold sky.",
    "red": "Blood red dramatic sky with glowing crimson clouds over a white snowfield, black bare trees along the horizon, pink lit snow in the lower half.",
    "redgold": "Burning crimson and gold storm clouds at dusk over a snowy river valley, low dark hills, river in the lower half reflecting red and gold.",
    "teal": "Calm winter sea at night, teal glowing sky with stars, low snowy islands on the horizon, teal light on the water in the lower half.",
    "sydney": "Sydney Opera House and Harbour Bridge" + CITY.format("violet"),
    "tokyo": "Tokyo skyline with the red Tokyo Tower" + CITY.format("magenta and blue"),
    "cairo": "The three great pyramids of Giza at night, lit golden, against a deep violet starry sky, river Nile with palm trees along the shore and golden reflections in the lower half, no fireworks.",
    "paris": "The Eiffel Tower" + CITY.format("blue"),
    "london": "Big Ben clock tower and the Houses of Parliament" + CITY.format("indigo"),
    "newyork": "New York Manhattan skyline with the Empire State Building" + CITY.format("violet"),
    "lake": "Dark mountain lake at night, deep violet sky, low snowy mountains on the horizon, gold and violet light reflecting on the water in the lower half, no fireworks.",
    "sunrise": "First sunrise over a snowy land, huge golden half sun on the horizon, coral pink and violet sky with glowing clouds, golden light across the snow in the lower half.",
}


def make(name):
    out = ART / f"{name}.png"
    if not out.exists():
        generate(PROMPTS[name] + STYLE, size=(1920, 800), seed=2027).save(out)
    return name


if __name__ == "__main__":
    ART.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(4) as ex:
        print(*ex.map(make, sys.argv[1:] or PROMPTS))

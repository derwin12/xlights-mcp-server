"""The painted backgrounds of the End Of The World projector video (AI pictures, scripts/ai_image.py -> Cloudflare; free daily allowance).

    python eotw_projection_art.py [NAME ..]          a picture that exists is kept: move it away to get a new one
Only what stands still is painted. What moves (water, birds, stars, petals, the hourglass) is drawn by the song's projector script.
"""
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import local_paths  # noqa: E402
from ai_image import generate  # noqa: E402

ART = local_paths.WORK / "Projection-Playlist/eotw/art"
STYLE = (" Very wide panoramic oil painting, straight level horizon exactly at half height, broad bold simple shapes, rich saturated glowing colors, "
         "strong contrast, no people, no animals, no birds, no text, no letters, no frame.")
PROMPTS = {
    "moonsea": "Huge glowing full moon low over a calm deep blue night sea, champagne colored path of moonlight on the water in the lower half.",
    "sunrise": "Large golden sun just rising out of the sea, champagne and amber sky, deep blue upper sky, golden light path on the water in the lower half.",
    "tide": "Deep blue ocean at twilight, big rolling waves with bright white foam in the lower half, champagne glow along the horizon.",
    "earth": "Curved glowing edge of planet Earth seen from space, blue oceans and white clouds filling the lower half, thin bright atmosphere line, starry deep blue space above.",
    "clouds": "Above a sea of soft glowing clouds at dawn, champagne, peach and ice blue clouds filling the lower half, clear blue sky above.",
    "stars": "Brilliant milky way over a still mirror lake at night, ice blue and gold stars reflected in the water in the lower half, low dark hills on the horizon.",
    "morning": "Bright spring morning over wide rolling meadows, warm golden light, pale blue sky, green and gold fields with pink flowers in the lower half.",
    "dunes": "Golden sand dunes at dusk, smooth flowing dunes glowing amber in the lower half, deep blue sky with the last light on the horizon.",
    "rosesky": "Deep rose and crimson sunset clouds over a calm sea, glowing rose light on the water in the lower half.",
    "rain": "Dark blue rainy evening sea, heavy blue clouds with one soft champagne gap of light, silver light on the water in the lower half.",
    "roses": "Endless field of large glowing red roses filling the lower half, deep blue evening sky with a warm champagne horizon.",
}


def make(name):
    out = ART / f"{name}.png"
    if not out.exists():
        generate(PROMPTS[name] + STYLE, size=(1920, 800), seed=2026).save(out)
    return name


if __name__ == "__main__":
    ART.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(4) as ex:
        print(*ex.map(make, sys.argv[1:] or PROMPTS))

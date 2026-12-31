"""The paintings of the Baby Shark projector video (AI pictures, scripts/ai_image.py -> Cloudflare; free daily allowance).

    python shark_projection_art.py [NAME ..]          a picture that exists is kept: move it away to get a new one
WIDE are backgrounds, CAST the characters on a plain screen colour (cut out by projection_shark.py). The sharks are our own family.
"""
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import local_paths  # noqa: E402
from ai_image import generate  # noqa: E402

ART = local_paths.WORK / "Projection-Playlist/shark/art"
STYLE = (" Underwater scene, very wide panoramic children's book painting, sea floor begins exactly at half height, the lower half is all sea floor, broad bold simple shapes, "
         "rich saturated glowing colors, strong contrast, no fish, no animals, no people, no text, no letters, no frame.")
WIDE = {
    "reef": "Sunny coral reef, sun rays through clear turquoise water, big pink, orange and yellow corals on bright golden sand.",
    "kelp": "Tall emerald kelp forest in blue water, sun rays, purple and pink sea anemones on teal sand.",
    "wreck": "Old wooden sunken pirate ship and an open treasure chest full of gold, blue water, golden glow on the sand.",
    "neon": "Magical night reef, neon glowing corals in hot pink, electric blue, violet and lime, dark deep blue water, glowing violet sand.",
    "temple": "Sunken ancient stone temple with columns and arches, violet and teal water, glowing orange corals on blue sand.",
    "dark": "Dark deep blue canyon between tall black rocks, red and orange glowing vents, dramatic, crimson glow on the sea floor.",
    "shore": "Bright shallow lagoon close to the surface, brilliant golden sunlight, sparkling turquoise water, white sand with colorful shells and starfish shapes.",
    "party": "Rainbow coral garden, every coral a different bright color, colorful light beams from above, pink and yellow sand.",
}
SHARK = (" Full body side view facing right, whole body visible with tail, happy open smile, big friendly eyes, white belly, chubby simple rounded cartoon shape, "
         "glossy children's book painting, one single character, isolated on a plain flat {} background, no water, no shadow, no text.")
CAST = {
    "baby": "Cute tiny baby shark, bright yellow, very big eyes, very round." + SHARK.format("bright green"),
    "mommy": "Cute mother shark, hot pink, long eyelashes, small flower on her head." + SHARK.format("bright green"),
    "daddy": "Cute strong father shark, bright blue, big fins, wide grin." + SHARK.format("bright green"),
    "grandma": "Cute grandmother shark, bright orange, round glasses, pearl necklace." + SHARK.format("bright green"),
    "grandpa": "Cute grandfather shark, lime green, big white moustache, captain's hat." + SHARK.format("hot magenta"),
    "crab": "Cute happy red crab with raised claws, front view." + SHARK.format("bright green").replace(" Full body side view facing right, whole body visible with tail,", " Whole body visible,").replace(" white belly,", ""),
    "octopus": "Cute happy purple octopus with curly arms, front view." + SHARK.format("bright green").replace(" Full body side view facing right, whole body visible with tail,", " Whole body visible,").replace(" white belly,", ""),
    "turtle": "Cute happy sea turtle, green with a colorful shell, swimming." + SHARK.format("hot magenta").replace(" with tail", "").replace(" white belly,", ""),
    "clown": "Cute happy clownfish, orange with white stripes." + SHARK.format("bright green").replace(" white belly,", ""),
}


def make(name):
    out = ART / f"{name}.png"
    if not out.exists():
        w = name in WIDE
        generate(WIDE[name] + STYLE if w else CAST[name], size=(1920, 800) if w else (1024, 768), seed=7).save(out)
    return name


if __name__ == "__main__":
    ART.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(4) as ex:
        print(*ex.map(make, sys.argv[1:] or [*WIDE, *CAST]))

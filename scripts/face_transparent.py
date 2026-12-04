"""Make drawn face images transparent: every pure-black (0,0,0) pixel -> alpha 0, the rest untouched (user 2026-12-04:
"lets make the face images transparent"). ghibli_face.py now saves faces this way; this converts the older folders.
A transparent face layers over whatever is below it on the matrix (face_backgrounds.py, a story) with no
"Transparent Black" setting - and the same in a package someone else imports.

    python scripts/face_transparent.py SHOW/Faces/KristenDoll [SHOW/Faces/SNCGuy ...]

Only .png files; already-transparent images are skipped. Originals kept in <folder>/_opaque_backup/.
"""
import shutil
import sys
from pathlib import Path

from PIL import Image


def transparent(im: Image.Image) -> Image.Image:
    im = im.convert("RGBA")
    px = im.load()
    for y in range(im.height):
        for x in range(im.width):
            r, g, b, a = px[x, y]
            if r == 0 and g == 0 and b == 0:
                px[x, y] = (0, 0, 0, 0)
    return im


def main():
    for folder in map(Path, sys.argv[1:]):
        n = 0
        for p in sorted(folder.glob("*.png")):
            im = Image.open(p)
            if im.mode == "RGBA" and im.getextrema()[3][0] == 0:
                continue
            bak = folder / "_opaque_backup"
            bak.mkdir(exist_ok=True)
            if not (bak / p.name).exists():
                shutil.copy2(p, bak / p.name)
            transparent(im).save(p)
            n += 1
        print(f"{n:3d} images made transparent  {folder}")


if __name__ == "__main__":
    main()

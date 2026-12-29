"""Mock-ups on house previews that were rendered from another camera angle than Dream On's.

    python projection_mockup.py check OUT.png            outlines, window masks and roof on every preview
    python projection_mockup.py KEY OUT.mp4 PROJ.mp4     the combined video for one song (KEY as in FITS)

FITS holds, in pixels of that preview: the visible wall corners (top left, top right, bottom right, bottom left) and the ends of
the lower roof's eave (left at the valley, right). A new preview needs these six points; read them off an enlarged frame.
"""
import importlib
import sys

import cv2
import numpy as np

HOUSE = "E:/2023/ShowFolder3D/HousePreviewVideos/"
FITS = {
    "poy": ("The Cure - Pictures Of You (2026) v20 HD", 2560, 1122, [(1293.6, 410), (1770.7, 410), (1766.4, 474.8), (1293.6, 473.8)], [(1320.1, 544.3), (1908.2, 545.7)]),
    "thunder": ("Garth Brooks - The Thunder Rolls v6 HD", 1920, 1080, [(955.9, 452.2), (1340.9, 452.2), (1338.1, 502.2), (955.9, 502.7)], [(978.9, 560.7), (1446.9, 561.3)]),
    "kiss": ("KISS - Rock And Roll All Nite (2026) v18 HD", 1920, 1080, [(911.7, 438.9), (1355.9, 438.9), (1354.2, 502.2), (911.7, 502.8)], [(933.9, 555.4), (1488.3, 555.4)]),
    "omt": ("Daft Punk - One More Time (2026) v4 HD", 1920, 1080, [(992.9, 459.5), (1456.5, 459.8), (1453.8, 523.8), (992.9, 522.1)], [(1020.0, 583.7), (1598.1, 587.4)]),
    "frosty": ("Gene Autry - Frosty The Snowman (2026) v8 HD", 1920, 1080, [(955.9, 452.2), (1340.9, 452.2), (1338.1, 502.2), (955.9, 502.7)], [(978.9, 560.7), (1446.9, 561.3)]),
}


def fit(D, key):
    """Point the shared mock-up at this preview; returns its path."""
    name, w, h, wall, eave = FITS[key]
    z = h / 810
    to = lambda p: np.float32([((x - w / 2) / z + 960, y / z) for x, y in p])                 # noqa: E731
    D.PREVIEW = to(wall)
    D.PREVIEW_ROOF = to([wall[3], wall[2], eave[1], eave[0]])
    s = (D.PREVIEW[1][0] - D.PREVIEW[0][0]) / 352.5                  # the same framing as Dream On's mock-up
    D.VIEW = (float(D.PREVIEW[0][0] - 320 * s), float(D.PREVIEW[0][1] - 215.5 * s), 880 * s, 495 * s)
    return HOUSE + name + ".mp4"


def check(out):
    import subprocess
    import dream_projection as D
    rows = []
    for key, (_, w, h, _, _) in FITS.items():
        f = fit(D, key)
        x = subprocess.run(["ffmpeg", "-v", "error", "-ss", "60", "-i", f, "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True, check=True).stdout
        z, V = h / 810, D.VIEW
        A = np.float32([[1920 / V[2] / z, 0, -(w / 2 + (V[0] - 960) * z) * 1920 / V[2] / z], [0, 1920 / V[2] / z, -V[1] * z * 1920 / V[2] / z]])
        im = cv2.warpAffine(cv2.convertScaleAbs(np.frombuffer(x, np.uint8).reshape(h, w, 3), alpha=4), A, (1920, 1080))
        o = np.float32(V[:2])
        k = 1920 / V[2]
        q = np.float32([(D.WALL[0], D.WALL[3]), (D.WALL[1], D.WALL[3]), (D.WALL[1], D.WALL[2]), (D.WALL[0], D.WALL[2])])
        M = cv2.getPerspectiveTransform(q, (D.PREVIEW - o) * k)
        for a, b, c, d in D.OPEN:
            p = cv2.perspectiveTransform(np.float32([[(a, d), (b, d), (b, c), (a, c)]]), M)
            cv2.polylines(im, [np.int32(p)], True, (0, 255, 255), 3)
        cv2.polylines(im, [np.int32((D.PREVIEW - o) * k)], True, (0, 0, 255), 2)
        cv2.polylines(im, [np.int32((D.PREVIEW_ROOF - o) * k)], True, (255, 0, 255), 3)
        rows.append(im[430:760, 600:1800])
    cv2.imwrite(out, np.vstack(rows))


if __name__ == "__main__":
    if sys.argv[1] == "check":
        check(sys.argv[2])
    else:
        key, out, proj = sys.argv[1:4]
        sys.argv = sys.argv[:1]
        m = importlib.import_module(key + "_projection")
        m.D.mockup(out, proj, fit(m.D, key), "bare")

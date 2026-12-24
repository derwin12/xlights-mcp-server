"""The mask of the projection backdrops, kept apart from the videos so it can be changed without drawing them again.

    python projection_mask.py mask  MASK.png                       the mask as a picture (white = lit), from the layout sizes
    python projection_mask.py apply MASTER.mp4 MASK.png OUT.mp4    cut a --master video with it: the file for the Pi
"""
import subprocess
import sys


def mask(out):
    import cv2
    import numpy as np

    import dream_projection as D
    m = np.zeros((D.OUT_H, D.OUT_W), np.uint8)
    m[D.TOP:D.TOP + D.H] = (D.REAL_MASK[..., 0] * 255 + 0.5).astype(np.uint8)
    if not cv2.imwrite(out, m):
        raise OSError(out)


def apply(master, png, out):
    enc = ["-c:v", "libx264", "-preset", "fast", "-profile:v", "high", "-level", "4.1", "-pix_fmt", "yuv420p", "-g", "30", "-bf", "2", "-crf", "17",
           "-maxrate", "18M", "-bufsize", "24M", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv"]
    chain = ("[0:v]scale=in_color_matrix=bt709:in_range=tv,format=gbrp[a];[1:v]format=gbrp[b];"
             "[a][b]blend=all_mode=multiply:shortest=1,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[v]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", master, "-loop", "1", "-framerate", "30", "-i", png, "-filter_complex", chain, "-map", "[v]",
                    *enc, "-an", "-movflags", "+faststart", out], check=True)


if __name__ == "__main__":
    {"mask": mask, "apply": apply}[sys.argv[1]](*sys.argv[2:])

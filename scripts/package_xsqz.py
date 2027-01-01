r"""Package a generated MH sequence as an xLights .xsqz (zip) for sharing.

usage: python scripts/package_xsqz.py "Halloween Is Here v1" [--show F:\ShowFolderAI] [--no-media]
Contents: xlights_rgbeffects.xml, xlights_networks.xml, the .xsq (bare mediaFile name), the media file
(left out with --no-media), any show-relative pictures the Pictures effects use (e.g. Images/LyricIcons/*) and the
Shader effects' .fs files at their show-relative path (Shaders/*), the face images of the face definitions the
sequence carries (Faces/*), and with --no-media still our own story renders (.mov Video effects) but never the
artist's music video (.mp4).
Written to <show>\packages\<name>.xsqz (or --out). Use the generated .xsq, not one xLights re-saved.
"""
import argparse
import re
import sys
import zipfile
from pathlib import Path
import local_paths  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("name")
    ap.add_argument("--show", default=str(local_paths.AI))
    ap.add_argument("--no-media", action="store_true", help="leave the audio out (sequences for sale; buyers supply the song)")
    ap.add_argument("--out", help="output .xsqz path (default <show>/packages/<name>.xsqz)")
    a = ap.parse_args()
    show = Path(a.show)
    xsq = show / f"{a.name}.xsq"
    text = xsq.read_text(encoding="utf-8")
    m = re.search(r"<mediaFile>(.*?)</mediaFile>", text)
    media = Path(m.group(1)) if m else None
    if not media or not media.exists():
        sys.exit(f"media file missing: {media}")
    text = text.replace(m.group(0), f"<mediaFile>{media.name}</mediaFile>")
    # files inside the show folder (shaders, pictures) become show-relative, or they only load on this PC
    for root in {str(show).rstrip("\\/"), show.as_posix().rstrip("/")}:
        text = re.sub(re.escape(root) + r"[\\/]([^,<\"&|]+)", lambda m: m.group(1).replace("\\", "/"), text, flags=re.I)
    out = Path(a.out) if a.out else show / "packages" / f"{a.name}.xsqz"
    out.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        z.write(show / "xlights_rgbeffects.xml", "xlights_rgbeffects.xml")
        if a.no_media:  # a package for other people: no controller addresses, ports, PC name or descriptions
            net = (show / "xlights_networks.xml").read_text(encoding="utf-8")
            net = re.sub(r'\b(computer|IP|ComPort|FPPProxy|Description)="[^"]*"', r'\1=""', net)
            z.writestr("xlights_networks.xml", net)
        else:
            z.write(show / "xlights_networks.xml", "xlights_networks.xml")
        z.writestr(xsq.name, text)
        if not a.no_media:
            z.write(media, media.name)
        # pictures the effects use (lyric_images.py), at the same show-relative path, or they render solid red
        for rel in sorted(set(re.findall(r"E_TEXTCTRL_Pictures_Filename=([^,<]+)", text))):
            if not Path(rel).is_absolute() and (show / rel).exists():
                z.write(show / rel, rel)
        # a music video on a matrix is the artist's media: only in review builds; our own story renders (.mov) always
        for rel in sorted(set(re.findall(r"E_FILEPICKERCTRL_Video_Filename=([^,<]+)", text))):
            if a.no_media and not rel.lower().endswith(".mov"):
                continue
            if not Path(rel).is_absolute() and (show / rel).exists():
                z.write(show / rel, rel)
        # drawn faces: the sequence carries the face definition; its images are usually embedded too (SequenceMedia
        # <Image><Data>), but pack the show-relative files (Faces/<Name>/*.png) when they exist
        # embedded (path="...") or only named in the sequence's own <faceInfo Mouth-AI-EyesOpen="Faces/..."> definitions
        for rel in sorted({f.replace("\\", "/") for f in re.findall(r'="(Faces[\\/][^"]+)"', text)}):
            if (show / rel).exists():
                z.write(show / rel, rel)
            elif f'path="{rel}"' not in text:
                print(f"warning: face picture missing, not packed: {rel}")
        # shaders are stored with an absolute path (F:/ShowFolderAI/Shaders/X.fs): pack them at the show-relative path,
        # where xLights' FixFile finds them on another machine (the same layout xLights' own Package Sequence uses)
        packed = set()
        # only shaders an effect really uses: replaced ones stay behind in <EffectDB>
        db = re.findall(r"<Effect(?: [^>]*)?(?:/>|>([^<]*)</Effect>)", (re.search(r"<EffectDB>.*?</EffectDB>", text, re.S) or [""])[0])
        refs = {int(n) for n in re.findall(r'<Effect [^>]*\bref="(\d+)"', text)}
        used = "\n".join(s for k, s in enumerate(db) if k in refs)
        for p in sorted(set(re.findall(r"E_0FILEPICKERCTRL_IFS=([^,<\n]+)", used))):
            f = Path(p) if Path(p).is_absolute() else show / p
            try:
                rel = f.resolve().relative_to(show.resolve()).as_posix()
            except ValueError:
                rel = f"Shaders/{f.name}"   # outside the show folder: put it where the show's own shaders live
            if rel in packed:   # Shaders/X.fs and Shaders\\X.fs are the same file
                continue
            if f.exists():
                packed.add(rel)
                z.write(f, rel)
            else:
                print(f"warning: shader file missing, not packed: {p}")
    print(f"wrote {out} ({out.stat().st_size} bytes)")


if __name__ == "__main__":
    main()

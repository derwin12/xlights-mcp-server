"""Make a picture from a text prompt with Cloudflare Workers AI (free daily allowance).

    python scripts/ai_image.py "snowy village at night, painted" OUT.png
    python scripts/ai_image.py "..." OUT.png --size 1536x768 --seed 7
    python scripts/ai_image.py "..." OUT.png --model schnell          (square only, fewer neurons)
    python scripts/ai_image.py "..." OUT.png --fit 50x24              (also writes OUT_50x24.png, cropped to fill)
    python scripts/ai_image.py "..." OUT.png --model local            (on this computer, no limit, see comfy_local.py)

Needs CLOUDFLARE_ACCOUNT_ID and CLOUDFLARE_API_TOKEN as user environment variables. The prompt is sent to Cloudflare.
Set AI_IMAGE_MODEL=local to make the song art scripts use this computer too; then nothing is sent out.
"""
import argparse
import base64
import io
import os
import sys
from pathlib import Path

import requests
from PIL import Image, ImageOps

MODELS = {
    "klein": "@cf/black-forest-labs/flux-2-klein-4b",
    "schnell": "@cf/black-forest-labs/flux-1-schnell",
}


def setting(name):
    """Environment variable, or the saved Windows user value when this process started before it was set."""
    value = os.environ.get(name)
    if not value and sys.platform == "win32":
        import winreg
        try:
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment") as key:
                value = winreg.QueryValueEx(key, name)[0]
        except FileNotFoundError:
            pass
    if not value:
        sys.exit(f"{name} is not set")
    return value.strip()


def generate(prompt, model=None, size=(1024, 1024), seed=None):
    model = model or os.environ.get("AI_IMAGE_MODEL") or "klein"
    if model == "local":
        import comfy_local
        return comfy_local.generate(prompt, size, seed)
    url = f"https://api.cloudflare.com/client/v4/accounts/{setting('CLOUDFLARE_ACCOUNT_ID')}/ai/run/{MODELS[model]}"
    headers = {"Authorization": f"Bearer {setting('CLOUDFLARE_API_TOKEN')}"}
    fields = {"prompt": prompt}
    if seed is not None:
        fields["seed"] = seed
    if model == "schnell":
        reply = requests.post(url, headers=headers, json={**fields, "steps": 8}, timeout=180)
    else:  # FLUX.2 takes multipart form fields
        fields.update(width=size[0], height=size[1])
        reply = requests.post(url, headers=headers, files={k: (None, str(v)) for k, v in fields.items()}, timeout=180)
    if not reply.ok:
        sys.exit(f"Cloudflare error {reply.status_code}: {reply.text[:600]}")
    return Image.open(io.BytesIO(base64.b64decode(reply.json()["result"]["image"]))).convert("RGB")


def parse_size(text):
    width, height = text.lower().split("x")
    return int(width), int(height)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("prompt")
    ap.add_argument("out", type=Path)
    ap.add_argument("--model", choices=[*MODELS, "local"], help="default klein, or AI_IMAGE_MODEL")
    ap.add_argument("--size", type=parse_size, help="WxH, klein and local (default 1024x1024)")
    ap.add_argument("--seed", type=int)
    ap.add_argument("--fit", type=parse_size, help="also write a copy cropped and shrunk to WxH")
    args = ap.parse_args()
    args.model = args.model or os.environ.get("AI_IMAGE_MODEL") or "klein"
    if args.model == "schnell" and args.size:
        ap.error("--size needs --model klein; schnell is always square")

    image = generate(args.prompt, args.model, args.size or (1024, 1024), args.seed)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    image.save(args.out)
    print(args.out, image.size)
    if args.fit:
        small = args.out.with_name(f"{args.out.stem}_{args.fit[0]}x{args.fit[1]}.png")
        ImageOps.fit(image, args.fit, Image.LANCZOS).save(small)
        print(small, args.fit)


if __name__ == "__main__":
    main()

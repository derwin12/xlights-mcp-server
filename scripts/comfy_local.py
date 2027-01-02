"""Make pictures on this computer with ComfyUI and FLUX.2 klein 4B: no daily limit, nothing is sent out.

    python scripts/comfy_local.py start | stop | status
    python scripts/ai_image.py "..." OUT.png --model local      (starts ComfyUI by itself, hidden)

Folder: COMFYUI_LOCAL (default F:/ComfyUI-local) holds `app` (the portable ComfyUI, the cu126 build for GTX 10 cards: do not let an
update swap its torch) and `models`. It keeps about 10 GB of memory while it runs: `stop` it before xLights work.
"""
import io
import os
import subprocess
import sys
import threading
import time
from pathlib import Path

import requests
from PIL import Image

HOME = Path(os.environ.get("COMFYUI_LOCAL", "F:/ComfyUI-local"))
PORT = 8189
URL = f"http://127.0.0.1:{PORT}"
LOG, PID, PATHS = HOME / "server.log", HOME / "server.pid", HOME / "model_paths.yaml"
LOCK = threading.Lock()                                              # the art scripts ask from several threads


def alive():
    try:
        return requests.get(f"{URL}/system_stats", timeout=3).ok
    except requests.RequestException:
        return False


def start(wait=180):
    with LOCK:
        if alive():
            return
        app = next((HOME / "app").glob("*/ComfyUI/main.py"), None)
        if app is None:
            sys.exit(f"No ComfyUI in {HOME / 'app'}")
        PATHS.write_text(f"local:\n  base_path: {(HOME / 'models').as_posix()}\n  diffusion_models: diffusion_models\n"
                         "  text_encoders: text_encoders\n  vae: vae\n", encoding="utf-8")
        command = [str(app.parents[1] / "python_embeded/python.exe"), "-s", str(app), "--listen", "127.0.0.1", "--port", str(PORT),
                   "--disable-auto-launch", "--disable-all-custom-nodes", "--disable-api-nodes", "--extra-model-paths-config", str(PATHS)]
        flags = subprocess.CREATE_NO_WINDOW | subprocess.CREATE_NEW_PROCESS_GROUP if sys.platform == "win32" else 0
        with LOG.open("w", encoding="utf-8") as log:
            server = subprocess.Popen(command, cwd=app.parents[1], stdin=subprocess.DEVNULL, stdout=log, stderr=log, creationflags=flags)
        PID.write_text(str(server.pid))
        end = time.time() + wait
        while not alive():
            if server.poll() is not None or time.time() > end:
                sys.exit(f"ComfyUI did not start, see {LOG}")
            time.sleep(1)


def stop():
    if alive() and PID.exists():
        subprocess.run(["taskkill", "/PID", PID.read_text().strip(), "/T", "/F"], capture_output=True)
    PID.unlink(missing_ok=True)


def workflow(prompt, width, height, seed):
    def node(kind, **inputs):
        return {"class_type": kind, "inputs": inputs}
    return {
        "unet": node("UNETLoader", unet_name="flux-2-klein-4b-fp8.safetensors", weight_dtype="default"),
        "clip": node("CLIPLoader", clip_name="qwen_3_4b.safetensors", type="flux2", device="default"),
        "vae": node("VAELoader", vae_name="flux2-vae.safetensors"),
        "text": node("CLIPTextEncode", clip=["clip", 0], text=prompt),
        "zero": node("ConditioningZeroOut", conditioning=["text", 0]),
        "guide": node("CFGGuider", model=["unet", 0], positive=["text", 0], negative=["zero", 0], cfg=1),
        "noise": node("RandomNoise", noise_seed=seed),
        "sampler": node("KSamplerSelect", sampler_name="euler"),
        "steps": node("Flux2Scheduler", steps=4, width=width, height=height),
        "empty": node("EmptyFlux2LatentImage", width=width, height=height, batch_size=1),
        "draw": node("SamplerCustomAdvanced", noise=["noise", 0], guider=["guide", 0], sampler=["sampler", 0], sigmas=["steps", 0],
                     latent_image=["empty", 0]),
        "decode": node("VAEDecode", samples=["draw", 0], vae=["vae", 0]),
        "save": node("PreviewImage", images=["decode", 0]),
    }


def generate(prompt, size=(1024, 1024), seed=None, wait=3600):
    """A PIL picture. Sides are rounded down to a multiple of 16, as the model needs."""
    start()
    width, height = (max(16, s // 16 * 16) for s in size)
    seed = int.from_bytes(os.urandom(6), "big") if seed is None else seed
    reply = requests.post(f"{URL}/prompt", json={"prompt": workflow(prompt, width, height, seed)}, timeout=60)
    if not reply.ok:
        sys.exit(f"ComfyUI error {reply.status_code}: {reply.text[:900]}")
    job, end = reply.json()["prompt_id"], time.time() + wait
    while time.time() < end:
        try:
            done = requests.get(f"{URL}/history/{job}", timeout=60).json().get(job)
        except requests.RequestException:
            if not alive():
                sys.exit(f"ComfyUI stopped, see {LOG}")
            continue
        if done:
            if done["status"]["status_str"] != "success":
                sys.exit(f"ComfyUI could not make the picture, see {LOG}")
            picture = requests.get(f"{URL}/api/view", params=done["outputs"]["save"]["images"][0], timeout=60)
            picture.raise_for_status()
            return Image.open(io.BytesIO(picture.content)).convert("RGB")
        time.sleep(1)
    sys.exit("ComfyUI took too long")


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) == 2 else ""
    if what not in ("start", "stop", "status"):
        sys.exit(__doc__)
    if what != "status":
        globals()[what]()
    print("running" if alive() else "not running")

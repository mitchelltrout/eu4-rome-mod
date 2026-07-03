#!/usr/bin/env python3
"""
gen-flags-comfyui.py - generate candidate gold Roman aquila emblems via ComfyUI.

Prereq: download an SD 1.5 checkpoint (recommended dreamshaper_8.safetensors) into
ComfyUI/models/checkpoints/, then set CKPT below. ComfyUI must be running and idle.

Runs a standard SD 1.5 text2img graph for N seeds and saves the results to
art/candidates/. Review them, pick the cleanest symmetric eagle on black, and copy
it to art/aquila_emblem.png (that single asset is committed; build-flags.sh uses it).
"""
import json, time, uuid, urllib.request, urllib.parse, os, sys

# ---- config (TUNABLE) -------------------------------------------------------
SERVER   = "127.0.0.1:8188"
CKPT     = "dreamshaper_8.safetensors"   # set to the checkpoint you downloaded
WIDTH    = 512
HEIGHT   = 512
STEPS    = 28
CFG      = 7.0
SAMPLER  = "dpmpp_2m"
SCHED    = "karras"
N        = 6                              # number of candidate seeds
SEED0    = 1000
PREFIX   = "two_romes_aquila"

POS = ("a single golden Roman legionary eagle, the aquila, wings spread wide and "
       "symmetrical, facing forward, head turned in profile, perched on a laurel "
       "branch, polished gold metallic heraldic emblem, coat of arms, centered, "
       "isolated on a solid pure black background, clean sharp edges, ornate "
       "insignia, high contrast, no text, no letters")
NEG = ("text, letters, words, watermark, signature, photograph, realistic scene, "
       "landscape, sky, people, blurry, low contrast, multiple eagles, "
       "asymmetrical, cropped, frame, jpeg artifacts")

OUT_DIR = os.path.join(os.path.dirname(__file__), "..", "art", "candidates")
# ----------------------------------------------------------------------------

def api(path, data=None):
    url = f"http://{SERVER}{path}"
    if data is not None:
        req = urllib.request.Request(url, data=json.dumps(data).encode(),
                                     headers={"Content-Type": "application/json"})
    else:
        req = urllib.request.Request(url)
    with urllib.request.urlopen(req, timeout=600) as r:
        return json.load(r)

def workflow(seed):
    return {
        "3": {"class_type": "KSampler", "inputs": {
            "seed": seed, "steps": STEPS, "cfg": CFG, "sampler_name": SAMPLER,
            "scheduler": SCHED, "denoise": 1.0,
            "model": ["4", 0], "positive": ["6", 0], "negative": ["7", 0],
            "latent_image": ["5", 0]}},
        "4": {"class_type": "CheckpointLoaderSimple", "inputs": {"ckpt_name": CKPT}},
        "5": {"class_type": "EmptyLatentImage",
              "inputs": {"width": WIDTH, "height": HEIGHT, "batch_size": 1}},
        "6": {"class_type": "CLIPTextEncode", "inputs": {"clip": ["4", 1], "text": POS}},
        "7": {"class_type": "CLIPTextEncode", "inputs": {"clip": ["4", 1], "text": NEG}},
        "8": {"class_type": "VAEDecode", "inputs": {"samples": ["3", 0], "vae": ["4", 2]}},
        "9": {"class_type": "SaveImage",
              "inputs": {"filename_prefix": PREFIX, "images": ["8", 0]}},
    }

def preflight():
    try:
        oi = api("/object_info")
    except Exception as e:
        sys.exit(f"ComfyUI not reachable at {SERVER}: {e}")
    ckpts = oi["CheckpointLoaderSimple"]["input"]["required"]["ckpt_name"][0]
    if CKPT not in ckpts:
        sys.exit(f"Checkpoint {CKPT!r} not found. Available: {ckpts}\n"
                 f"Download it into ComfyUI/models/checkpoints/ and set CKPT.")

def fetch_images(prompt_id):
    hist = api(f"/history/{prompt_id}")[prompt_id]
    imgs = []
    for node in hist.get("outputs", {}).values():
        for im in node.get("images", []):
            q = urllib.parse.urlencode(im)
            with urllib.request.urlopen(f"http://{SERVER}/view?{q}", timeout=120) as r:
                imgs.append((im["filename"], r.read()))
    return imgs

def main():
    preflight()
    os.makedirs(OUT_DIR, exist_ok=True)
    client_id = str(uuid.uuid4())
    print(f"Generating {N} candidates with {CKPT} at {WIDTH}x{HEIGHT} "
          f"({STEPS} steps, cfg {CFG}, {SAMPLER}/{SCHED})")
    for i in range(N):
        seed = SEED0 + i
        pid = api("/prompt", {"prompt": workflow(seed), "client_id": client_id})["prompt_id"]
        print(f"  seed {seed}: queued {pid} ...", end="", flush=True)
        # poll history until this prompt is done
        while True:
            time.sleep(2)
            h = api(f"/history/{pid}")
            if pid in h and h[pid].get("outputs"):
                break
        for fn, data in fetch_images(pid):
            dest = os.path.join(OUT_DIR, f"seed{seed}_{fn}")
            with open(dest, "wb") as fh:
                fh.write(data)
            print(f" saved {os.path.relpath(dest)}")
    print("\nReview art/candidates/, then:  cp art/candidates/<best>.png art/aquila_emblem.png")

if __name__ == "__main__":
    main()

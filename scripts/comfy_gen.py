#!/usr/bin/env python3
"""Generate an image via a locally running ComfyUI (http://127.0.0.1:8188).

Builds a plain SD txt2img workflow in ComfyUI API format, queues it, polls
history until done, then downloads the result over /view (no guessing at
ComfyUI's output directory).

Usage:
  comfy_gen.py --prompt "..." [--negative "..."] [--width 512] [--height 512]
               [--steps 28] [--cfg 7.0] [--seed N] [--batch 1]
               [--model dreamshaper_8.safetensors] --out /path/base.png

With --batch N the files land at base_0.png .. base_N-1.png; with a single
image the file lands exactly at --out.
"""
import argparse
import json
import sys
import time
import urllib.parse
import urllib.request
import uuid

HOST = "http://127.0.0.1:8188"


def api(path, payload=None):
    req = urllib.request.Request(HOST + path)
    if payload is not None:
        req.add_header("Content-Type", "application/json")
        req.data = json.dumps(payload).encode()
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read())


def build_workflow(a):
    wf = {
        "4": {"class_type": "CheckpointLoaderSimple",
              "inputs": {"ckpt_name": a.model}},
        "5": {"class_type": "EmptyLatentImage",
              "inputs": {"width": a.width, "height": a.height,
                         "batch_size": a.batch}},
        "6": {"class_type": "CLIPTextEncode",
              "inputs": {"clip": ["4", 1], "text": a.prompt}},
        "7": {"class_type": "CLIPTextEncode",
              "inputs": {"clip": ["4", 1], "text": a.negative}},
        "3": {"class_type": "KSampler",
              "inputs": {"model": ["4", 0], "positive": ["6", 0],
                         "negative": ["7", 0], "latent_image": ["5", 0],
                         "seed": a.seed, "steps": a.steps, "cfg": a.cfg,
                         "sampler_name": "dpmpp_2m", "scheduler": "karras",
                         "denoise": 1.0}},
        "8": {"class_type": "VAEDecode",
              "inputs": {"samples": ["3", 0], "vae": ["4", 2]}},
        "9": {"class_type": "SaveImage",
              "inputs": {"images": ["8", 0],
                         "filename_prefix": "two_romes_gen"}},
    }
    if a.hires > 1.0:
        # hires-fix: latent-upscale the first pass, re-sample at low denoise
        wf["10"] = {"class_type": "LatentUpscaleBy",
                    "inputs": {"samples": ["3", 0], "upscale_method": "nearest-exact",
                               "scale_by": a.hires}}
        wf["11"] = {"class_type": "KSampler",
                    "inputs": {"model": ["4", 0], "positive": ["6", 0],
                               "negative": ["7", 0], "latent_image": ["10", 0],
                               "seed": a.seed, "steps": max(12, a.steps // 2),
                               "cfg": a.cfg, "sampler_name": "dpmpp_2m",
                               "scheduler": "karras",
                               "denoise": a.hires_denoise}}
        wf["8"]["inputs"]["samples"] = ["11", 0]
    return wf


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--prompt", required=True)
    p.add_argument("--negative", default="text, watermark, signature, frame, "
                   "border, photo, photograph, modern, lowres, blurry, "
                   "deformed, jpeg artifacts")
    p.add_argument("--width", type=int, default=512)
    p.add_argument("--height", type=int, default=512)
    p.add_argument("--steps", type=int, default=28)
    p.add_argument("--cfg", type=float, default=7.0)
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--batch", type=int, default=1)
    p.add_argument("--model", default="dreamshaper_8.safetensors")
    p.add_argument("--hires", type=float, default=1.0,
                   help="latent upscale factor for a second sampling pass")
    p.add_argument("--hires-denoise", type=float, default=0.45)
    p.add_argument("--out", required=True)
    p.add_argument("--timeout", type=int, default=600,
                   help="seconds to wait for the render")
    a = p.parse_args()
    if a.seed == 0:
        a.seed = int(time.time()) % 2**31

    r = api("/prompt", {"prompt": build_workflow(a),
                        "client_id": uuid.uuid4().hex})
    pid = r["prompt_id"]
    print(f"queued {pid} (seed={a.seed})", flush=True)

    deadline = time.time() + a.timeout
    images = None
    while time.time() < deadline:
        hist = api(f"/history/{pid}")
        if pid in hist:
            status = hist[pid].get("status", {})
            if status.get("status_str") == "error":
                sys.exit(f"ComfyUI error: {json.dumps(status)[:2000]}")
            outputs = hist[pid].get("outputs", {})
            if "9" in outputs and outputs["9"].get("images"):
                images = outputs["9"]["images"]
                break
        time.sleep(3)
    if images is None:
        sys.exit("timed out waiting for render")

    for i, im in enumerate(images):
        q = urllib.parse.urlencode({"filename": im["filename"],
                                    "subfolder": im.get("subfolder", ""),
                                    "type": im.get("type", "output")})
        dest = a.out if len(images) == 1 else \
            a.out.rsplit(".", 1)[0] + f"_{i}." + a.out.rsplit(".", 1)[1]
        with urllib.request.urlopen(f"{HOST}/view?{q}", timeout=60) as r, \
                open(dest, "wb") as f:
            f.write(r.read())
        print(dest, flush=True)


if __name__ == "__main__":
    main()

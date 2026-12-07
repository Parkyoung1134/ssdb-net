from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import numpy as np
import pandas as pd
import torch

from scripts import run_suformer_kci_baselines as baseline
from scripts.finalize_p0 import load_model
from scripts.run_mddnet import xids
from scformer_lab.models.mddnet import interpolate_input

OUT = ROOT / "results/p0_analysis"
CACHE = OUT / "cache"
MODELS = ("Bicubic", "EDSR", "RCAN", "SwinIR", "HAT", "PFT", "SSPSR", "ESSAformer", "MSDformer", "Ours")
KEY = {"EDSR": "edsr", "RCAN": "rcan", "SwinIR": "swinir", "HAT": "hat", "PFT": "pft",
       "SSPSR": "sspsr", "ESSAformer": "essaformer", "MSDformer": "msdformer", "Ours": "P0"}
REFERENCE = pd.read_csv(ROOT / "results/suformer_kci/basicsr_priority_20261021/evaluations/edsr_fe1a39c79a72/per_patch_metrics.csv")


def gpu_gate(initial_xids=None):
    import subprocess
    query = subprocess.run(["nvidia-smi", "--query-gpu=clocks.sm,persistence_mode", "--format=csv,noheader,nounits"],
                           capture_output=True, text=True, check=True)
    clock, persistence = [entry.strip() for entry in query.stdout.strip().split(",")]
    if int(clock) != 1410 or persistence != "Enabled" or not torch.cuda.is_available():
        raise RuntimeError("GPU clock/persistence mismatch: " + query.stdout)
    if initial_xids is not None and xids() - initial_xids:
        raise RuntimeError("New Xid during P0 analysis")


def sha(path):
    with Path(path).open("rb") as file:
        return hashlib.file_digest(file, "sha256").hexdigest()


def dataset_cache():
    CACHE.mkdir(parents=True, exist_ok=True)
    metadata = CACHE / "patches.csv"
    lr_path, gt_path = CACHE / "lr.npy", CACHE / "gt.npy"
    if metadata.exists() and lr_path.exists() and gt_path.exists():
        return pd.read_csv(metadata)
    if any(path.exists() for path in (metadata, lr_path, gt_path)):
        raise RuntimeError("Partial dataset cache; inspect before retry")
    data = baseline.make_dataset("test", False)
    count = len(data)
    if count != 2357:
        raise RuntimeError(f"Expected 2357 test patches, got {count}")
    low = np.lib.format.open_memmap(CACHE / "lr.tmp.npy", mode="w+", dtype=np.float32, shape=(count, 4, 64, 64))
    high = np.lib.format.open_memmap(CACHE / "gt.tmp.npy", mode="w+", dtype=np.float32, shape=(count, 4, 256, 256))
    rows = []
    for index, item in enumerate(data):
        low[index] = item["lr"].numpy()
        high[index] = item["hr"].numpy()
        rows.append(dict(index=index, patch_id=item["roi_id"], group_id=item["group_key"], site=item["site"]))
        if (index + 1) % 500 == 0:
            print("data", index + 1, flush=True)
    patches = pd.DataFrame(rows)
    expected = REFERENCE[["patch_id", "group_id"]].reset_index(drop=True)
    if not patches[["patch_id", "group_id"]].equals(expected):
        raise RuntimeError("Dataset/official evaluation patch alignment mismatch")
    low.flush(); high.flush()
    del low, high
    os.replace(CACHE / "lr.tmp.npy", lr_path)
    os.replace(CACHE / "gt.tmp.npy", gt_path)
    patches.to_csv(metadata, index=False)
    return patches


def model_cache(label, initial_xids):
    dest = CACHE / f"{label}.npy"
    provenance = CACHE / f"{label}.json"
    if dest.exists() and provenance.exists():
        print(label, "cached", flush=True)
        return
    if dest.exists() and not provenance.exists():
        raise RuntimeError(f"Unverified completed cache for {label}; inspect before retry")
    if provenance.exists() and not dest.exists():
        raise RuntimeError(f"Incomplete cache for {label}")
    low = np.load(CACHE / "lr.npy", mmap_mode="r")
    shape = (len(low), 4, 256, 256)
    temp = CACHE / f"{label}.tmp.npy"
    if temp.exists():
        temp.unlink()
    output = np.lib.format.open_memmap(temp, mode="w+", dtype=np.float32, shape=shape)
    model = None if label == "Bicubic" else load_model(KEY[label])
    checkpoint = (ROOT / "results/mddnet_m_ablation/runs/M1_192/best.pt" if label == "Ours" else
                  ROOT / "results/suformer_kci/basicsr_priority_20261021/runs" / KEY[label] / "best.pt") if model is not None else None
    started = time.time()
    torch.set_num_threads(4)
    with torch.inference_mode():
        for index in range(len(low)):
            if index % 100 == 0:
                gpu_gate(initial_xids)
            x = torch.from_numpy(np.array(low[index], copy=True)).unsqueeze(0).cuda()
            y = interpolate_input(x) if model is None else baseline.forward_model(model, x)
            output[index] = y.clamp(0, 1).cpu().numpy()[0].astype(np.float32, copy=False)
            if (index + 1) % 250 == 0:
                print(label, index + 1, "/", len(low), "sec", round(time.time() - started, 1), flush=True)
    gpu_gate(initial_xids)
    output.flush()
    del output, model, low
    torch.cuda.empty_cache()
    os.replace(temp, dest)
    provenance.write_text(json.dumps(dict(model=label, shape=shape, dtype="float32", reflectance_range=[0, 1],
                                          checkpoint=str(checkpoint) if checkpoint else None,
                                          checkpoint_sha256=sha(checkpoint) if checkpoint else None,
                                          selection="val100 PSNR best" if checkpoint else "bicubic interpolation",
                                          elapsed_sec=time.time() - started), indent=2))


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    initial_xids = xids()
    gpu_gate(initial_xids)
    patches = dataset_cache()
    print("dataset", len(patches), "patches", patches.group_id.nunique(), "groups", flush=True)
    for model in MODELS:
        model_cache(model, initial_xids)
    print("ALL_CACHE_COMPLETE", flush=True)


if __name__ == "__main__":
    main()

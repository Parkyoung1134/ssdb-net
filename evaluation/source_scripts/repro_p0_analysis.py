from __future__ import annotations

import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import numpy as np
import pandas as pd
import torch

from scripts import run_suformer_kci_baselines as baseline
from scripts.cache_p0_analysis import OUT, CACHE, MODELS, KEY

METRICS = ("psnr", "ssim", "sam_deg", "ergas", "ndvi_mae", "ndwi_mae")
BASE = ROOT / "results/suformer_kci/basicsr_priority_20261021"


def reference_frame(label):
    if label == "Bicubic":
        source = pd.read_csv(ROOT / "results/suformer_kci/full_test/per_patch_metrics.csv")
        return source[source.model == "bicubic"].reset_index(drop=True)
    if label == "Ours":
        root, key = ROOT / "results/mddnet_m_ablation", "M1_192"
    else:
        root, key = BASE, KEY[label]
    found = list((root / "evaluations").glob(f"{key}_*/per_patch_metrics.csv"))
    if len(found) != 1:
        raise RuntimeError(f"Missing unique reference evaluation: {label}")
    return pd.read_csv(found[0])


def calculate(label, metadata, gt):
    destination = OUT / "per_patch" / f"{label}.csv"
    if destination.exists():
        return pd.read_csv(destination)
    pred = np.load(CACHE / f"{label}.npy", mmap_mode="r")
    if pred.shape != gt.shape or pred.dtype != np.float32:
        raise RuntimeError(f"Cache shape/dtype mismatch: {label}")
    records = []
    for index in range(len(pred)):
        prediction = torch.from_numpy(np.array(pred[index], copy=True)).unsqueeze(0)
        target = torch.from_numpy(np.array(gt[index], copy=True)).unsqueeze(0)
        values = baseline.metric_dict(prediction, target)
        records.append(dict(model=label, patch_id=metadata.iloc[index].patch_id,
                            group_id=metadata.iloc[index].group_id,
                            **{metric: values[metric] for metric in METRICS}))
        if (index + 1) % 250 == 0:
            print(label, "repro", index + 1, flush=True)
    frame = pd.DataFrame(records)
    destination.parent.mkdir(parents=True, exist_ok=True)
    frame.to_csv(destination, index=False)
    return frame


def main():
    torch.set_num_threads(4)
    metadata = pd.read_csv(CACHE / "patches.csv")
    gt = np.load(CACHE / "gt.npy", mmap_mode="r")
    status = []
    for label in MODELS:
        if not (CACHE / f"{label}.npy").exists():
            raise RuntimeError("Missing model output cache: " + label)
        frame = calculate(label, metadata, gt)
        reference = reference_frame(label)
        if len(frame) != len(reference) or not frame[["patch_id", "group_id"]].equals(reference[["patch_id", "group_id"]]):
            raise RuntimeError("Reference patch alignment mismatch: " + label)
        for metric in METRICS:
            actual, expected = float(frame[metric].mean()), float(reference[metric].mean())
            absolute = abs(actual - expected)
            relative = absolute / max(abs(expected), 1e-12)
            tolerance = 1e-3 if metric == "psnr" else 1e-4
            passed = absolute < tolerance if metric in ("psnr", "sam_deg") else relative < tolerance
            status.append(dict(model=label, metric=metric, cached_value=actual, table3_value=expected,
                               absolute_diff=absolute, relative_diff=relative,
                               tolerance=tolerance, criterion="absolute" if metric in ("psnr", "sam_deg") else "relative",
                               passed=passed))
        pd.DataFrame(status).to_csv(OUT / "repro_check.csv", index=False)
        if not all(row["passed"] for row in status if row["model"] == label):
            (OUT / "REPRO_FAILURE.md").write_text("# 재현 게이트 실패\n\n" + pd.DataFrame(status).to_markdown(index=False) + "\n")
            raise RuntimeError("Reproduction gate failed: " + label)
        print(label, "REPRO_PASS", flush=True)
    (OUT / "repro_status.json").write_text(json.dumps(dict(passed=True, models=list(MODELS), patches=len(metadata)), indent=2))


if __name__ == "__main__":
    main()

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
from scripts.cache_p0_analysis import OUT, MODELS, KEY, gpu_gate
from scripts.finalize_p0 import load_model
from scripts.run_mddnet import xids

BASE = ROOT / "results/suformer_kci/basicsr_priority_20261021"


def measure(model, sample):
    durations = []
    with torch.inference_mode():
        for _ in range(20):
            baseline.forward_model(model, sample)
        torch.cuda.synchronize()
        for _ in range(100):
            torch.cuda.synchronize()
            start = torch.cuda.Event(enable_timing=True)
            end = torch.cuda.Event(enable_timing=True)
            start.record()
            baseline.forward_model(model, sample)
            end.record()
            torch.cuda.synchronize()
            durations.append(start.elapsed_time(end))
    return dict(median=float(np.median(durations)), mean=float(np.mean(durations)))


def main():
    if not json.loads((OUT / "repro_status.json").read_text())["passed"]:
        raise RuntimeError("Reproduction gate incomplete")
    torch.set_num_threads(4)
    initial_xids = xids()
    gpu_gate(initial_xids)
    old_eff = pd.read_csv(BASE / "efficiency.csv").set_index("model")
    ours = json.loads((ROOT / "results/mddnet_m_ablation/profile_M1_192.json").read_text())
    order = [label for label in MODELS if label != "Bicubic"]
    np.random.default_rng(42).shuffle(order)
    (OUT / "latency_order.json").write_text(json.dumps(dict(seed=42, order=order, rounds=2), indent=2))
    sample = torch.rand(1, 4, 64, 64, device="cuda", dtype=torch.float32)
    measured = {}
    for round_index in (1, 2):
        for label in order:
            gpu_gate(initial_xids)
            model = load_model(KEY[label])
            result = measure(model, sample)
            gpu_gate(initial_xids)
            del model
            torch.cuda.empty_cache()
            measured.setdefault(label, {})[round_index] = result
            print(round_index, label, result, flush=True)
        interim = []
        for label in order:
            data = measured[label]
            interim.append(dict(model=label, median_ms_run1=data.get(1, {}).get("median"),
                                median_ms_run2=data.get(2, {}).get("median")))
        pd.DataFrame(interim).to_csv(OUT / "latency_progress.csv", index=False)
    rows = []
    for label in order:
        profile = ours if label == "Ours" else old_eff.loc[KEY[label]]
        first, second = measured[label][1], measured[label][2]
        rows.append(dict(model=label, params=int(profile["params"]),
                         gflops=2 * float(profile["macs"]) / 1e9,
                         median_ms_run1=first["median"], median_ms_run2=second["median"],
                         median_ms=(first["median"] + second["median"]) / 2,
                         mean_ms=(first["mean"] + second["mean"]) / 2,
                         median_gap_ms=abs(first["median"] - second["median"]),
                         excluded=False, gpu=torch.cuda.get_device_name(), sm_clock_mhz=1410,
                         batch_size=1, precision="FP32", warmup=20, iterations_per_round=100))
    pd.DataFrame(rows).to_csv(OUT / "latency.csv", index=False)
    gpu_gate(initial_xids)


if __name__ == "__main__":
    main()

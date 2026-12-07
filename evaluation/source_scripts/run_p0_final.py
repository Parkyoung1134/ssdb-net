from __future__ import annotations

import argparse
import fcntl
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import pandas as pd
import torch

from scripts import run_added_sr_comparisons as pipeline
from scripts.run_mddnet_m_ablation import SAM_WEIGHT, probe_decision
from scformer_lab.models.mddnet import MDDNet, interpolate_input

OUT = ROOT / "results/p0_final"
OLD = ROOT / "results/mddnet_m_ablation"
ORDER = ("A1", "A2", "A3")
SOURCES = ("scripts/run_p0_final.py", "scripts/run_added_sr_comparisons.py", "scripts/run_mddnet.py",
           "scripts/run_suformer_kci_baselines.py", "scformer_lab/models/mddnet.py",
           "scformer_lab/analysis/thop_profile.py", "scformer_lab/metrics/spectral_metrics.py")


def sha(path):
    with path.open("rb") as file:
        return hashlib.file_digest(file, "sha256").hexdigest()


def specs():
    return {name: dict(name=name, factory="scformer_lab.models.mddnet:MDDNet",
                       config=dict(variant=name, channels=192)) for name in ORDER}


def loss_weight(name):
    return 0. if name == "A2" else SAM_WEIGHT


def audit_p0():
    run = OLD / "runs/M1_192"
    history = pd.read_csv(run / "train_history.csv")
    saved = torch.load(run / "checkpoints/step_030000.pt", map_location="cpu", weights_only=False)
    if int(history.iloc[-1].step) != saved["step"] or saved["step"] != 30000:
        raise RuntimeError("P0 source run is incomplete")
    best = torch.load(run / "best.pt", map_location="cpu", weights_only=False)
    val = pd.read_csv(run / "val_history.csv")
    if best["step"] != 27000 or int(val.loc[val.psnr.idxmax()].step) != 27000:
        raise RuntimeError("P0 val100 best does not match step 27000")
    if best["model_spec"]["config"] != dict(variant="M1", channels=192):
        raise RuntimeError("Wrong P0 model")
    model = MDDNet("M1", 192)
    model.load_state_dict(best["params"], strict=True)
    digest = sha(run / "best.pt")
    evaluation = OLD / "evaluations" / ("M1_192_" + digest[:12]) / "per_patch_metrics.csv"
    provenance = json.loads(evaluation.with_name("provenance.json").read_text())
    if provenance["sha256"] != digest or provenance["step"] != 27000:
        raise RuntimeError("P0 checkpoint/evaluation provenance mismatch")
    pipeline.validate_test_records(pd.read_csv(evaluation))
    return dict(checkpoint=str(run / "best.pt"), checkpoint_sha256=digest,
                evaluation=str(evaluation), evaluation_sha256=sha(evaluation), best_step=27000,
                source_last_step=30000, n_patches=2357, n_groups=8)


def prepare():
    OUT.mkdir(parents=True, exist_ok=True)
    specification = specs()
    if (OUT / "model_specifications.json").exists():
        if json.loads((OUT / "model_specifications.json").read_text()) != specification:
            raise RuntimeError("Model specifications changed")
        verify_sources()
        return
    pipeline.save_json(OUT / "p0_audit.json", audit_p0())
    pipeline.save_json(OUT / "model_specifications.json", specification)
    pipeline.save_json(OUT / "source_hashes.json", {name: sha(ROOT / name) for name in SOURCES})
    pipeline.save_json(OUT / "GPU_CLOCK_LOCK.json", json.loads((OLD / "GPU_CLOCK_LOCK.json").read_text()))


def verify_sources():
    for name, digest in json.loads((OUT / "source_hashes.json").read_text()).items():
        if sha(ROOT / name) != digest:
            raise RuntimeError("Frozen experiment source changed: " + name)


def profile(name):
    pipeline.baseline.set_seed(42)
    torch.set_num_threads(4)
    model = MDDNet(name, 192).cuda().eval()
    with torch.inference_mode():
        sample = torch.rand(1, 4, 64, 64, device="cuda")
        output = model(sample)
        error = float((output - interpolate_input(sample)).abs().max())
        shape = list(output.shape)
    if shape != [1, 4, 256, 256] or error >= 1e-5:
        raise RuntimeError(f"Shape/zero-init precheck failed: {shape}, {error}")
    del model, sample, output
    torch.cuda.empty_cache()
    result = pipeline.profile_model(name)
    result.update(zero_init_max_error=error)
    return result


def refresh():
    failures = pipeline.failure_records()
    status, checks = [], []
    for name in ORDER:
        folder = OUT / "runs" / name
        history_path = folder / "train_history.csv"
        row = dict(model=name, status="FAILED" if name in failures else "PENDING", last_step=0,
                   checkpoint_step=0, completed=False, best_step=None, skipped_updates=None)
        if history_path.exists():
            history = pd.read_csv(history_path)
            row["last_step"] = int(history.iloc[-1].step)
            row["skipped_updates"] = int(history.nonfinite_grad.sum())
            checkpoint = folder / "checkpoints/step_030000.pt"
            if checkpoint.exists():
                saved = torch.load(checkpoint, map_location="cpu", weights_only=False)
                row["checkpoint_step"] = int(saved["step"])
                row["completed"] = row["last_step"] == row["checkpoint_step"] == 30000
            if (folder / "best.pt").exists():
                row["best_step"] = int(torch.load(folder / "best.pt", map_location="cpu", weights_only=False)["step"])
            evaluated = bool(list((OUT / "evaluations").glob(f"{name}_*/per_patch_metrics.csv")))
            if name not in failures:
                row["status"] = "EVALUATED" if evaluated and row["completed"] else "TRAINING_COMPLETE" if row["completed"] else "INCOMPLETE"
        status.append(row)
        check = dict(model=name, shape=None, params=None, macs=None, zero_init_max_error=None,
                     passed=None, failure=failures.get(name, {}).get("error"))
        profile_path = OUT / f"profile_{name}.json"
        if profile_path.exists():
            values = json.loads(profile_path.read_text())
            check.update(shape=json.dumps(values["shape"]), params=values["params"], macs=values["macs"],
                         zero_init_max_error=values["zero_init_max_error"])
        precheck = OUT / f"precheck_{name}.json"
        if precheck.exists():
            check.update(json.loads(precheck.read_text()))
        if name in failures:
            check["passed"] = False
        checks.append(check)
    pd.DataFrame(checks).to_csv(OUT / "precheck.csv", index=False)
    pd.DataFrame(status).to_csv(OUT / "run_status.csv", index=False)


def configure(name=None):
    pipeline.OUT = OUT
    pipeline.ORDER = ORDER
    pipeline.RUNNER_PATH = Path(__file__).resolve()
    pipeline.PARAMETER_TOLERANCE = None
    pipeline.MICROBATCH_SIZE = 1
    pipeline.SAM_WEIGHT = loss_weight(name)
    pipeline.probe_decision = probe_decision
    pipeline.model_specification = lambda key: json.loads((OUT / "model_specifications.json").read_text())[key]
    pipeline.refresh_outputs = refresh


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--prepare-only", action="store_true")
    parser.add_argument("--worker", choices=ORDER)
    parser.add_argument("--mode", choices=("profile", "probe", "train"))
    parser.add_argument("--evaluate", type=Path)
    args = parser.parse_args()
    configure(args.worker)
    if args.worker:
        verify_sources()
        if args.mode == "profile":
            pipeline.save_json(OUT / f"profile_{args.worker}.json", profile(args.worker))
        elif args.mode in ("probe", "train"):
            pipeline.train(args.worker, probe=args.mode == "probe")
        else:
            parser.error("--worker requires --mode")
    elif args.evaluate:
        verify_sources()
        pipeline.gpu_gate()
        pipeline.evaluate_checkpoint(args.evaluate)
    else:
        with (OUT / "driver.lock").open("w") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
            prepare()
            if args.prepare_only:
                refresh()
                return
            try:
                pipeline.main()
            except Exception as error:
                pipeline.state("STOPPED", error=str(error))
                refresh()
                raise


if __name__ == "__main__":
    main()

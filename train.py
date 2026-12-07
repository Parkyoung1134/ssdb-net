"""Train SSDB-Net on the existing SEN2VENUS split."""

import argparse
import json
import random
import sys
from pathlib import Path

import numpy as np
import torch
from torch import nn
from torch.utils.data import DataLoader

from model import SSDBNet, sam_loss


ROOT = Path(__file__).resolve().parent
PROJECT = ROOT.parent
sys.path.insert(0, str(PROJECT))

from scformer_lab.datasets.sen2venus_dataset import SEN2VENUSDataset  # noqa: E402
from scformer_lab.metrics.spectral_metrics import compute_psnr  # noqa: E402


def dataset(split: str, training: bool) -> SEN2VENUSDataset:
    data = PROJECT / "data" / "sen2venus"
    return SEN2VENUSDataset(
        split=split,
        manifest_file=data / "manifest_v7_b2b3b4b8_x4.json",
        split_file=data / "splits_v7_b2b3b4b8_x4_seed42.json",
        scale=4,
        seed=42,
        bands=("B2", "B3", "B4", "B8"),
        lr_divisor=10000.0,
        hr_divisor=10000.0,
        clamp_min=0.0,
        clamp_max=1.0,
        synth_lr_downsample=2,
        synth_lr_sigma=1.0,
        training=training,
        patch_size=64 if training else None,
        augment=training,
    )


def validation_psnr(model: nn.Module, loader: DataLoader, device: torch.device) -> float:
    model.eval()
    scores = []
    with torch.inference_mode():
        for batch in loader:
            prediction = model(batch["lr"].to(device).float()).clamp(0, 1)
            scores.append(compute_psnr(prediction.cpu(), batch["hr"].float(), data_range=1.0))
    model.train()
    return float(np.mean(scores))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--steps", type=int, default=30000)
    parser.add_argument("--device", choices=("cpu", "cuda"))
    parser.add_argument("--output", type=Path, default=ROOT / "runs" / "train")
    parser.add_argument("--workers", type=int, default=4)
    args = parser.parse_args()
    if args.steps < 1 or args.steps > 30000:
        parser.error("steps must be between 1 and 30000")
    if args.output.exists() and any(args.output.iterdir()):
        parser.error(f"output directory is not empty: {args.output}")
    args.output.mkdir(parents=True, exist_ok=True)

    random.seed(42)
    np.random.seed(42)
    torch.manual_seed(42)
    torch.cuda.manual_seed_all(42)
    device = torch.device(args.device or ("cuda" if torch.cuda.is_available() else "cpu"))
    model = SSDBNet().to(device).train()
    train_loader = DataLoader(
        dataset("train", True), batch_size=8, shuffle=True, drop_last=True,
        num_workers=args.workers, pin_memory=device.type == "cuda",
    )
    val_loader = DataLoader(dataset("val100", False), batch_size=1, num_workers=0)
    optimizer = torch.optim.AdamW(model.parameters(), lr=2e-4, betas=(0.9, 0.999), weight_decay=0)
    scheduler = torch.optim.lr_scheduler.CosineAnnealingLR(optimizer, T_max=30000, eta_min=1e-6)
    scaler = torch.amp.GradScaler("cuda", enabled=device.type == "cuda")
    best = float("-inf")
    batches = iter(train_loader)

    for step in range(1, args.steps + 1):
        try:
            batch = next(batches)
        except StopIteration:
            batches = iter(train_loader)
            batch = next(batches)
        low = batch["lr"].to(device, non_blocking=True).float()
        target = batch["hr"].to(device, non_blocking=True).float()
        optimizer.zero_grad(set_to_none=True)
        loss_value = 0.0
        for offset in range(low.shape[0]):
            with torch.amp.autocast(device.type, enabled=device.type == "cuda"):
                prediction = model(low[offset:offset + 1])
                loss = nn.functional.l1_loss(prediction, target[offset:offset + 1])
                loss = loss + 0.03729560936303297 * sam_loss(
                    prediction, target[offset:offset + 1]
                )
            scaler.scale(loss / low.shape[0]).backward()
            loss_value += float(loss.detach()) / low.shape[0]
        scaler.step(optimizer)
        scaler.update()
        scheduler.step()

        if step % 100 == 0:
            print(f"step={step} loss={loss_value:.6f}", flush=True)
        if step % 1000 == 0:
            psnr = validation_psnr(model, val_loader, device)
            print(f"step={step} val_psnr={psnr:.4f}", flush=True)
            if psnr > best:
                best = psnr
                torch.save({"step": step, "params": model.state_dict(), "val_psnr": psnr},
                           args.output / "best.pt")
            (args.output / "progress.json").write_text(
                json.dumps({"step": step, "val_psnr": psnr, "best_psnr": best}, indent=2) + "\n"
            )


if __name__ == "__main__":
    main()

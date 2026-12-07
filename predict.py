"""Run the selected SSDB-Net checkpoint on a four-band NumPy array."""

import argparse
import hashlib
from pathlib import Path

import numpy as np
import torch

from model import SSDBNet


ROOT = Path(__file__).resolve().parent
CHECKPOINT = ROOT / "checkpoints" / "best.pt"
EXPECTED_SHA256 = "5a0aea703a40e44cc4fe0d2616395258252520b338f8288ac73866661467bcfe"


def load_model(device: torch.device) -> SSDBNet:
    with CHECKPOINT.open("rb") as checkpoint_file:
        digest = hashlib.file_digest(checkpoint_file, "sha256").hexdigest()
    if digest != EXPECTED_SHA256:
        raise ValueError("checkpoint hash does not match the selected SSDB-Net run")
    saved = torch.load(CHECKPOINT, map_location="cpu", weights_only=False)
    if saved["step"] != 27000:
        raise ValueError("expected the validation-selected step 27000 checkpoint")
    model = SSDBNet(channels=192)
    model.load_state_dict(saved["params"], strict=True)
    return model.to(device).eval()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("input", type=Path, help="NCHW or CHW float array, bands B2/B3/B4/B8")
    parser.add_argument("output", type=Path)
    parser.add_argument("--device", choices=("cpu", "cuda"))
    args = parser.parse_args()
    device = torch.device(args.device or ("cuda" if torch.cuda.is_available() else "cpu"))

    array = np.load(args.input)
    single = array.ndim == 3
    if single:
        array = array[None]
    if array.ndim != 4 or array.shape[1] != 4:
        raise ValueError("input shape must be (N, 4, H, W) or (4, H, W)")
    model = load_model(device)
    predictions = []
    with torch.inference_mode():
        for sample in array:
            tensor = torch.from_numpy(np.asarray(sample[None], dtype=np.float32)).to(device)
            predictions.append(model(tensor).cpu().numpy()[0])
    output = np.stack(predictions)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    np.save(args.output, output[0] if single else output)


if __name__ == "__main__":
    main()

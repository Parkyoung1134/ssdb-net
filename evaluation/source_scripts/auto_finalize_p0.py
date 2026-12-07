from __future__ import annotations

import json
from pathlib import Path
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "results/p0_final"


def main():
    status_file = OUT / "STATUS.json"
    while True:
        if status_file.exists():
            status = json.loads(status_file.read_text())
            stage = status.get("stage")
            if stage in ("FINISHED", "FINISHED_WITH_FAILURES"):
                break
            if stage == "STOPPED":
                raise RuntimeError("Training controller stopped: " + str(status.get("error")))
        time.sleep(15)
    with (OUT / "finalize.log").open("w") as log:
        result = subprocess.run([sys.executable, "-u", str(ROOT / "scripts/finalize_p0.py")],
                                cwd=ROOT, stdout=log, stderr=subprocess.STDOUT)
    if result.returncode:
        raise RuntimeError(f"Finalization failed; inspect {OUT / 'finalize.log'}")


if __name__ == "__main__":
    main()

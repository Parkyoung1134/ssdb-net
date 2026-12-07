from __future__ import annotations

import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "results/p0_analysis"
sys.path.insert(0, str(ROOT))

import pandas as pd


def table(filename):
    return pd.read_csv(OUT / filename).to_markdown(index=False)


def main():
    if not json.loads((OUT / "repro_status.json").read_text())["passed"]:
        raise RuntimeError("Reproduction gate incomplete")
    for name in ("fig_edge_sam", "fig_edge_sam_reduction", "fig_ndvi_bins", "fig_ndvi_density",
                 "fig_eff_sam", "fig_eff_psnr", "fig_forest", "fig_group_sam", "fig2a_v2", "fig2b_v2"):
        if not (OUT / (name + ".png")).exists() or not (OUT / (name + ".pdf")).exists():
            raise RuntimeError("Missing figure: " + name)
    group = json.loads((OUT / "group_summary.json").read_text())
    sections = [
        "# P0 Additional Analysis Report",
        "## 1. Reproduction check", table("repro_check.csv"),
        "## 2. Latency", table("latency.csv"),
        "## 3. Edge-strength quintiles", table("edge_bins.csv"), table("edge_bins_contrast.csv"),
        "## 4. Per-band accuracy", table("per_band.csv"), table("per_band_contrast.csv"),
        "## 5. GT NDVI bins", table("ndvi_bins.csv"), table("ndvi_bins_contrast.csv"), table("ndvi_density_stats.csv"),
        "## 6. Efficiency scatter data", table("efficiency_plot_data.csv"),
        "## 7. Forest plot data", table("forest_data.csv"),
        "## 8. Scene-group results", table("group_id_map.csv"), table("per_group.csv"),
        pd.DataFrame([group]).to_markdown(index=False),
        "## 9. Figure 2 revisions", table("fig2_patch_metrics.csv"),
        pd.DataFrame([dict(figure="fig2a_v2", source="fig2a", same_patch=True, title="Ours", gt_error_panels="blank", panel="(a)",
                           colorbars="beside Ours error maps; equal map height", colorbar_major_ticks=5,
                           bottom_values="PSNR (dB) / SAM (°); one line"),
                      dict(figure="fig2b_v2", source="fig2b", same_patch=True, title="Ours", gt_error_panels="blank", panel="(b)",
                           colorbars="beside Ours error maps; equal map height", colorbar_major_ticks=5,
                           bottom_values="PSNR (dB) / SAM (°); one line")]).to_markdown(index=False),
        "## 10. Execution anomalies",
        pd.DataFrame([dict(repro_gate="PASS", training="none", checkpoint_change="none", pft_latency_excluded=False,
                           gpu="NVIDIA GeForce RTX 3090", observed_sm_clock_mhz=1410,
                           verified_fixed_clock_range=False)]).to_markdown(index=False)]
    paper_summary = OUT / "PAPER_SUMMARY.md"
    if paper_summary.exists():
        paper_text = paper_summary.read_text().replace("# P0 논문용 그림·표 선별 및 근거\n", "", 1).strip()
        paper_text = re.sub(r"(?m)^## ", "### ", paper_text)
        sections.append("## 11. 논문용 그림·표 선별 및 근거\n\n" + paper_text)
    (OUT / "REPORT.md").write_text("\n\n".join(sections) + "\n")


if __name__ == "__main__":
    main()

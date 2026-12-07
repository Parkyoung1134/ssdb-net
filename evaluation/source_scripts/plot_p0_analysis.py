from __future__ import annotations

import json
from pathlib import Path
import shutil
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection
from matplotlib.colors import LogNorm
from matplotlib.patches import Rectangle
from matplotlib.ticker import AutoMinorLocator
from matplotlib.transforms import AffineDeltaTransform
import numpy as np
import pandas as pd
import torch

from scripts.cache_p0_analysis import OUT, CACHE
from scripts.compute_p0_analysis import EDGES, NDVI_LABELS, HEX_NX, HEX_NY
from scripts.finalize_p0 import crop_box, rgb
from scformer_lab.metrics.spectral_metrics import compute_sam, compute_ndvi

WIDTH = 17.5 / 2.54
PALETTE = {"Bicubic": "#777777", "EDSR": "#377eb8", "RCAN": "#2b8c4a", "SwinIR": "#8465a5",
           "HAT": "#c87932", "PFT": "#9b7b54", "SSPSR": "#5c9ca0", "ESSAformer": "#8d8b28",
           "MSDformer": "#32779c", "Ours": "#b2182b"}
PLT_MODELS = ("Bicubic", "EDSR", "RCAN", "SwinIR", "HAT", "Ours")


def configure():
    plt.rcParams.update({"font.size": 8, "axes.titlesize": 9, "axes.labelsize": 8,
                         "xtick.labelsize": 8, "ytick.labelsize": 8, "legend.fontsize": 8,
                         "pdf.fonttype": 42, "ps.fonttype": 42, "savefig.dpi": 300})
    (OUT / "palette.json").write_text(json.dumps(PALETTE, indent=2))


def save(fig, name):
    fig.savefig(OUT / f"{name}.png", dpi=300, bbox_inches="tight")
    fig.savefig(OUT / f"{name}.pdf", bbox_inches="tight")
    plt.close(fig)


def edge_plots():
    data = pd.read_csv(OUT / "edge_bins.csv")
    subset = data[data.model.isin(PLT_MODELS)].copy()
    subset.to_csv(OUT / "fig_edge_sam.csv", index=False)
    fig, ax = plt.subplots(figsize=(WIDTH, 3.1))
    for model in PLT_MODELS:
        part = subset.set_index("bin").loc[list(EDGES)].query("model == @model")
        ax.plot(EDGES, part.sam_deg, marker="o", linewidth=2.2 if model == "Ours" else 1.2,
                markersize=5 if model == "Ours" else 3.5, color=PALETTE[model], label=model)
    ax.set(xlabel="GT B8 edge strength quintile", ylabel="Mean pixel SAM (°)")
    ax.grid(alpha=.2)
    ax.legend(ncol=3, frameon=False, loc="upper left")
    fig.tight_layout()
    save(fig, "fig_edge_sam")
    bicubic = subset[subset.model == "Bicubic"].set_index("bin").sam_deg
    reduction = subset.copy()
    reduction["reduction_percent"] = [(bicubic[row.bin] - row.sam_deg) / bicubic[row.bin] * 100 for row in subset.itertuples()]
    reduction.to_csv(OUT / "fig_edge_sam_reduction.csv", index=False)
    fig, ax = plt.subplots(figsize=(WIDTH, 3.1))
    for model in PLT_MODELS:
        part = reduction[(reduction.model == model)].set_index("bin").loc[list(EDGES)]
        ax.plot(EDGES, part.reduction_percent, marker="o", linewidth=2.2 if model == "Ours" else 1.2,
                markersize=5 if model == "Ours" else 3.5, color=PALETTE[model], label=model)
    ax.set(xlabel="GT B8 edge strength quintile", ylabel="SAM reduction vs Bicubic (%)")
    ax.grid(alpha=.2)
    ax.legend(ncol=3, frameon=False, loc="upper left")
    fig.tight_layout()
    save(fig, "fig_edge_sam_reduction")


def ndvi_bars():
    data = pd.read_csv(OUT / "ndvi_bins.csv")
    models = ("Bicubic", "RCAN", "HAT", "Ours")
    part = data[data.model.isin(models)].copy()
    part.to_csv(OUT / "fig_ndvi_bins.csv", index=False)
    x = np.arange(5)
    fig, ax = plt.subplots(figsize=(WIDTH, 3.1))
    width = .2
    for j, model in enumerate(models):
        subset = part[part.model == model].set_index("bin").loc[list(NDVI_LABELS)]
        ax.bar(x + (j - 1.5) * width, subset.ndvi_mae, width=width, color=PALETTE[model], label=model)
    ax.set_xticks(x, ["<0", "0–0.2", "0.2–0.4", "0.4–0.6", "≥0.6"])
    ax.set(xlabel="GT NDVI bin", ylabel="Mean absolute NDVI error")
    ax.legend(ncol=4, frameon=False, loc="upper right")
    ax.grid(axis="y", alpha=.2)
    fig.tight_layout()
    save(fig, "fig_ndvi_bins")


def hex_offsets():
    nx, ny = HEX_NX, HEX_NY
    n1 = (nx + 1) * (ny + 1)
    x = np.concatenate((np.repeat(np.arange(nx + 1), ny + 1), np.repeat(np.arange(nx) + .5, ny)))
    y = np.concatenate((np.tile(np.arange(ny + 1), nx + 1), np.tile(np.arange(ny) + .5, nx)))
    xmin, xmax = -1 - 2e-9, 1 + 2e-9
    sx, sy = (xmax - xmin) / nx, 2 / ny
    offsets = np.column_stack((xmin + x * sx, -1 + y * sy))
    polygon = np.array([[.5, -.5], [.5, .5], [0, 1], [-.5, .5], [-.5, -.5], [0, -1]]) * [sx, sy / 3]
    return offsets, polygon


def ndvi_density():
    stats = pd.read_csv(OUT / "ndvi_density_stats.csv").set_index("model")
    models = ("Bicubic", "RCAN", "Ours")
    offsets, polygon = hex_offsets()
    maxima = [np.load(OUT / "aggregates" / f"{m}.npz")["hex_total"].max() for m in models]
    norm = LogNorm(vmin=1, vmax=max(maxima))
    rows = []
    fig, axes = plt.subplots(1, 3, figsize=(WIDTH, 2.7), sharex=True, sharey=True)
    for ax, model in zip(axes, models):
        counts = np.load(OUT / "aggregates" / f"{model}.npz")["hex_total"]
        use = counts > 0
        for index in np.flatnonzero(use):
            rows.append(dict(model=model, gt_ndvi=float(offsets[index, 0]), predicted_ndvi=float(offsets[index, 1]),
                             pixel_count=int(counts[index])))
        collection = PolyCollection([polygon], offsets=offsets[use], offset_transform=AffineDeltaTransform(ax.transData),
                                    edgecolors="none", cmap="viridis", norm=norm)
        collection.set_array(counts[use].astype(float))
        ax.add_collection(collection)
        ax.plot([-1, 1], [-1, 1], color="white", linewidth=.9, linestyle="--")
        ax.set(xlim=(-1, 1), ylim=(-1, 1), title=model, xlabel="GT NDVI")
        ax.text(.04, .96, f"MAE {stats.loc[model, 'mae']:.4f}\nR² {stats.loc[model, 'r2']:.3f}",
                transform=ax.transAxes, va="top", bbox=dict(facecolor="white", alpha=.8, edgecolor="none"))
    axes[0].set_ylabel("Predicted NDVI")
    fig.colorbar(collection, ax=axes, label="Pixel count (log)", fraction=.018, pad=.02)
    fig.subplots_adjust(left=.09, right=.88, bottom=.2, top=.84, wspace=.15)
    pd.DataFrame(rows).to_csv(OUT / "fig_ndvi_density.csv", index=False)
    save(fig, "fig_ndvi_density")


def efficiency_plots():
    latency = pd.read_csv(OUT / "latency.csv")
    official = pd.read_csv(ROOT / "results/suformer_kci/basicsr_priority_20261021/main_table.csv").set_index("model")
    ours = pd.read_csv(ROOT / "results/p0_final/ablation_table.csv").set_index("model").loc["P0"]
    rows = []
    for item in latency.itertuples():
        values = ours if item.model == "Ours" else official.loc[item.model.lower()]
        rows.append(dict(model=item.model, median_ms=item.median_ms, params=item.params, gflops=item.gflops,
                         sam_deg=values.sam_deg, psnr=values.psnr, excluded=False))
    data = pd.DataFrame(rows)
    data.to_csv(OUT / "efficiency_plot_data.csv", index=False)
    for metric, name, ylabel in (("sam_deg", "fig_eff_sam", "Mean patch SAM (°)"),
                                 ("psnr", "fig_eff_psnr", "Mean patch PSNR (dB)")):
        data.to_csv(OUT / (name + ".csv"), index=False)
        fig, ax = plt.subplots(figsize=(WIDTH, 3.2))
        for row in data.itertuples():
            size = 25 + row.params / 1e6 * 11
            ax.scatter(row.median_ms, getattr(row, metric), s=size, color=PALETTE[row.model],
                       edgecolor="black" if row.model == "Ours" else "white", linewidth=.7, zorder=3)
            offset = (-4, -12) if row.model == "MSDformer" else (-4, 5) if row.model == "ESSAformer" else (4, 4)
            ax.annotate(row.model, (row.median_ms, getattr(row, metric)), xytext=offset,
                        textcoords="offset points", ha="right" if row.model == "ESSAformer" else "left",
                        fontsize=8, weight="bold" if row.model == "Ours" else "normal")
        ax.set_xscale("log")
        ax.set(xlabel="Median latency (ms, log scale)", ylabel=ylabel)
        ax.grid(alpha=.2)
        fig.tight_layout()
        save(fig, name)


def forest():
    data = pd.read_csv(ROOT / "results/p0_final/comparison_contrasts.csv")
    comparisons = ("EDSR", "RCAN", "SwinIR", "HAT", "PFT", "SSPSR", "ESSAformer", "MSDformer")
    data["model"] = data.contrast.str.removeprefix("P0-")
    subset = data[data.model.isin(comparisons) & data.metric.isin(("psnr", "sam_deg"))].copy()
    subset["model"] = pd.Categorical(subset.model, categories=comparisons, ordered=True)
    subset = subset.sort_values(["metric", "model"])
    subset.to_csv(OUT / "forest_data.csv", index=False)
    subset.to_csv(OUT / "fig_forest.csv", index=False)
    fig, axes = plt.subplots(1, 2, figsize=(WIDTH, 3.5), sharey=True)
    for ax, (metric, title, threshold) in zip(axes, (("psnr", "(a) ΔPSNR (dB)", .048410),
                                               ("sam_deg", "(b) ΔSAM (°)", -.010906))):
        part = subset[subset.metric == metric].set_index("model").loc[list(comparisons)]
        y = np.arange(len(part))[::-1]
        for position, (model, row) in zip(y, part.iterrows()):
            ax.errorbar(row.delta, position, xerr=[[row.delta - row.ci_lo], [row.ci_hi - row.delta]],
                        fmt="o", color=PALETTE[model], ecolor="#555555", capsize=2)
        ax.axvline(0, color="black", linewidth=.8)
        ax.axvline(threshold, color="#888888", linewidth=.8, linestyle="--")
        lower = min(float(part.ci_lo.min()), 0., threshold)
        upper = max(float(part.ci_hi.max()), 0., threshold)
        span = upper - lower
        ax.set_xlim(lower - .05 * span, upper + .05 * span)
        ax.set(yticks=y, yticklabels=comparisons, title=title, xlabel="Ours − comparator")
        ax.grid(axis="x", alpha=.15)
    fig.tight_layout()
    save(fig, "fig_forest")


def groups():
    data = pd.read_csv(OUT / "per_group.csv")
    models = ("RCAN", "HAT", "SwinIR", "EDSR", "Ours")
    subset = data[data.model.isin(models)].copy()
    subset.to_csv(OUT / "fig_group_sam.csv", index=False)
    mapping = pd.read_csv(OUT / "group_id_map.csv")
    xlabels = mapping.short_id.tolist()
    fig, ax = plt.subplots(figsize=(WIDTH, 3.2))
    for model in models:
        part = subset[subset.model == model].set_index("short_id").loc[xlabels]
        ax.plot(xlabels, part.sam_deg, marker="o", linewidth=2.2 if model == "Ours" else 1.2,
                markersize=5 if model == "Ours" else 3.5, color=PALETTE[model], label=model)
    ax.set(xlabel="Scene group", ylabel="Mean patch SAM (°)")
    ax.tick_params(axis="x", rotation=45)
    ax.legend(ncol=3, frameon=False)
    ax.grid(alpha=.2)
    fig.tight_layout()
    save(fig, "fig_group_sam")


def figure2():
    source = ROOT / "results/p0_final/figures"
    shutil.copyfile(source / "fig2_patch_metrics.csv", OUT / "fig2_patch_metrics.csv")
    metrics = pd.read_csv(OUT / "fig2_patch_metrics.csv")
    selected = pd.read_csv(source / "fig2_selected_patches.csv")
    metadata = pd.read_csv(CACHE / "patches.csv")
    gt_cache = np.load(CACHE / "gt.npy", mmap_mode="r")
    labels = ("Bicubic", "EDSR", "RCAN", "SwinIR", "HAT", "Ours", "GT")
    for chosen in selected.itertuples():
        index = int(metadata.index[metadata.patch_id == chosen.patch_id][0])
        gt = np.asarray(gt_cache[index])
        images = {label: np.asarray(np.load(CACHE / f"{label}.npy", mmap_mode="r")[index]) for label in labels[:-1]}
        crop = crop_box(gt[3])
        expected_crop = (185, 128, 64) if chosen.figure == "fig2a" else (153, 128, 64)
        if crop != expected_crop:
            raise RuntimeError(f"Figure 2 crop changed: {crop} != {expected_crop}")
        target = torch.from_numpy(np.array(gt, copy=True)).unsqueeze(0)
        sam = {label: compute_sam(torch.from_numpy(np.array(array, copy=True)).unsqueeze(0), target, reduce="none")[0].numpy()
               for label, array in images.items()}
        target_ndvi = compute_ndvi(target, nir_idx=3, red_idx=2)[0].numpy()
        ndvi_error = {label: np.abs(compute_ndvi(torch.from_numpy(np.array(array, copy=True)).unsqueeze(0), nir_idx=3, red_idx=2)[0].numpy() - target_ndvi)
                      for label, array in images.items()}
        sam_max = float(np.percentile(sam["Bicubic"], 99))
        ndvi_max = float(np.percentile(ndvi_error["Bicubic"], 99))
        expected_sam = 11.4376 if chosen.figure == "fig2a" else 9.10154
        expected_ndvi = .217085 if chosen.figure == "fig2a" else .173805
        if abs(sam_max - expected_sam) > .01 or abs(ndvi_max - expected_ndvi) > .001:
            raise RuntimeError("Figure 2 color range changed")
        fig, axes = plt.subplots(5, 7, figsize=(WIDTH, 7.0), gridspec_kw={"wspace": .06, "hspace": .15})
        for col, label in enumerate(labels):
            array = gt if label == "GT" else images[label]
            true_rgb = rgb(array, (2, 1, 0), gt)
            false_rgb = rgb(array, (3, 2, 1), gt)
            top, left, size = crop
            axes[0, col].imshow(true_rgb)
            axes[1, col].imshow(false_rgb)
            axes[1, col].add_patch(Rectangle((left, top), size, size, edgecolor="lime", facecolor="none", linewidth=.8))
            axes[2, col].imshow(false_rgb[top:top + size, left:left + size], interpolation="nearest")
            if label == "GT":
                axes[3, col].axis("off")
                axes[4, col].axis("off")
            else:
                sam_image = axes[3, col].imshow(sam[label], cmap="viridis", vmin=0, vmax=sam_max)
                ndvi_image = axes[4, col].imshow(ndvi_error[label], cmap="viridis", vmin=0, vmax=ndvi_max)
                metric_label = "P0 (Ours)" if label == "Ours" else label
                row = metrics[(metrics.figure == chosen.figure) & (metrics.model == metric_label)].iloc[0]
                axes[4, col].set_xlabel(f"{row.psnr:.2f} / {row.sam_deg:.3f}", fontsize=7.7,
                                        fontfamily="Liberation Sans Narrow", labelpad=1)
            axes[0, col].set_title(label, fontsize=8)
            for axis in axes[:, col]:
                axis.set_xticks([]); axis.set_yticks([])
                for spine in axis.spines.values():
                    spine.set_visible(False)
        for row, title in enumerate(("RGB", "False color", "64×64 crop", "SAM error (°)", "NDVI abs. error")):
            axes[row, 0].set_ylabel(title, fontsize=8)
        fig.canvas.draw()
        for row_index, image in ((3, sam_image), (4, ndvi_image)):
            image_box = axes[row_index, 5].get_position()
            colorbar_axis = fig.add_axes([image_box.x1 + .006, image_box.y0, .010, image_box.height])
            colorbar = fig.colorbar(image, cax=colorbar_axis)
            maximum = sam_max if row_index == 3 else ndvi_max
            tick_values = np.linspace(0, maximum, 5)
            precision = ".1f" if row_index == 3 else ".2f"
            colorbar.set_ticks(tick_values, labels=[format(value, precision) for value in tick_values])
            colorbar.ax.yaxis.set_minor_locator(AutoMinorLocator(2))
            colorbar.ax.tick_params(which="major", length=3, labelsize=8)
            colorbar.ax.tick_params(which="minor", length=1.5)
        fig.text(.015, .985, "(a)" if chosen.figure == "fig2a" else "(b)", fontsize=10, weight="bold", va="top")
        fig.suptitle(chosen.patch_id, fontsize=9, y=.995)
        fig.text(.5, .955, "Under each model: PSNR (dB) / SAM (°)", ha="center", fontsize=8)
        name = chosen.figure + "_v2"
        raw = metrics[metrics.figure == chosen.figure].copy()
        raw["crop_top"], raw["crop_left"] = crop[0], crop[1]
        raw["sam_color_max"], raw["ndvi_color_max"] = sam_max, ndvi_max
        raw.to_csv(OUT / (name + ".csv"), index=False)
        save(fig, name)


def main():
    configure()
    edge_plots()
    ndvi_bars()
    ndvi_density()
    efficiency_plots()
    forest()
    groups()
    figure2()


if __name__ == "__main__":
    main()

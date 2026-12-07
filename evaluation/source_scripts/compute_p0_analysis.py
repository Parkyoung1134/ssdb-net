from __future__ import annotations

import json
import math
import os
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import numpy as np
import pandas as pd
from scipy.ndimage import sobel

from scripts.cache_p0_analysis import OUT, CACHE, MODELS

AGG = OUT / "aggregates"
BANDS = ("B2", "B3", "B4", "B8")
EDGES = ("Q1", "Q2", "Q3", "Q4", "Q5")
NDVI_LABELS = ("<0", "0–0.2", "0.2–0.4", "0.4–0.6", "≥0.6")
HEX_NX = HEX_NY = 70


def ndvi(x):
    return (x[3] - x[2]) / (x[3] + x[2] + 1e-6)


def sam_map(pred, gt):
    norm_pred = np.linalg.norm(pred, axis=0)
    norm_gt = np.linalg.norm(gt, axis=0)
    valid = (norm_pred > 1e-8) & (norm_gt > 1e-8)
    numerator = (pred * gt).sum(axis=0)
    cosine = numerator / (np.maximum(norm_pred, 1e-6) * np.maximum(norm_gt, 1e-6))
    values = np.degrees(np.arccos(np.clip(cosine, -1 + 1e-6, 1 - 1e-6)))
    return values, valid


def hex_counts(x, y):
    nx, ny = HEX_NX, HEX_NY
    xmin, xmax, ymin, ymax = -1., 1., -1., 1.
    padding = 1e-9 * (xmax - xmin)
    xmin -= padding; xmax += padding
    sx, sy = (xmax - xmin) / nx, (ymax - ymin) / ny
    ix, iy = (x - xmin) / sx, (y - ymin) / sy
    ix1, iy1 = np.round(ix).astype(np.int32), np.round(iy).astype(np.int32)
    ix2, iy2 = np.floor(ix).astype(np.int32), np.floor(iy).astype(np.int32)
    d1 = (ix - ix1)**2 + 3 * (iy - iy1)**2
    d2 = (ix - ix2 - .5)**2 + 3 * (iy - iy2 - .5)**2
    first = d1 < d2
    index1 = np.where((0 <= ix1) & (ix1 <= nx) & (0 <= iy1) & (iy1 <= ny), ix1 * (ny + 1) + iy1, -1)
    index2 = np.where((0 <= ix2) & (ix2 < nx) & (0 <= iy2) & (iy2 < ny), ix2 * ny + iy2, -1)
    good1 = first & (index1 >= 0)
    good2 = ~first & (index2 >= 0)
    a = np.bincount(index1[good1].ravel(), minlength=(nx + 1) * (ny + 1))
    b = np.bincount(index2[good2].ravel(), minlength=nx * ny)
    return np.concatenate((a, b)).astype(np.int64)


def group_map(metadata):
    rows = []
    for site, subset in metadata.groupby("site", sort=True):
        for number, group in enumerate(sorted(subset.group_id.unique()), 1):
            rows.append(dict(group_id=group, short_id=f"{site}-{number}", site=site))
    frame = pd.DataFrame(rows)
    if len(frame) != 8:
        raise RuntimeError("Expected eight scene groups")
    frame.to_csv(OUT / "group_id_map.csv", index=False)
    return frame


def bin_cache(gt):
    if all((CACHE / name).exists() for name in ("edge_strength.npy", "edge_bin.npy", "gt_ndvi.npy", "ndvi_bin.npy", "bin_boundaries.json")):
        return json.loads((CACHE / "bin_boundaries.json").read_text())
    n = len(gt)
    edge = np.lib.format.open_memmap(CACHE / "edge_strength.tmp.npy", mode="w+", dtype=np.float32, shape=(n, 256, 256))
    gt_ndvi = np.lib.format.open_memmap(CACHE / "gt_ndvi.tmp.npy", mode="w+", dtype=np.float32, shape=(n, 256, 256))
    for i in range(n):
        target = np.asarray(gt[i])
        nir = target[3]
        edge[i] = np.hypot(sobel(nir, axis=0, mode="reflect"), sobel(nir, axis=1, mode="reflect"))
        gt_ndvi[i] = ndvi(target)
        if (i + 1) % 500 == 0:
            print("GT bins", i + 1, flush=True)
    edge.flush(); gt_ndvi.flush()
    boundaries = np.quantile(edge, [.2, .4, .6, .8]).tolist()
    ebin = np.lib.format.open_memmap(CACHE / "edge_bin.tmp.npy", mode="w+", dtype=np.uint8, shape=(n, 256, 256))
    nbin = np.lib.format.open_memmap(CACHE / "ndvi_bin.tmp.npy", mode="w+", dtype=np.uint8, shape=(n, 256, 256))
    for i in range(n):
        ebin[i] = np.searchsorted(boundaries, edge[i], side="right")
        nbin[i] = np.searchsorted([0., .2, .4, .6], gt_ndvi[i], side="right")
    ebin.flush(); nbin.flush()
    del edge, gt_ndvi, ebin, nbin
    for name in ("edge_strength", "edge_bin", "gt_ndvi", "ndvi_bin"):
        os.replace(CACHE / f"{name}.tmp.npy", CACHE / f"{name}.npy")
    result = dict(edge_quintile_boundaries=boundaries, ndvi_boundaries=[0., .2, .4, .6],
                  edge_bin_method="GT B8 scipy.ndimage.sobel reflect, hypot; searchsorted right",
                  gt_pixel_count=n * 256 * 256)
    (CACHE / "bin_boundaries.json").write_text(json.dumps(result, indent=2))
    return result


def aggregate_one(label, metadata, groups, gt, edge_bin, ndvi_bin, gt_ndvi):
    target = AGG / f"{label}.npz"
    if target.exists():
        print(label, "aggregate cached", flush=True)
        return
    pred = np.load(CACHE / f"{label}.npy", mmap_mode="r")
    n_groups = len(groups)
    band_sse = np.zeros((n_groups, 4), np.float64)
    band_count = np.zeros(n_groups, np.int64)
    edge_sam_sum = np.zeros((n_groups, 5), np.float64)
    edge_sam_count = np.zeros((n_groups, 5), np.int64)
    edge_sam_excluded = np.zeros((n_groups, 5), np.int64)
    edge_ndvi_sum = np.zeros((n_groups, 5), np.float64)
    edge_count = np.zeros((n_groups, 5), np.int64)
    ndvi_error_sum = np.zeros((n_groups, 5), np.float64)
    ndvi_count = np.zeros((n_groups, 5), np.int64)
    hex_total = np.zeros((HEX_NX + 1) * (HEX_NY + 1) + HEX_NX * HEX_NY, np.int64)
    ndvi_mae = ndvi_sse = ndvi_gt_sum = ndvi_gt_sumsq = 0.
    ndvi_total = 0
    group_lookup = {value: i for i, value in enumerate(groups)}
    for i in range(len(pred)):
        group = group_lookup[metadata.iloc[i].group_id]
        prediction = np.asarray(pred[i])
        truth = np.asarray(gt[i])
        error = prediction - truth
        band_sse[group] += (error.astype(np.float64)**2).sum(axis=(1, 2))
        band_count[group] += 256 * 256
        sam, valid = sam_map(prediction, truth)
        ndvi_pred = ndvi(prediction)
        ndvi_truth = np.asarray(gt_ndvi[i])
        ndvi_error = np.abs(ndvi_pred - ndvi_truth)
        current_edge = np.asarray(edge_bin[i])
        current_ndvi = np.asarray(ndvi_bin[i])
        for b in range(5):
            mask = current_edge == b
            good = mask & valid
            edge_sam_sum[group, b] += np.asarray(sam[good], dtype=np.float64).sum()
            edge_sam_count[group, b] += int(good.sum())
            edge_sam_excluded[group, b] += int((mask & ~valid).sum())
            edge_ndvi_sum[group, b] += np.asarray(ndvi_error[mask], dtype=np.float64).sum()
            edge_count[group, b] += int(mask.sum())
            nmask = current_ndvi == b
            ndvi_error_sum[group, b] += np.asarray(ndvi_error[nmask], dtype=np.float64).sum()
            ndvi_count[group, b] += int(nmask.sum())
        if label in ("Bicubic", "RCAN", "Ours"):
            hex_total += hex_counts(ndvi_truth.ravel(), ndvi_pred.ravel())
            residual = (ndvi_pred - ndvi_truth).astype(np.float64)
            truth64 = ndvi_truth.astype(np.float64)
            ndvi_mae += np.abs(residual).sum()
            ndvi_sse += (residual**2).sum()
            ndvi_gt_sum += truth64.sum()
            ndvi_gt_sumsq += (truth64**2).sum()
            ndvi_total += residual.size
        if (i + 1) % 250 == 0:
            print(label, "aggregate", i + 1, flush=True)
    temporary = AGG / f"{label}.tmp.npz"
    np.savez_compressed(temporary, band_sse=band_sse, band_count=band_count,
                        edge_sam_sum=edge_sam_sum, edge_sam_count=edge_sam_count,
                        edge_sam_excluded=edge_sam_excluded, edge_ndvi_sum=edge_ndvi_sum, edge_count=edge_count,
                        ndvi_error_sum=ndvi_error_sum, ndvi_count=ndvi_count,
                        hex_total=hex_total, ndvi_mae=ndvi_mae, ndvi_sse=ndvi_sse,
                        ndvi_gt_sum=ndvi_gt_sum, ndvi_gt_sumsq=ndvi_gt_sumsq, ndvi_total=ndvi_total)
    os.replace(temporary, target)


def bootstrap_ratio(left_sums, left_counts, right_sums, right_counts):
    rng = np.random.default_rng(42)
    draws = rng.integers(0, 8, (10000, 8))
    left = left_sums[draws].sum(axis=1) / left_counts[draws].sum(axis=1)
    right = right_sums[draws].sum(axis=1) / right_counts[draws].sum(axis=1)
    return tuple(np.percentile(left - right, [2.5, 97.5]))


def tables(groups):
    data = {label: np.load(AGG / f"{label}.npz") for label in MODELS}
    bounds = json.loads((CACHE / "bin_boundaries.json").read_text())["edge_quintile_boundaries"]
    edge_rows, band_rows, ndvi_rows = [], [], []
    for label, d in data.items():
        for b, name in enumerate(EDGES):
            edge_rows.append(dict(model=label, bin=name, lower=-math.inf if b == 0 else bounds[b - 1],
                                  upper=math.inf if b == 4 else bounds[b],
                                  pixel_count=int(d["edge_count"][:, b].sum()),
                                  sam_valid_count=int(d["edge_sam_count"][:, b].sum()),
                                  sam_excluded_count=int(d["edge_sam_excluded"][:, b].sum()),
                                  sam_deg=float(d["edge_sam_sum"][:, b].sum() / d["edge_sam_count"][:, b].sum()),
                                  ndvi_mae=float(d["edge_ndvi_sum"][:, b].sum() / d["edge_count"][:, b].sum())))
        for b, name in enumerate(BANDS):
            count = int(d["band_count"].sum())
            mse = float(d["band_sse"][:, b].sum() / count)
            band_rows.append(dict(model=label, band=name, pixel_count=count,
                                  psnr=float(10 * np.log10(1 / max(mse, 1e-12))), rmse=math.sqrt(mse)))
        for b, name in enumerate(NDVI_LABELS):
            count = int(d["ndvi_count"][:, b].sum())
            ndvi_rows.append(dict(model=label, bin=name, pixel_count=count,
                                  ndvi_mae=float(d["ndvi_error_sum"][:, b].sum() / count)))
    edge_table = pd.DataFrame(edge_rows)
    edge_table.to_csv(OUT / "edge_bins.csv", index=False)
    band_table = pd.DataFrame(band_rows)
    for band in BANDS:
        subset = band_table[band_table.band == band].sort_values("psnr", ascending=False)
        band_table.loc[band_table.band == band, "first"] = subset.iloc[0].model
        band_table.loc[band_table.band == band, "second"] = subset.iloc[1].model
    band_table.to_csv(OUT / "per_band.csv", index=False)
    pd.DataFrame(ndvi_rows).to_csv(OUT / "ndvi_bins.csv", index=False)
    edge_contrasts, band_contrasts, ndvi_contrasts = [], [], []
    for b, name in enumerate(EDGES):
        for other in ("RCAN", "HAT"):
            a, c = data["Ours"], data[other]
            delta = edge_table[(edge_table.model == "Ours") & (edge_table.bin == name)].iloc[0].sam_deg - edge_table[(edge_table.model == other) & (edge_table.bin == name)].iloc[0].sam_deg
            lo, hi = bootstrap_ratio(a["edge_sam_sum"][:, b], a["edge_sam_count"][:, b], c["edge_sam_sum"][:, b], c["edge_sam_count"][:, b])
            edge_contrasts.append(dict(bin=name, contrast=f"Ours-{other}", delta_sam_deg=delta, ci_lo=lo, ci_hi=hi))
    pd.DataFrame(edge_contrasts).to_csv(OUT / "edge_bins_contrast.csv", index=False)
    for b, name in enumerate(BANDS):
        a, c = data["Ours"], data["RCAN"]
        draws = np.random.default_rng(42).integers(0, 8, (10000, 8))
        amse = a["band_sse"][draws, b].sum(axis=1) / a["band_count"][draws].sum(axis=1)
        cmse = c["band_sse"][draws, b].sum(axis=1) / c["band_count"][draws].sum(axis=1)
        diffs = 10 * np.log10(1 / amse) - 10 * np.log10(1 / cmse)
        point = band_table[(band_table.model == "Ours") & (band_table.band == name)].iloc[0].psnr - band_table[(band_table.model == "RCAN") & (band_table.band == name)].iloc[0].psnr
        lo, hi = np.percentile(diffs, [2.5, 97.5])
        band_contrasts.append(dict(band=name, contrast="Ours-RCAN", delta_psnr=point, ci_lo=lo, ci_hi=hi))
    pd.DataFrame(band_contrasts).to_csv(OUT / "per_band_contrast.csv", index=False)
    ndvi_table = pd.DataFrame(ndvi_rows)
    for b, name in enumerate(NDVI_LABELS):
        a, c = data["Ours"], data["RCAN"]
        point = ndvi_table[(ndvi_table.model == "Ours") & (ndvi_table.bin == name)].iloc[0].ndvi_mae - ndvi_table[(ndvi_table.model == "RCAN") & (ndvi_table.bin == name)].iloc[0].ndvi_mae
        lo, hi = bootstrap_ratio(a["ndvi_error_sum"][:, b], a["ndvi_count"][:, b], c["ndvi_error_sum"][:, b], c["ndvi_count"][:, b])
        ndvi_contrasts.append(dict(bin=name, contrast="Ours-RCAN", delta_ndvi_mae=point, ci_lo=lo, ci_hi=hi))
    pd.DataFrame(ndvi_contrasts).to_csv(OUT / "ndvi_bins_contrast.csv", index=False)
    density = []
    for label in ("Bicubic", "RCAN", "Ours"):
        d = data[label]
        n = int(d["ndvi_total"])
        mae = float(d["ndvi_mae"] / n)
        sst = float(d["ndvi_gt_sumsq"] - d["ndvi_gt_sum"]**2 / n)
        r2 = 1 - float(d["ndvi_sse"]) / sst
        density.append(dict(model=label, pixel_count=n, mae=mae, r2=r2))
    pd.DataFrame(density).to_csv(OUT / "ndvi_density_stats.csv", index=False)


def group_table(metadata, mapping):
    rows = []
    for label in MODELS:
        frame = pd.read_csv(OUT / "per_patch" / f"{label}.csv")
        for group, subset in frame.groupby("group_id", sort=True):
            rows.append(dict(group_id=group, short_id=mapping.set_index("group_id").loc[group, "short_id"],
                             model=label, patch_count=len(subset), sam_deg=float(subset.sam_deg.mean()),
                             psnr=float(subset.psnr.mean())))
    table = pd.DataFrame(rows)
    for group in mapping.group_id:
        subset = table[table.group_id == group]
        sam_winner = subset.loc[subset.sam_deg.idxmin(), "model"]
        psnr_winner = subset.loc[subset.psnr.idxmax(), "model"]
        table.loc[table.group_id == group, "sam_first"] = sam_winner
        table.loc[table.group_id == group, "psnr_first"] = psnr_winner
    table.to_csv(OUT / "per_group.csv", index=False)
    summary = dict(ours_sam_first_groups=int((table[table.model == "Ours"].sam_first == "Ours").sum()),
                   ours_psnr_first_groups=int((table[table.model == "Ours"].psnr_first == "Ours").sum()))
    (OUT / "group_summary.json").write_text(json.dumps(summary, indent=2))


def main():
    if not json.loads((OUT / "repro_status.json").read_text())["passed"]:
        raise RuntimeError("Reproduction gate incomplete")
    AGG.mkdir(parents=True, exist_ok=True)
    metadata = pd.read_csv(CACHE / "patches.csv")
    gt = np.load(CACHE / "gt.npy", mmap_mode="r")
    mapping = group_map(metadata)
    bin_cache(gt)
    edge_bin = np.load(CACHE / "edge_bin.npy", mmap_mode="r")
    ndvi_bin = np.load(CACHE / "ndvi_bin.npy", mmap_mode="r")
    gt_ndvi = np.load(CACHE / "gt_ndvi.npy", mmap_mode="r")
    groups = mapping.group_id.tolist()
    for label in MODELS:
        aggregate_one(label, metadata, groups, gt, edge_bin, ndvi_bin, gt_ndvi)
    tables(groups)
    group_table(metadata, mapping)


if __name__ == "__main__":
    main()

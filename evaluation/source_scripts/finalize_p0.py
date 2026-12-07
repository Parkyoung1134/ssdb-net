from __future__ import annotations

import hashlib
import json
import math
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
import numpy as np
import pandas as pd
from scipy.ndimage import sobel
import torch

from scripts import run_added_sr_comparisons as pipeline
from scripts import run_suformer_kci_baselines as baseline
from scripts.mddnet_evaluate import contrasts, summary, assert_aligned
from scripts.run_mddnet import xids
from scripts.run_p0_final import OUT, OLD, ORDER, audit_p0
from scformer_lab.metrics.spectral_metrics import compute_sam, compute_ndvi
from scformer_lab.models.mddnet import MDDNet, interpolate_input

BASE = ROOT / "results/suformer_kci/basicsr_priority_20261021"
FIG = OUT / "figures"
METRICS = ("psnr", "ssim", "sam_deg", "ergas", "ndvi_mae", "ndwi_mae")
COMPARATORS = ("edsr", "rcan", "swinir", "hat", "pft", "sspsr", "essaformer", "msdformer")
DISPLAY = {"edsr": "EDSR", "rcan": "RCAN", "swinir": "SwinIR", "hat": "HAT", "pft": "PFT",
           "sspsr": "SSPSR", "essaformer": "ESSAformer", "msdformer": "MSDformer", "MDDNet_M": "MDDNet_M"}


def one_eval(root, name):
    paths = list((root / "evaluations").glob(f"{name}_*/per_patch_metrics.csv"))
    if len(paths) != 1:
        raise RuntimeError(f"Expected one evaluation for {name}: {paths}")
    frame = pd.read_csv(paths[0])
    pipeline.validate_test_records(frame)
    return frame


def frames():
    audit = audit_p0()
    p0 = pd.read_csv(audit["evaluation"])
    if hashlib.sha256(Path(audit["evaluation"]).read_bytes()).hexdigest() != audit["evaluation_sha256"]:
        raise RuntimeError("P0 metrics changed")
    result = {"P0": p0, "MDDNet_M": one_eval(BASE, "MDDNet_M")}
    for key in COMPARATORS:
        result[key] = one_eval(BASE, key)
    for key in ORDER:
        paths = list((OUT / "evaluations").glob(f"{key}_*/per_patch_metrics.csv"))
        if len(paths) == 1:
            result[key] = pd.read_csv(paths[0])
            pipeline.validate_test_records(result[key])
    for frame in result.values():
        assert_aligned(p0, frame)
    return result


def table_outputs(data):
    base_profile = json.loads((OLD / "profile_M1_192.json").read_text())
    rows = [dict(**summary(data["P0"], "P0"), params=base_profile["params"], macs=base_profile["macs"])]
    ablations, verdicts = [], []
    for key, element in (("A1", "분광 블록"), ("A2", "분광각 손실"), ("A3", "CrossGate")):
        prof_path = OUT / f"profile_{key}.json"
        prof = json.loads(prof_path.read_text()) if prof_path.exists() else {}
        values = summary(data[key], key) if key in data else {"model": key}
        rows.append(dict(**values, params=prof.get("params"), macs=prof.get("macs")))
        if key in data:
            difference = contrasts(data["P0"], data[key], f"P0-{key}")
            ablations.append(difference)
            index = difference.set_index("metric")
            psnr, sam = index.loc["psnr"], index.loc["sam_deg"]
            confirmed = (psnr.delta > 0 and psnr.ci_lo > 0) or (sam.delta < 0 and sam.ci_hi < 0)
            directional = (psnr.delta > 0 and psnr.ci_lo <= 0 <= psnr.ci_hi) or (sam.delta < 0 and sam.ci_lo <= 0 <= sam.ci_hi)
            verdicts.append(dict(model=key, removed_element=element,
                                 classification="기여 확인" if confirmed else "방향만 일치" if directional else "기여 없음",
                                 psnr_delta=psnr.delta, psnr_ci_lo=psnr.ci_lo, psnr_ci_hi=psnr.ci_hi,
                                 sam_deg_delta=sam.delta, sam_deg_ci_lo=sam.ci_lo, sam_deg_ci_hi=sam.ci_hi))
        else:
            verdicts.append(dict(model=key, removed_element=element, classification="미평가"))
    pd.DataFrame(rows).to_csv(OUT / "ablation_table.csv", index=False)
    pd.concat(ablations, ignore_index=True).to_csv(OUT / "ablation_contrasts.csv", index=False) if ablations else pd.DataFrame(columns=["contrast", "metric", "delta", "ci_lo", "ci_hi", "ratio_2d"]).to_csv(OUT / "ablation_contrasts.csv", index=False)
    verdict = pd.DataFrame(verdicts)
    (OUT / "ABLATION_VERDICT.md").write_text("# 요소별 판정\n\n" + verdict.to_markdown(index=False) +
        "\n\n대비 P0−A1/A2/A3. PSNR 양수·SAM 음수는 요소 제거 시 악화. 같은 8그룹을 10000회 재표본한 percentile 95% CI로 사전 지정 기준을 적용했다.\n")
    comparisons = [contrasts(data["P0"], data[key], f"P0-{DISPLAY[key]}") for key in (*COMPARATORS, "MDDNet_M")]
    if "A2" in data:
        a2_rcan = contrasts(data["A2"], data["rcan"], "A2-RCAN")
        a2_rcan["ratio_2d"] = np.nan
        comparisons.append(a2_rcan)
    pd.concat(comparisons, ignore_index=True).to_csv(OUT / "comparison_contrasts.csv", index=False)
    old = contrasts(data["MDDNet_M"], data["P0"], "MDDNet_M-M1_192")
    new = comparisons[-2 if "A2" in data else -1]
    if not np.allclose(old[["delta", "ci_lo", "ci_hi"]].to_numpy(),
                       np.column_stack((-new.delta.to_numpy(), -new.ci_hi.to_numpy(), -new.ci_lo.to_numpy())), atol=1e-11):
        raise RuntimeError("MDDNet_M contrast sign reversal failed")
    ranks = []
    for population, keys in (("P0_plus_8", ("P0", *COMPARATORS)), ("P0_plus_8_plus_MDDNet_M", ("P0", *COMPARATORS, "MDDNet_M"))):
        metric_table = pd.DataFrame([summary(data[key], key) for key in keys]).set_index("model")
        for metric in METRICS:
            ranked = metric_table.sort_values(metric, ascending=metric not in ("psnr", "ssim"), kind="stable")
            positions = metric_table[metric].rank(ascending=metric not in ("psnr", "ssim"), method="min")
            ranks.append(dict(population=population, metric=metric, first=ranked.index[0], first_value=ranked.iloc[0][metric],
                              second=ranked.index[1], second_value=ranked.iloc[1][metric], P0_rank=int(positions["P0"])))
    pd.DataFrame(ranks).to_csv(OUT / "rank_table.csv", index=False)


def gpu_check(start_xids):
    pipeline.gpu_gate()
    if xids() - start_xids:
        raise RuntimeError("New Xid during P0 finalization")


def load_model(key):
    if key == "P0":
        checkpoint = OLD / "runs/M1_192/best.pt"
    else:
        checkpoint = BASE / "runs" / key / "best.pt"
    saved = torch.load(checkpoint, map_location="cpu", weights_only=False)
    model = pipeline.construct(saved["model_spec"]).cuda().eval()
    model.load_state_dict(saved.get("params", saved.get("model")), strict=True)
    return model


def latency(model):
    sample = torch.rand(1, 4, 64, 64, device="cuda")
    durations = []
    with torch.inference_mode():
        for _ in range(20):
            baseline.forward_model(model, sample)
        torch.cuda.synchronize()
        for _ in range(100):
            start, end = torch.cuda.Event(enable_timing=True), torch.cuda.Event(enable_timing=True)
            start.record()
            baseline.forward_model(model, sample)
            end.record()
            end.synchronize()
            durations.append(start.elapsed_time(end))
    return float(np.median(durations)), float(np.mean(durations))


def efficiency(start_xids):
    rows = []
    existing = pd.read_csv(BASE / "efficiency.csv").set_index("model")
    for key in ("P0", *ORDER, "rcan", "edsr"):
        gpu_check(start_xids)
        if key in ("P0", "rcan", "edsr"):
            model = load_model(key)
            median, mean = latency(model)
            del model
        else:
            median, mean = math.nan, math.nan
        if key == "P0":
            profile = json.loads((OLD / "profile_M1_192.json").read_text())
        elif key in ORDER:
            profile_path = OUT / f"profile_{key}.json"
            profile = json.loads(profile_path.read_text()) if profile_path.exists() else {}
        else:
            profile = existing.loc[key]
        prior = float(existing.loc[key, "ms_per_patch"]) if key in ("rcan", "edsr") else math.nan
        parameters = int(profile["params"]) if "params" in profile else math.nan
        macs = float(profile["macs"]) if "macs" in profile else math.nan
        rows.append(dict(model=key, params=parameters, macs=macs,
                         gflops=2 * macs / 1e9,
                         median_ms=median, mean_ms=mean, previous_median_ms=prior,
                         delta_vs_previous_ms=median-prior if np.isfinite(prior) else math.nan,
                         batch_size=1, precision="FP32", warmup=20, timed_iterations=100,
                         gpu=torch.cuda.get_device_name(), clock_sm_mhz=pipeline.gpu_gate()["sm_mhz"]))
    pd.DataFrame(rows).to_csv(OUT / "efficiency.csv", index=False)


def candidates():
    dataset = baseline.make_dataset("test", False)
    records = []
    for index, item in enumerate(dataset):
        nir = item["hr"][3].numpy()
        gradient = np.hypot(sobel(nir, axis=0, mode="reflect"), sobel(nir, axis=1, mode="reflect"))
        records.append(dict(patch_id=item["roi_id"], group_id=item["group_key"], edge_mean=float(gradient.mean())))
        if (index + 1) % 500 == 0:
            print("Sobel", index + 1, flush=True)
    ranked = pd.DataFrame(records).sort_values(["edge_mean", "patch_id"], ascending=[False, True], kind="stable")
    n = math.ceil(len(ranked) * .1)
    selected = ranked.head(n).copy()
    selected.to_csv(FIG / "fig2_candidate_edges.csv", index=False)
    return selected


def select_patches(data):
    edge_path = FIG / "fig2_candidate_edges.csv"
    edges = pd.read_csv(edge_path) if edge_path.exists() else candidates()
    if len(edges) != math.ceil(2357 * .1):
        raise RuntimeError("Wrong top-decile candidate count")
    lookup = data["P0"][["patch_id", "group_id", "sam_deg"]].merge(
        data["rcan"][["patch_id", "sam_deg"]], on="patch_id", suffixes=("_p0", "_rcan"), validate="one_to_one")
    frame = edges.merge(lookup, on=["patch_id", "group_id"], validate="one_to_one")
    frame["delta_sam"] = frame.sam_deg_p0 - frame.sam_deg_rcan
    median = float(frame.delta_sam.median())
    representative = frame.assign(distance=(frame.delta_sam - median).abs()).sort_values(["distance", "patch_id"], kind="stable").iloc[0]
    strongest = frame[frame.group_id != representative.group_id].sort_values(["delta_sam", "patch_id"], kind="stable").iloc[0]
    selection = pd.DataFrame([dict(figure="fig2a", **representative.to_dict()), dict(figure="fig2b", **strongest.to_dict())])
    selection.to_csv(FIG / "fig2_selected_patches.csv", index=False)
    lines = ["# 그림 2 패치 선택 기록", "", "규칙: HR B8 Sobel 평균 상위 10%; ΔSAM = SAM(P0)−SAM(RCAN); 중앙값 최근접 패치와 서로 다른 그룹의 최소 ΔSAM 패치.", "",
             f"사전 고정 후보 파일 SHA-256: `{hashlib.sha256(edge_path.read_bytes()).hexdigest()}`.", "",
             f"시험 패치: 2357; 후보 수: {len(frame)}; 후보 ΔSAM 최소/중앙/최대: {frame.delta_sam.min():.9f} / {median:.9f} / {frame.delta_sam.max():.9f} °.", "",
             selection[["figure", "patch_id", "group_id", "edge_mean", "delta_sam"]].to_markdown(index=False)]
    (FIG / "fig2_selection.md").write_text("\n".join(lines) + "\n")
    return selection


def crop_box(nir):
    edge = np.hypot(sobel(nir, axis=0, mode="reflect"), sobel(nir, axis=1, mode="reflect"))
    summed = np.pad(edge, ((1, 0), (1, 0))).cumsum(0).cumsum(1)
    size = 64
    windows = summed[size:, size:] - summed[:-size, size:] - summed[size:, :-size] + summed[:-size, :-size]
    top, left = np.unravel_index(int(np.argmax(windows)), windows.shape)
    return int(top), int(left), size


def rgb(array, bands, gt):
    source = gt[list(bands)]
    lower = np.percentile(source, 2, axis=(1, 2))
    upper = np.percentile(source, 98, axis=(1, 2))
    return np.clip((array[list(bands)] - lower[:, None, None]) / np.maximum(upper - lower, 1e-10)[:, None, None], 0, 1).transpose(1, 2, 0)


def draw_patch(item, predictions, metrics, filename):
    target = item["hr"].unsqueeze(0).float()
    gt = target[0].numpy()
    order = ("Bicubic", "EDSR", "RCAN", "SwinIR", "HAT", "P0 (Ours)", "GT")
    box = crop_box(gt[3])
    sam = {key: compute_sam(torch.from_numpy(array).unsqueeze(0), target, reduce="none")[0].numpy()
           for key, array in predictions.items()}
    ndvi_gt = compute_ndvi(target, nir_idx=3, red_idx=2)[0].numpy()
    ndvi = {key: np.abs(compute_ndvi(torch.from_numpy(array).unsqueeze(0), nir_idx=3, red_idx=2)[0].numpy() - ndvi_gt)
            for key, array in predictions.items()}
    sam_max = float(np.percentile(sam["Bicubic"], 99))
    ndvi_max = float(np.percentile(ndvi["Bicubic"], 99))
    fig, axes = plt.subplots(5, 7, figsize=(25, 18), gridspec_kw={"height_ratios": [1, 1, 1, 1, 1]})
    for column, key in enumerate(order):
        array = gt if key == "GT" else predictions[key]
        true_rgb = rgb(array, (2, 1, 0), gt)
        false_rgb = rgb(array, (3, 2, 1), gt)
        axes[0, column].imshow(true_rgb)
        axes[1, column].imshow(false_rgb)
        top, left, size = box
        axes[1, column].add_patch(Rectangle((left, top), size, size, edgecolor="lime", facecolor="none", linewidth=1.5))
        axes[2, column].imshow(false_rgb[top:top + size, left:left + size], interpolation="nearest")
        if key != "GT":
            image_sam = axes[3, column].imshow(sam[key], cmap="viridis", vmin=0, vmax=sam_max)
            image_ndvi = axes[4, column].imshow(ndvi[key], cmap="viridis", vmin=0, vmax=ndvi_max)
            row = metrics[key]
            axes[4, column].set_xlabel(f"{row['psnr']:.2f} dB / {row['sam_deg']:.3f}°", fontsize=10)
        axes[0, column].set_title(key, fontsize=14)
        for axis in axes[:, column]:
            axis.set_xticks([])
            axis.set_yticks([])
    for index, label in enumerate(("RGB (B4, B3, B2)", "False color (B8, B4, B3)", "64×64 edge crop", "SAM error (°)", "NDVI absolute error")):
        axes[index, 0].set_ylabel(label, fontsize=12)
    fig.colorbar(image_sam, ax=axes[3, :], location="right", fraction=.015, pad=.01)
    fig.colorbar(image_ndvi, ax=axes[4, :], location="right", fraction=.015, pad=.01)
    fig.suptitle(item["roi_id"], fontsize=16)
    fig.savefig(FIG / filename, dpi=300, bbox_inches="tight")
    plt.close(fig)
    return dict(patch_id=item["roi_id"], group_id=item["group_key"], crop_top=box[0], crop_left=box[1],
                sam_color_max=sam_max, ndvi_color_max=ndvi_max)


def figure_outputs(data, start_xids):
    selection = select_patches(data)
    wanted = set(selection.patch_id)
    models = {key: load_model(key) for key in ("edsr", "rcan", "swinir", "hat", "P0")}
    rows, notes = [], []
    for item in baseline.make_dataset("test", False):
        if item["roi_id"] not in wanted:
            continue
        gpu_check(start_xids)
        target = item["hr"].unsqueeze(0).float()
        low = item["lr"].unsqueeze(0).cuda().float()
        with torch.inference_mode():
            predictions = {"Bicubic": interpolate_input(low).clamp(0, 1).cpu()[0].numpy()}
            for key, label in (("edsr", "EDSR"), ("rcan", "RCAN"), ("swinir", "SwinIR"), ("hat", "HAT"), ("P0", "P0 (Ours)")):
                predictions[label] = baseline.forward_model(models[key], low).clamp(0, 1).cpu()[0].numpy()
        metrics = {}
        for label, array in predictions.items():
            result = baseline.metric_dict(torch.from_numpy(array).unsqueeze(0), target)
            metrics[label] = result
            rows.append(dict(figure=selection.loc[selection.patch_id == item["roi_id"], "figure"].iloc[0],
                             patch_id=item["roi_id"], group_id=item["group_key"], model=label,
                             **{metric: result[metric] for metric in METRICS}))
        figure = selection.loc[selection.patch_id == item["roi_id"], "figure"].iloc[0]
        notes.append(dict(figure=figure, **draw_patch(item, predictions, metrics, figure + ".png")))
    if len(notes) != 2:
        raise RuntimeError("Expected exactly two figures")
    pd.DataFrame(rows).to_csv(FIG / "fig2_patch_metrics.csv", index=False)
    with (FIG / "fig2_selection.md").open("a") as file:
        file.write("\n색상 범위와 확대 위치:\n\n" + pd.DataFrame(notes).to_markdown(index=False) + "\n")


def fig1_spec():
    content = """# 그림 1 구조도 자료: P0 (M1_192)

| 순서 | 블록 | 입력→출력 채널 | 수량 | 연결 |
|---:|---|---|---:|---|
| 1 | 얕은 특징 conv3×3 | 4→192 | 1 | LR 입력 |
| 2 | 공유 ResBlock | 192→192 | 8 | 직렬 |
| 3a | 공간 ResBlock | 192→192 | 4 | 단계별 2개씩 |
| 3b | 분광 SpecBlock | 192→192 | 4 | 단계별 2개씩 |
| 4 | CrossGate | 192↔192 | 2 | 각 단계의 두 분기 사이 |
| 5 | concat + fusion conv1×1 | 384→192 | 1 | 얕은 특징 더하기 |
| 6 | conv3×3 + PixelShuffle2 | 192→768→192 | 1 | 2× 확대 |
| 7 | conv3×3 + PixelShuffle2 | 192→768→192 | 1 | 4× 확대 |
| 8 | 출력 conv3×3 | 192→4 | 1 | 가중치·편향 영 초기화 |
| 9 | bicubic 기준 + 잔차 | 4+4→4 | 1 | ŷ = u + r |

입력 `(N,4,64,64)`; 출력 `(N,4,256,256)`. 손실 L1 + 0.03729560936303297×SAM.
"""
    (FIG / "fig1_spec.md").write_text(content)


def report():
    def md_csv(name):
        path = OUT / name
        return pd.read_csv(path).to_markdown(index=False) if path.exists() else "미생성"
    status = json.loads((OUT / "STATUS.json").read_text())
    failures = pipeline.failure_records()
    sections = ["# P0 최종 절제·비교·정성 평가 보고",
                "## 1. 사전 점검", md_csv("precheck.csv"),
                "## 2. 실행 상태", json.dumps(status, ensure_ascii=False, indent=2), md_csv("run_status.csv"),
                "## 3. 절제 표·쌍 대비·판정", md_csv("ablation_table.csv"), md_csv("ablation_contrasts.csv"),
                (OUT / "ABLATION_VERDICT.md").read_text(),
                "## 4. 비교 쌍 대비·순위", md_csv("comparison_contrasts.csv"), md_csv("rank_table.csv"),
                "## 5. 효율", md_csv("efficiency.csv"),
                "## 6. 그림 선택 기록", (FIG / "fig2_selection.md").read_text() if (FIG / "fig2_selection.md").exists() else "미생성",
                "## 7. 실행 이상", json.dumps(failures, ensure_ascii=False, indent=2)]
    (OUT / "REPORT.md").write_text("\n\n".join(sections) + "\n")


def main():
    OUT.mkdir(exist_ok=True)
    FIG.mkdir(exist_ok=True)
    pipeline.OUT = OUT
    start_xids = set(json.loads((OUT / "GPU_START.json").read_text())["xid"])
    gpu_check(start_xids)
    data = frames()
    table_outputs(data)
    fig1_spec()
    efficiency(start_xids)
    figure_outputs(data, start_xids)
    report()


if __name__ == "__main__":
    main()

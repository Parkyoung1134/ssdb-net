from __future__ import annotations

import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "results/p0_analysis"
FINAL = ROOT / "results/p0_final"
WIDTH = 17.5 / 2.54
PALETTE = {
    "Bicubic": "#A8B1B9", "EDSR": "#8BB4D5", "RCAN": "#77AFA0",
    "SwinIR": "#AFA6CE", "HAT": "#D8AB77", "PFT": "#BFAF97",
    "SSPSR": "#8CB6BC", "ESSAformer": "#B5BC86",
    "MSDformer": "#8FA3BE", "Ours": "#B85D70",
}
ORDER = ["Bicubic", "EDSR", "RCAN", "SwinIR", "HAT", "PFT", "SSPSR", "ESSAformer", "MSDformer", "Ours"]


def setup():
    plt.rcParams.update({
        "font.family": "DejaVu Sans", "font.size": 8.5, "axes.titlesize": 9,
        "axes.labelsize": 8.5, "xtick.labelsize": 8, "ytick.labelsize": 8,
        "legend.fontsize": 8, "pdf.fonttype": 42, "ps.fonttype": 42,
        "axes.spines.top": False, "axes.spines.right": False,
        "axes.edgecolor": "#64707A", "axes.labelcolor": "#33404A",
        "text.color": "#33404A", "xtick.color": "#46535D", "ytick.color": "#46535D",
        "savefig.dpi": 300,
    })
    (OUT / "paper_palette.json").write_text(json.dumps(PALETTE, indent=2) + "\n")


def save(fig, name, data):
    data.to_csv(OUT / f"{name}.csv", index=False)
    fig.savefig(OUT / f"{name}.png", dpi=300, bbox_inches="tight", facecolor="white")
    fig.savefig(OUT / f"{name}.pdf", bbox_inches="tight", facecolor="white")
    plt.close(fig)


def edge_figure():
    data = pd.read_csv(OUT / "edge_bins.csv")
    models = ["Bicubic", "EDSR", "RCAN", "SwinIR", "HAT", "Ours"]
    bins = ["Q1", "Q2", "Q3", "Q4", "Q5"]
    selected = data[data.model.isin(models)].copy()
    fig, ax = plt.subplots(figsize=(WIDTH, 3.35))
    markers = {"Bicubic": "s", "EDSR": "D", "RCAN": "v", "SwinIR": "^", "HAT": "P", "Ours": "o"}
    for model in models:
        part = selected[selected.model == model].set_index("bin").loc[bins]
        ours = model == "Ours"
        ax.plot(bins, part.sam_deg, color=PALETTE[model], marker=markers[model],
                markersize=5.8 if ours else 4.2, linewidth=2.6 if ours else 1.45,
                markeredgecolor="white", markeredgewidth=.5, label=model,
                zorder=5 if ours else 2)
    ax.set(xlabel="GT B8 edge strength quintile", ylabel="Mean pixel SAM (°)")
    ax.grid(axis="y", color="#E4E9EC", linewidth=.7)
    ax.legend(ncol=3, frameon=False, loc="upper left", columnspacing=1.3)
    fig.tight_layout()
    save(fig, "fig_edge_sam_paper", selected)


def efficiency_figure():
    data = pd.read_csv(OUT / "efficiency_plot_data.csv")
    data = data.sort_values("sam_deg").reset_index(drop=True)
    y = np.arange(len(data))[::-1]
    fig, axes = plt.subplots(1, 2, figsize=(WIDTH, 4.45), sharey=True,
                             gridspec_kw={"width_ratios": [1.05, 1]})
    panels = [
        (axes[0], "sam_deg", "(a) Mean patch SAM (°) ↓", (1.19, 1.46), "{:.3f}"),
        (axes[1], "median_ms", "(b) Median latency (ms, log scale) ↓", (1, 1200), "{:.1f}"),
    ]
    for ax, column, title, bounds, number_format in panels:
        ax.set(xlim=bounds, ylim=(-.6, len(data)-.4), title=title)
        if column == "median_ms":
            ax.set_xscale("log")
            ax.set_xticks([1, 10, 100, 1000])
        for position in y:
            ax.axhline(position, color="#EEF1F2", linewidth=.7, zorder=0)
        for position, row in zip(y, data.itertuples()):
            value = getattr(row, column)
            ours = row.model == "Ours"
            ax.scatter(value, position, s=72 if ours else 49, color=PALETTE[row.model],
                       edgecolor="#914557" if ours else "white", linewidth=1,
                       zorder=3)
            ax.annotate(number_format.format(value), (value, position), xytext=(6, 0),
                        textcoords="offset points", va="center", fontsize=8,
                        fontweight="bold" if ours else "normal")
        ax.grid(axis="x", color="#E4E9EC", linewidth=.7)
    axes[0].set_yticks(y, data.model)
    axes[1].tick_params(axis="y", left=False, labelleft=False)
    axes[0].set_xticks([1.20, 1.25, 1.30, 1.35, 1.40, 1.45])
    fig.tight_layout(w_pad=1.6)
    save(fig, "fig_eff_sam_paper", data)


def forest_figure():
    data = pd.read_csv(OUT / "forest_data.csv")
    models = ["EDSR", "RCAN", "SwinIR", "HAT", "PFT", "SSPSR", "ESSAformer", "MSDformer"]
    fig, axes = plt.subplots(1, 2, figsize=(WIDTH, 3.65), sharey=True)
    for ax, metric, title, threshold in zip(
        axes, ["psnr", "sam_deg"], ["(a) ΔPSNR (dB)", "(b) ΔSAM (°)"],
        [.048410, -.010906],
    ):
        part = data[data.metric == metric].set_index("model").loc[models]
        y = np.arange(len(models))[::-1]
        for position, (model, row) in zip(y, part.iterrows()):
            ax.plot([row.ci_lo, row.ci_hi], [position, position],
                    color="#9EA8B0", lw=1.4, zorder=2)
            ax.plot([row.ci_lo, row.ci_lo], [position-.12, position+.12], color="#9EA8B0", lw=1)
            ax.plot([row.ci_hi, row.ci_hi], [position-.12, position+.12], color="#9EA8B0", lw=1)
            ax.scatter(row.delta, position, s=38, color=PALETTE[model],
                       edgecolor="#68747B", linewidth=.5, zorder=3)
        ax.axvline(0, color="#57646E", linewidth=1)
        ax.axvline(threshold, color="#B6BEC4", linewidth=1, linestyle="--")
        lo = min(float(part.ci_lo.min()), 0, threshold)
        hi = max(float(part.ci_hi.max()), 0, threshold)
        span = hi-lo
        ax.set(xlim=(lo-.05*span, hi+.05*span), yticks=y, yticklabels=models,
               xlabel="Ours − comparator", title=title)
        ax.grid(axis="x", color="#E8ECEF", linewidth=.7)
    fig.tight_layout()
    save(fig, "fig_forest_paper", data)


def ablation_figure():
    source = pd.read_csv(FINAL / "ablation_contrasts.csv")
    components = [
        ("A1", "Spectral block"),
        ("A2", "SAM loss"),
        ("A3", "Cross-branch gate"),
    ]
    rows = []
    for model, component in components:
        for metric in ("psnr", "sam_deg"):
            row = source[(source.contrast == f"P0-{model}") & (source.metric == metric)].iloc[0]
            if metric == "sam_deg":
                benefit, lo, hi = -row.delta, -row.ci_hi, -row.ci_lo
            else:
                benefit, lo, hi = row.delta, row.ci_lo, row.ci_hi
            rows.append(dict(removed_model=model, component=component, metric=metric,
                             benefit=benefit, ci_lo=lo, ci_hi=hi,
                             ci_excludes_zero=bool(lo > 0 or hi < 0),
                             two_delta=.048410 if metric == "psnr" else .010906))
    data = pd.DataFrame(rows)
    fig, axes = plt.subplots(1, 2, figsize=(WIDTH, 3.0), sharey=True)
    y = np.arange(len(components))[::-1]
    for ax, metric, title, bounds, ticks in [
        (axes[0], "psnr", "(a) PSNR gain (dB) ↑", (-.05, .195), [-.05, 0, .05, .10, .15]),
        (axes[1], "sam_deg", "(b) SAM reduction (°) ↑", (-.012, .045), [-.01, 0, .01, .02, .03, .04]),
    ]:
        part = data[data.metric == metric].set_index("removed_model").loc[[m for m, _ in components]]
        ax.axvline(0, color="#65717B", linewidth=1, zorder=1)
        ax.axvline(part.two_delta.iloc[0], color="#ADB6BC", linewidth=1, linestyle="--", zorder=1)
        for position, (model, row) in zip(y, part.iterrows()):
            ax.axhline(position, color="#EDF0F2", linewidth=.7, zorder=0)
            ax.plot([row.ci_lo, row.ci_hi], [position, position], color="#97A2AA",
                    linewidth=2, solid_capstyle="round", zorder=2)
            ax.plot([row.ci_lo, row.ci_lo], [position-.08, position+.08], color="#97A2AA", linewidth=1)
            ax.plot([row.ci_hi, row.ci_hi], [position-.08, position+.08], color="#97A2AA", linewidth=1)
            ax.scatter(row.benefit, position, s=70, facecolor=PALETTE["Ours"] if row.ci_excludes_zero else "white",
                       edgecolor=PALETTE["Ours"], linewidth=1.6, zorder=4)
        ax.set(xlim=bounds, ylim=(-.55, 2.55), title=title, xticks=ticks)
        ax.grid(axis="x", color="#E6EBEE", linewidth=.7)
    axes[0].set_yticks(y, [name for _, name in components])
    axes[1].tick_params(axis="y", left=False, labelleft=False)
    fig.text(.5, .035, "Positive values favor Ours · bars: 95% CI · filled: CI excludes zero · dashed: 2δ",
             ha="center", fontsize=8)
    fig.tight_layout(rect=(0, .10, 1, 1), w_pad=2.0)
    save(fig, "fig_ablation_effect_paper", data)


def tables():
    repro = pd.read_csv(OUT / "repro_check.csv")
    accuracy = repro.pivot(index="model", columns="metric", values="cached_value").loc[ORDER].reset_index()
    accuracy = accuracy[["model", "psnr", "ssim", "sam_deg", "ergas", "ndvi_mae", "ndwi_mae"]]
    accuracy.to_csv(OUT / "paper_accuracy_table.csv", index=False)

    latency = pd.read_csv(OUT / "latency.csv")
    efficiency = latency[["model", "params", "gflops", "median_ms", "median_ms_run1", "median_ms_run2", "excluded"]].copy()
    efficiency["params_m"] = efficiency.params / 1e6
    efficiency = efficiency[["model", "params_m", "gflops", "median_ms", "median_ms_run1", "median_ms_run2", "excluded"]]
    efficiency = efficiency.set_index("model").loc[ORDER[1:]].reset_index()
    efficiency.to_csv(OUT / "paper_efficiency_table.csv", index=False)

    abl = pd.read_csv(FINAL / "ablation_table.csv")
    contrast = pd.read_csv(FINAL / "ablation_contrasts.csv")
    rows = []
    for model in ["A1", "A2", "A3"]:
        a = abl.set_index("model").loc[model]
        p = contrast[(contrast.contrast == f"P0-{model}") & (contrast.metric == "psnr")].iloc[0]
        s = contrast[(contrast.contrast == f"P0-{model}") & (contrast.metric == "sam_deg")].iloc[0]
        rows.append(dict(removed_model=model, params_m=a.params/1e6, gflops=a.macs*2/1e9,
                         psnr=a.psnr, sam_deg=a.sam_deg,
                         delta_psnr=p.delta, psnr_ci_lo=p.ci_lo, psnr_ci_hi=p.ci_hi,
                         delta_sam_deg=s.delta, sam_ci_lo=s.ci_lo, sam_ci_hi=s.ci_hi))
    p0 = abl.set_index("model").loc["P0"]
    rows.insert(0, dict(removed_model="P0", params_m=p0.params/1e6, gflops=p0.macs*2/1e9,
                        psnr=p0.psnr, sam_deg=p0.sam_deg,
                        delta_psnr=np.nan, psnr_ci_lo=np.nan, psnr_ci_hi=np.nan,
                        delta_sam_deg=np.nan, sam_ci_lo=np.nan, sam_ci_hi=np.nan))
    pd.DataFrame(rows).to_csv(OUT / "paper_ablation_table.csv", index=False)

    same_loss = pd.read_csv(FINAL / "comparison_contrasts.csv")
    same_loss = same_loss[same_loss.contrast == "A2-RCAN"][["metric", "delta", "ci_lo", "ci_hi"]]
    same_loss.to_csv(OUT / "paper_same_loss_control.csv", index=False)

    band = pd.read_csv(OUT / "per_band.csv")
    bc = pd.read_csv(OUT / "per_band_contrast.csv").set_index("band")
    band_rows = []
    for name in ["B2", "B3", "B4", "B8"]:
        ours = band[(band.band == name) & (band.model == "Ours")].iloc[0]
        rcan = band[(band.band == name) & (band.model == "RCAN")].iloc[0]
        c = bc.loc[name]
        band_rows.append(dict(band=name, ours_psnr=ours.psnr, rcan_psnr=rcan.psnr,
                              ours_rmse=ours.rmse, rcan_rmse=rcan.rmse,
                              delta_psnr=c.delta_psnr, ci_lo=c.ci_lo, ci_hi=c.ci_hi))
    pd.DataFrame(band_rows).to_csv(OUT / "paper_band_table.csv", index=False)

    ndvi = pd.read_csv(OUT / "ndvi_bins.csv")
    nc = pd.read_csv(OUT / "ndvi_bins_contrast.csv").set_index("bin")
    ndvi_rows = []
    for name in ["<0", "0–0.2", "0.2–0.4", "0.4–0.6", "≥0.6"]:
        ours = ndvi[(ndvi.bin == name) & (ndvi.model == "Ours")].iloc[0]
        rcan = ndvi[(ndvi.bin == name) & (ndvi.model == "RCAN")].iloc[0]
        c = nc.loc[name]
        ndvi_rows.append(dict(bin=name, pixel_count=int(ours.pixel_count), ours_ndvi_mae=ours.ndvi_mae,
                              rcan_ndvi_mae=rcan.ndvi_mae, delta=c.delta_ndvi_mae,
                              ci_lo=c.ci_lo, ci_hi=c.ci_hi))
    pd.DataFrame(ndvi_rows).to_csv(OUT / "paper_ndvi_bin_table.csv", index=False)

    group = pd.read_csv(OUT / "per_group.csv")
    group_rows = []
    for short_id, part in group.groupby("short_id", sort=False):
        by = part.set_index("model")
        group_rows.append(dict(group=short_id, patches=int(part.patch_count.iloc[0]),
                               ours_sam=by.loc["Ours", "sam_deg"], rcan_sam=by.loc["RCAN", "sam_deg"],
                               hat_sam=by.loc["HAT", "sam_deg"], sam_first=part.sam_first.iloc[0],
                               ours_psnr=by.loc["Ours", "psnr"], rcan_psnr=by.loc["RCAN", "psnr"],
                               psnr_first=part.psnr_first.iloc[0]))
    pd.DataFrame(group_rows).to_csv(OUT / "paper_group_table.csv", index=False)


def md_table(filename, formats):
    frame = pd.read_csv(OUT / filename)
    for column, fmt in formats.items():
        frame[column] = frame[column].map(lambda value: "—" if pd.isna(value) else format(value, fmt))
    return frame.to_markdown(index=False, disable_numparse=True)


def paper_summary():
    repro = pd.read_csv(OUT / "repro_check.csv")
    assert repro.passed.all() and len(repro) == 60
    acc = pd.read_csv(OUT / "paper_accuracy_table.csv").set_index("model")
    assert all(acc.loc["Ours", m] == acc[m].max() for m in ("psnr", "ssim"))
    assert all(acc.loc["Ours", m] == acc[m].min() for m in ("sam_deg", "ergas", "ndvi_mae", "ndwi_mae"))
    comparison = pd.read_csv(FINAL / "comparison_contrasts.csv")
    rcan = comparison[comparison.contrast == "P0-RCAN"].set_index("metric")
    same = comparison[comparison.contrast == "A2-RCAN"]
    assert all((same.ci_lo < 0) & (same.ci_hi > 0))
    p0_psnr = rcan.loc["psnr"]
    p0_sam = rcan.loc["sam_deg"]
    forest = pd.read_csv(OUT / "forest_data.csv")
    assert len(forest) == 16 and all((forest.ci_lo > 0) | (forest.ci_hi < 0))
    latency = pd.read_csv(OUT / "latency.csv").set_index("model")
    groups = pd.read_csv(OUT / "paper_group_table.csv")
    lines = [
        "# P0 논문용 그림·표 선별 및 근거",
        "",
        "## 논문의 핵심 주장 범위",
        "",
        f"- 현재 test 2,357패치·8그룹에서 Ours는 10종 중 6지표 모두 1위다. RCAN 대비 PSNR 차이 {p0_psnr.delta:+.5f} dB "
        f"(95% CI [{p0_psnr.ci_lo:+.5f}, {p0_psnr.ci_hi:+.5f}]), SAM 차이 {p0_sam.delta:+.5f}° "
        f"(95% CI [{p0_sam.ci_lo:+.5f}, {p0_sam.ci_hi:+.5f}])다. 8개 비교 모델 각각에 대한 PSNR·SAM CI도 모두 0을 배제한다. "
        f"RCAN 대비 차이는 사전 지정 2δ 기준의 각각 {p0_psnr.ratio_2d:.2f}배, {p0_sam.ratio_2d:.2f}배다.",
        f"- Ours 추론 중앙값은 {latency.loc['Ours','median_ms']:.3f} ms, RCAN은 {latency.loc['RCAN','median_ms']:.3f} ms로 "
        f"이 측정에서 Ours가 {latency.loc['RCAN','median_ms']/latency.loc['Ours','median_ms']:.2f}배 빠르다. "
        "EDSR은 Ours보다 빠르지만 정확도는 낮다. 이 정확도·지연시간 조합은 제안 모델 채택의 핵심 근거가 된다.",
        f"- 그룹별 1위는 Ours가 SAM {sum(groups.sam_first == 'Ours')}/8, PSNR {sum(groups.psnr_first == 'Ours')}/8이다. "
        "NARYN-2(31패치)에서는 두 지표 모두 1위가 아니다. 전체 그룹에서 항상 최고라고 표현하면 안 된다.",
        "- 절제에서 SpecBlock(A1)은 PSNR·SAM 모두 기여가 확인되고, SAM 손실(A2)은 SAM에서만 기여가 확인된다. "
        "CrossGate(A3)는 두 핵심 지표의 CI가 모두 0을 포함한다. 게이트의 필수성은 현재 결과로 입증되지 않는다.",
        "- 같은 L1 손실의 A2−RCAN 비교는 6지표 모두 95% CI가 0을 포함한다. "
        "따라서 손실 효과를 분리한 구조 단독 우월성은 주장하지 않는다. 한 분할·한 시드·8그룹의 결과이므로 "
        "외부 데이터와 반복 시드에 대한 일반화도 아직 검증되지 않았다. 표시한 CI는 다중 비교 보정을 하지 않았다.",
        "",
        "## 논문 그림 선정",
        "",
        "| 위치 | 그림 | 판단 근거 |",
        "|---|---|---|",
        "| 본문 | [비교 forest](fig_forest_paper.png) · [PDF](fig_forest_paper.pdf) | 8개 모델에 대한 PSNR·SAM 차이와 95% CI를 직접 보여준다. 가장 중요한 성능 근거. |",
        "| 본문 우선 | [절제 효과](fig_ablation_effect_paper.png) · [PDF](fig_ablation_effect_paper.pdf) | P0에서 요소를 제거했을 때의 PSNR 이득·SAM 감소량과 95% CI를 함께 보여준다. A1은 두 지표, A2는 SAM만 CI가 0을 배제하고 A3는 둘 다 포함한다. |",
        "| 본문 또는 지면 부족 시 효율 표 | [효율–SAM](fig_eff_sam_paper.png) · [PDF](fig_eff_sam_paper.pdf) | 동일 모델 행에 PFT를 포함한 SAM과 지연시간 실측값을 나란히 표기했다. |",
        "| 본문 또는 공간 부족 시 부록 | [경계 강도별 SAM](fig_edge_sam_paper.png) · [PDF](fig_edge_sam_paper.pdf) | Ours−RCAN ΔSAM 95% CI가 Q1–Q5 모두에서 0을 배제한다. 고경계에서만 좋아진다는 강한 주장은 피한다. |",
        "| 본문 | [그림 2(a)](fig2a_v2.png) · [PDF](fig2a_v2.pdf) | 미리 고정한 고경계 후보 236개 중 ΔSAM 중앙값 사례. 시각적 보조 증거. |",
        "| 부록 선택 | [그림 2(b)](fig2b_v2.png) · [PDF](fig2b_v2.pdf) | 개선 폭 최대 사례이므로 본문 근거로 쓰면 선택 편향 인상을 줄 수 있다. 선택 규칙과 함께 제시. |",
        "",
        "| 제외할 기존 그림 | 이유 · 더 나은 표현 |",
        "|---|---|",
        "| `fig_edge_sam_reduction` | 경계 SAM과 같은 정보를 Bicubic 기준 비율로 반복한다. |",
        "| `fig_eff_psnr` | 효율–SAM 그림과 축 구성·결론이 중복된다. PSNR은 주 결과 표와 forest로 충분하다. |",
        "| `fig_ndvi_bins` | 5구간 중 3구간에서 Ours−RCAN CI가 0을 포함한다. 막대 높이보다 구간별 수치·CI 표가 정확하다. |",
        "| `fig_ndvi_density` | 세 모델의 밀도 패턴이 비슷해 작은 오차 차이를 판독하기 어렵다. NDVI MAE 표를 쓴다. |",
        "| `fig_group_sam` | 장면 그룹은 순서가 없는 범주인데 선이 연속 추세처럼 보인다. 그룹별 승자와 수치 표를 쓴다. |",
        "",
        "파스텔 색상은 채택한 네 통계 그래프에만 적용했다. 그림 2의 원영상·오차 색 범위는 유지했다. "
        "색상 대응은 [paper_palette.json](paper_palette.json)에 있다.",
        "",
        "## 논문 표 1 · 주 성능 비교 (본문 필수)",
        "",
        "패치 평균. ↑ 클수록 좋음, ↓ 작을수록 좋음. 원자료: [paper_accuracy_table.csv](paper_accuracy_table.csv).",
        "",
        md_table("paper_accuracy_table.csv", {"psnr": ".3f", "ssim": ".4f", "sam_deg": ".4f", "ergas": ".4f", "ndvi_mae": ".5f", "ndwi_mae": ".5f"}),
        "",
        "## 논문 표 2 · 효율 (본문 필수)",
        "",
        "배치 1·FP32·64×64, RTX 3090. GFLOPs는 1 MAC = 2 FLOPs. "
        "PFT 지연시간은 본 실험에서 사용한 PyTorch 호환 구현의 실측값이다. "
        "THOP가 PFT 함수형 sparse matmul 연산을 누락할 수 있으므로 GFLOPs는 THOP 집계값으로 해석한다. "
        "GPU 고정 클럭 범위는 확인되지 않았으며 측정 중 관측 SM 클럭은 1410 MHz다. "
        "원자료: [paper_efficiency_table.csv](paper_efficiency_table.csv).",
        "",
        md_table("paper_efficiency_table.csv", {"params_m": ".2f", "gflops": ".1f", "median_ms": ".3f", "median_ms_run1": ".3f", "median_ms_run2": ".3f"}),
        "",
        "## 논문 표 3 · 단일 요소 절제 (본문 필수)",
        "",
        "Δ = P0−절제 모델. 괄호는 8그룹 클러스터 부트스트랩 95% CI. A1=SpecBlock 제거, A2=SAM 손실 제거, "
        "A3=CrossGate 제거. 원자료: [paper_ablation_table.csv](paper_ablation_table.csv).",
        "",
        md_table("paper_ablation_table.csv", {"params_m": ".2f", "gflops": ".1f", "psnr": ".3f", "sam_deg": ".4f",
                                             "delta_psnr": "+.4f", "psnr_ci_lo": "+.4f", "psnr_ci_hi": "+.4f",
                                             "delta_sam_deg": "+.4f", "sam_ci_lo": "+.4f", "sam_ci_hi": "+.4f"}),
        "",
        "## 논문 표 4 · 같은 손실의 A2−RCAN 대조 (본문 짧은 표 또는 본문 문장)",
        "",
        "두 모델 모두 L1 손실. Δ의 CI는 모든 지표에서 0을 포함한다. "
        "원자료: [paper_same_loss_control.csv](paper_same_loss_control.csv).",
        "",
        md_table("paper_same_loss_control.csv", {"delta": "+.5f", "ci_lo": "+.5f", "ci_hi": "+.5f"}),
        "",
        "## 부록 표 · 대역별 정확도",
        "",
        "B4·B8에서 Ours−RCAN PSNR CI는 0을 배제하지만 B2·B3에서는 포함한다. "
        "원자료: [paper_band_table.csv](paper_band_table.csv).",
        "",
        md_table("paper_band_table.csv", {"ours_psnr": ".3f", "rcan_psnr": ".3f", "ours_rmse": ".5f", "rcan_rmse": ".5f",
                                      "delta_psnr": "+.4f", "ci_lo": "+.4f", "ci_hi": "+.4f"}),
        "",
        "## 부록 표 · GT NDVI 구간별 오차",
        "",
        "<0 및 0.2–0.4 구간에서 Ours−RCAN CI는 0을 배제한다. 다른 구간은 포함한다. "
        "구간별 화소 수가 크게 다르므로 비율을 함께 해석한다. 원자료: [paper_ndvi_bin_table.csv](paper_ndvi_bin_table.csv).",
        "",
        md_table("paper_ndvi_bin_table.csv", {"ours_ndvi_mae": ".5f", "rcan_ndvi_mae": ".5f", "delta": "+.5f", "ci_lo": "+.5f", "ci_hi": "+.5f"}),
        "",
        "## 부록 표 · 장면 그룹별 재현성",
        "",
        "그룹 승자와 Ours·RCAN·HAT 수치. 원자료: [paper_group_table.csv](paper_group_table.csv).",
        "",
        md_table("paper_group_table.csv", {"ours_sam": ".4f", "rcan_sam": ".4f", "hat_sam": ".4f",
                                     "ours_psnr": ".3f", "rcan_psnr": ".3f"}),
        "",
        "## 원자료와 재현성",
        "",
        "- [repro_check.csv](repro_check.csv): 10종 × 6지표 = 60개 재현 확인 모두 통과.",
        "- [edge_bins_contrast.csv](edge_bins_contrast.csv): 경계 5분위별 Ours−RCAN/HAT CI.",
        "- [comparison_contrasts.csv](../p0_final/comparison_contrasts.csv): 8개 비교 모델의 6지표 대비 CI.",
        "- [fig_ablation_effect_paper.csv](fig_ablation_effect_paper.csv): P0−A1/A2/A3의 PSNR 및 부호를 반전한 SAM 감소량. 기존 [ablation_contrasts.csv](../p0_final/ablation_contrasts.csv)에서 작도용으로 변환했다.",
        "- [fig2_selection.md](../p0_final/figures/fig2_selection.md): 그림 2 패치 사전 선택 규칙과 후보 분포.",
    ]
    (OUT / "PAPER_SUMMARY.md").write_text("\n".join(lines) + "\n")


def main():
    setup()
    tables()
    edge_figure()
    efficiency_figure()
    forest_figure()
    ablation_figure()
    paper_summary()


if __name__ == "__main__":
    main()

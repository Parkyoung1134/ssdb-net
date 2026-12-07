# 논문용 그림 선별

최종 확인: 2026-11-16. 효율–SAM 그림에 PFT를 포함하고 지연시간 패널을 로그 축으로 표시했다.

수치 근거, 한계, 논문용 표는 [REPORT.md](REPORT.md)의 11절과 [PAPER_SUMMARY.md](PAPER_SUMMARY.md)에 정리했다. 채택한 네 통계 그래프만 파스텔 계열로 그렸다. PNG는 300 dpi, PDF의 텍스트·선·마커는 벡터다. 모델 색은 [paper_palette.json](paper_palette.json)을 따른다.

| 권장 위치 | 그림 | 이유 | 원자료 |
|---|---|---|---|
| 본문 우선 | [비교 forest PNG](fig_forest_paper.png) · [PDF](fig_forest_paper.pdf) | 8개 비교 모델 대비 PSNR·SAM 차이와 95% CI를 직접 보여준다. | [CSV](fig_forest_paper.csv) |
| 본문 우선 | [절제 효과 PNG](fig_ablation_effect_paper.png) · [PDF](fig_ablation_effect_paper.pdf) | 각 요소를 제거했을 때 PSNR 이득·SAM 감소량의 CI를 보여준다. A3의 불확실성도 숨기지 않는다. | [CSV](fig_ablation_effect_paper.csv) |
| 본문 또는 지면 부족 시 효율 표 | [효율–SAM PNG](fig_eff_sam_paper.png) · [PDF](fig_eff_sam_paper.pdf) | PFT를 포함한 모든 모델의 SAM과 추론 시간을 같은 행에 실측값으로 표기했다. | [CSV](fig_eff_sam_paper.csv) |
| 본문 또는 부록 | [경계 강도별 SAM PNG](fig_edge_sam_paper.png) · [PDF](fig_edge_sam_paper.pdf) | Ours−RCAN의 ΔSAM CI가 5개 경계 구간에서 모두 0을 배제한다. | [CSV](fig_edge_sam_paper.csv), [CI](edge_bins_contrast.csv) |
| 본문 | [그림 2(a) PNG](fig2a_v2.png) · [PDF](fig2a_v2.pdf) | 사전 규칙으로 정한 고경계 후보의 중앙값 사례. | [패치 지표](fig2_patch_metrics.csv), [선택 기록](../p0_final/figures/fig2_selection.md) |
| 부록 선택 | [그림 2(b) PNG](fig2b_v2.png) · [PDF](fig2b_v2.pdf) | 개선 폭 최대 사례라서 선택 규칙과 함께 부록에 두는 편이 정직하다. | [패치 지표](fig2_patch_metrics.csv) |

## 본문 반영 수치

- 그림 2(비교 forest)와 그림 5(절제 효과)의 점선은 지표별 `2δ`다. `δ`는 동일한 전체 시험 패치에서 `spda_l1`의 seed 42와 43 지표 평균 차이의 절댓값으로 정했다. PSNR `δ=0.02420481 dB` (`2δ=0.04840962 dB`), SAM `δ=0.00545318°` (`2δ=0.01090635°`). 원자료: [delta_noise.csv](../suformer_kci/full_test/delta_noise.csv).
- 그림 5의 라벨은 본문 용어인 `Spectral block`, `Cross-branch gate`를 사용한다.
- 그림 6의 Bicubic 경계 5분위 SAM은 Q1 `1.22215389°`, Q5 `2.38110678°`다. 본문의 약 `1.22°`, `2.38°`는 [edge_bins.csv](edge_bins.csv)를 소수 둘째 자리로 반올림한 값이다.
- `λ_SAM=0.03729561`은 100회 보정 실행의 평균 L1 `0.04212958`과 평균 SAM `0.28240310 rad`를 사용해 `0.25 × 평균 L1 / 평균 SAM`으로 정했다. 원자료: [phase3_lambda.json](../v7/phase3_lambda.json).

## 본문에서 빼는 그림

| 기존 그림 | 판단 | 대신 쓸 자료 |
|---|---|---|
| [경계 SAM 감소율](fig_edge_sam_reduction.png) | 경계별 SAM 그래프와 중복. | `fig_edge_sam_paper` |
| [효율–PSNR](fig_eff_psnr.png) | 효율–SAM 그래프와 중복. | 주 성능 표와 `fig_forest_paper` |
| [NDVI 구간 막대](fig_ndvi_bins.png) | Ours−RCAN 5구간 중 3구간 CI가 0을 포함해 작은 차이를 막대가 과장할 수 있다. | [NDVI 구간 표](paper_ndvi_bin_table.csv) |
| [NDVI 밀도](fig_ndvi_density.png) | 세 모델의 밀도 모양이 비슷해 작은 차이를 읽기 어렵다. | [주 성능 표](paper_accuracy_table.csv) |
| [그룹별 SAM 선 그래프](fig_group_sam.png) | 독립된 장면 그룹 사이를 잇는 선이 순서 있는 추세처럼 보인다. | [그룹별 표](paper_group_table.csv) |

기존 그림 파일은 재현 자료로 보존한다. 그림 2 영상과 오차 지도는 색 범위를 유지했다.

# 평가 자료

원 실험에서 `P0`·`Ours`로 기록한 모델이 SSDB-Net이다. 이 폴더의 그림과 수치는 기존 SAT 평가에서 복사했다. `p0_analysis`는 논문용으로 정리한 결과, `p0_final`은 최초 최종 평가 결과다.

## 그림과 대응 데이터

| 내용 | 그림 | 데이터 |
| --- | --- | --- |
| 모델 8종과 PSNR·SAM 차이 | [비교 그림](p0_analysis/fig_forest_paper.png) | [그림용 CSV](p0_analysis/fig_forest_paper.csv), [6지표 대비와 신뢰구간](p0_final/comparison_contrasts.csv) |
| 분광 블록·SAM 손실·게이트 절제 | [절제 그림](p0_analysis/fig_ablation_effect_paper.png) | [그림용 CSV](p0_analysis/fig_ablation_effect_paper.csv), [원 대비](p0_final/ablation_contrasts.csv) |
| 추론 시간과 SAM | [효율 그림](p0_analysis/fig_eff_sam_paper.png) | [그림용 CSV](p0_analysis/fig_eff_sam_paper.csv), [효율 표](p0_analysis/paper_efficiency_table.csv) |
| 경계 강도별 SAM | [경계 그림](p0_analysis/fig_edge_sam_paper.png) | [그림용 CSV](p0_analysis/fig_edge_sam_paper.csv), [구간별 대비](p0_analysis/edge_bins_contrast.csv) |
| 같은 패치의 영상·오차 비교 | [중앙값 사례](p0_analysis/fig2a_v2.png), [개선 폭 최대 사례](p0_analysis/fig2b_v2.png) | [그림별 CSV](p0_analysis/fig2a_v2.csv), [그림별 CSV](p0_analysis/fig2b_v2.csv), [패치 지표](p0_final/figures/fig2_patch_metrics.csv) |

그림의 PDF와 이전 배치·표현의 PNG도 각각 `p0_analysis/`와 `p0_final/figures/`에 보관했다. 원 보고서가 채택하거나 제외한 그림의 이유는 [FIGURES.md](p0_analysis/FIGURES.md)에 있다.

## 전체 비교 자료

- [주 성능 표](p0_analysis/paper_accuracy_table.csv): Bicubic, SSDB-Net, EDSR, RCAN, SwinIR, HAT, PFT, SSPSR, ESSAformer, MSDformer의 6지표 패치 평균. 원 파일의 모델 표기는 `Ours`다.
- [패치별 지표](p0_analysis/per_patch/): 위 10개 방법 각각의 시험 패치 2,357개 기록. 모델별 CSV는 동일한 패치 ID와 순서를 사용한다.
- [비교 모델 대비](p0_final/comparison_contrasts.csv): 모델 8종과의 6지표 차이, 8개 장면 그룹을 이용한 95% 신뢰구간.
- [절제 평가](p0_final/ablation_table.csv), [절제 대비](p0_final/ablation_contrasts.csv), [A1–A3 패치별 지표](p0_final/evaluations/).
- [논문용 표와 세부 분석](p0_analysis/PAPER_SUMMARY.md): 효율, 대역별 정확도, NDVI 구간, 장면 그룹별 결과. 각각의 CSV는 같은 폴더에 있다.

## 이미지 비교 패치

[후보 패치](p0_final/figures/fig2_candidate_edges.csv), [선택된 패치](p0_final/figures/fig2_selected_patches.csv), [선택·색상 범위 기록](p0_final/figures/fig2_selection.md)을 함께 보관했다. [selected_patch_arrays.npz](p0_final/figures/selected_patch_arrays.npz)에는 두 패치의 `lr`, `gt`, `Bicubic`, `EDSR`, `RCAN`, `SwinIR`, `HAT`, `Ours` 배열이 이 순서로 들어 있다. 배열은 `float32`, 밴드 순서는 B2·B3·B4·B8, 예측·정답 크기는 `(2, 4, 256, 256)`이다.

`p0_analysis/cache/patches.csv`는 전체 시험 패치의 순서와 그룹을 기록한다. 그림에 쓰인 두 패치만 배열로 추렸으며 전체 예측 캐시는 포함하지 않았다. 그래프의 집계 배열은 `p0_analysis/aggregates/`에 보관했다.

## 생성 코드

`source_scripts/`에는 원 SAT 프로젝트에서 사용한 평가·그림 생성 스크립트를 복사했다. 원래의 `scripts/` 경로와 SAT 데이터·모델 구현을 전제로 작성된 코드이므로, 이 폴더에서 독립적으로 실행하는 진입점은 아니다. 수치와 그림의 출처를 확인할 때 참고한다.

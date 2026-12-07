# SSDB-Net

**SEN2VENUS 4밴드 영상의 4× 초해상도 모델**

B2·B3·B4·B8 영상을 입력받아 공간 잔차 특징과 분광 특징을 함께 학습한다. 공유 잔차 블록 뒤에 공간·분광 분기를 두고 CrossGate로 두 분기의 정보를 교환한다. 최종 출력은 bicubic 확대 영상에 예측 잔차를 더해 만든다.

| PSNR ↑ | SSIM ↑ | SAM ↓ |
| :---: | :---: | :---: |
| **42.7115 dB** | **0.977164** | **1.2094°** |

<p align="center"><sub>SEN2VENUS 시험 분할 · 2,357개 패치 · 8개 장면 그룹 · 4× 확대</sub></p>

[정량 비교](#정량-비교) · [이미지 비교](#이미지-비교) · [평가 자료](#평가-자료) · [추론](#추론)

---

## 모델

192채널을 사용하며, 공유 ResBlock 8개, 공간 ResBlock 4개, 분광 SpecBlock 4개, CrossGate 2개로 구성된다. 두 분기를 합친 뒤 PixelShuffle로 두 번 확대한다.

| 단계 | 구성 |
| --- | --- |
| 특징 추출 | 3×3 convolution → 공유 ResBlock ×8 |
| 공간·분광 처리 | 공간 ResBlock ×4 · SpecBlock ×4 · CrossGate ×2 |
| 복원 | 특징 결합 → PixelShuffle ×2 → bicubic 잔차 연결 |

모델 구조는 [`model.py`](model.py), 학습 설정은 [`config.json`](config.json)에 있다.

## 정량 비교

시험 패치별 지표의 평균이다. PSNR·SSIM은 높을수록, SAM·ERGAS·NDVI MAE·NDWI MAE는 낮을수록 좋다. 표의 SSDB-Net은 원 실험에서 `P0` 또는 `Ours`로 기록된 모델이다.

| 모델 | PSNR ↑ | SSIM ↑ | SAM (°) ↓ | ERGAS ↓ | NDVI MAE ↓ | NDWI MAE ↓ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| **SSDB-Net** | **42.7115** | **0.977164** | **1.2094** | **1.7127** | **0.01868** | **0.01467** |
| Bicubic | 40.0220 | 0.955593 | 1.6023 | 2.2952 | 0.02613 | 0.01976 |
| EDSR | 42.4038 | 0.975489 | 1.2645 | 1.7760 | 0.01956 | 0.01542 |
| RCAN | 42.6558 | 0.976947 | 1.2265 | 1.7267 | 0.01893 | 0.01491 |
| SwinIR | 42.5126 | 0.976010 | 1.2400 | 1.7509 | 0.01930 | 0.01508 |
| HAT | 42.5224 | 0.976070 | 1.2285 | 1.7527 | 0.01913 | 0.01488 |
| PFT | 42.5091 | 0.975783 | 1.2349 | 1.7552 | 0.01926 | 0.01497 |
| SSPSR | 42.1807 | 0.974585 | 1.2838 | 1.8371 | 0.01990 | 0.01574 |
| ESSAformer | 41.8598 | 0.972484 | 1.3496 | 1.9196 | 0.02089 | 0.01654 |
| MSDformer | 41.3904 | 0.968722 | 1.4159 | 2.0410 | 0.02243 | 0.01742 |

**모델 8종 대비 PSNR·SAM 차이와 95% 신뢰구간**

![모델 8종 대비 PSNR·SAM 차이와 신뢰구간](evaluation/p0_analysis/fig_forest_paper.png)

수치 원본은 [전체 비교표](results/comparison_table.csv)와 [모델별 패치 지표](evaluation/p0_analysis/per_patch/)에 있다. [비교 모델별 6지표 차이와 신뢰구간](evaluation/p0_final/comparison_contrasts.csv), [절제 결과](evaluation/p0_final/ablation_table.csv)도 함께 보관했다.

## 이미지 비교

같은 시험 패치에서 Bicubic, EDSR, RCAN, SwinIR, HAT, SSDB-Net, 정답 영상(GT)을 비교했다. 그림의 열은 모델, 행은 RGB·위색 영상·64×64 확대 영역·화소별 SAM 오차·NDVI 절대 오차다. 그림 속 `Ours`는 SSDB-Net을 가리킨다.

![같은 시험 패치의 초해상도 복원 영상과 오차 비교](evaluation/p0_analysis/fig2a_v2.png)

*그림 2(a): B8 경계 강도 상위 10%인 236개 패치 중 SSDB-Net과 RCAN의 SAM 차이가 중앙값에 가까운 사례.*

[그림 2(b)](evaluation/p0_analysis/fig2b_v2.png)는 다른 장면 그룹에서 SAM 개선 폭이 가장 큰 사례다. 선택 규칙과 패치 ID는 [선택 기록](evaluation/p0_final/figures/fig2_selection.md), 그림 아래 수치는 [패치별 지표](evaluation/p0_final/figures/fig2_patch_metrics.csv)에서 확인할 수 있다. 그림 2(b)는 개선 폭에 따라 선택했으므로 전체 성능은 위의 시험 분할 평균으로 비교한다.

## 평가 자료

| 자료 | 위치 |
| --- | --- |
| 체크포인트 | [`checkpoints/best.pt`](checkpoints/best.pt) · 검증 PSNR 기준 27,000 step |
| 정량 비교 | [전체 비교표](results/comparison_table.csv) · [패치별 지표 10종](evaluation/p0_analysis/per_patch/) |
| 정성 비교 | [논문용 그림·PDF·그림용 CSV](evaluation/p0_analysis/) · [원본 그림과 선택 기록](evaluation/p0_final/figures/) |
| 통계·절제 | [비교 대비](evaluation/p0_final/comparison_contrasts.csv) · [절제 대비](evaluation/p0_final/ablation_contrasts.csv) |
| 전체 목록 | [평가 자료 안내](evaluation/README.md) |

원래 그림, 논문용 수정본, 대응 CSV, 10개 방법의 패치별 평가값을 함께 보관했다. 이미지 비교에 사용한 두 패치의 입력·정답·모델별 예측 배열도 [`selected_patch_arrays.npz`](evaluation/p0_final/figures/selected_patch_arrays.npz)에 있다.

## 추론

PyTorch와 NumPy가 필요하다. 입력은 `float32` NumPy 배열이며, 밴드 순서는 **B2, B3, B4, B8**, 값 범위는 **[0, 1]**이다.

```bash
python predict.py input.npy output.npy
```

입력 모양은 `(4, H, W)` 또는 `(N, 4, H, W)`이다. 출력의 높이와 너비는 각각 4배다. 파일에는 예측값을 그대로 저장하므로 지표를 계산할 때는 원 평가와 같이 값을 `[0, 1]`로 제한해야 한다.

## 학습과 출처

이 저장소의 체크포인트와 평가는 기존 실험에서 가져왔다. 이 저장소를 정리하면서 새로 학습하거나 평가하지 않았다. 원 실험은 SAT 프로젝트의 PyTorch 학습 코드로 진행했고, `train.py`는 SAT의 `scformer_lab` 데이터셋·지표 구현과 `data/sen2venus` 분할 파일이 있어야 실행할 수 있다. 학습 조건은 [`config.json`](config.json)에 정리했다.

원 기록의 모델 식별자는 `M1_192`, 최종 평가 식별자는 `P0`다. 원 실험의 모델·학습·평가 기록은 SAT 프로젝트의 `scformer_lab/models/mddnet.py`, `results/mddnet_m_ablation/runs/M1_192/`, `results/p0_final/`에 있다.

체크포인트 SHA-256: `5a0aea703a40e44cc4fe0d2616395258252520b338f8288ac73866661467bcfe`

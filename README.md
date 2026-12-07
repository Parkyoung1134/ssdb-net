# SSDB-Net

SEN2VENUS의 B2·B3·B4·B8 네 밴드를 4배 확대하는 모델이다. 공유 잔차 블록 뒤에 공간 잔차 분기와 분광 블록 분기를 두고, 두 단계에서 CrossGate로 특징을 교환한다. 출력은 bicubic 보간 결과에 예측 잔차를 더한다.

## 구성

| 파일 | 내용 |
| --- | --- |
| `model.py` | 모델 구조와 학습용 분광각 손실 |
| `train.py` | 기존 SEN2VENUS 분할을 이용한 학습 진입점 |
| `predict.py` | 저장된 체크포인트로 NumPy 배열 추론 |
| `checkpoints/best.pt` | 검증 PSNR이 가장 높았던 27,000 step 가중치 |
| `results/per_patch_metrics.csv` | 원 실험의 시험 패치별 평가값 |
| `results/ablation_table.csv` | 분광 블록·손실·게이트 절제 결과 |
| `results/rank_table.csv` | 비교 모델별 지표 순위 |

모델은 192채널, 공유 ResBlock 8개, 공간 ResBlock 4개, SpecBlock 4개, CrossGate 2개로 이루어진다. 학습 조건은 `config.json`에 정리했다.

## 결과

SEN2VENUS 시험 분할 2,357패치·8그룹에서 PSNR 42.7115 dB, SSIM 0.977164, SAM 1.20942°였다. 이 실험의 비교 모델 8개 가운데 PSNR과 SAM이 모두 가장 좋았다. 분광 블록을 제거한 A1은 PSNR 42.6052 dB, SAM 1.23110°였다. 수치는 원 실험의 P0 평가 결과 기준이다.

## 추론

PyTorch와 NumPy가 필요하다. 입력은 `[0, 1]` 범위의 `float32` NumPy 배열이며 밴드 순서는 B2, B3, B4, B8이다.

```bash
cd SSDB-Net
python predict.py input.npy output.npy
```

입력 크기는 `(4, H, W)` 또는 `(N, 4, H, W)`이고 출력 높이와 너비는 각각 4배다. 예측값은 그대로 저장하므로, 지표 계산 시에는 원 실험처럼 `[0, 1]`로 제한해야 한다.

## 학습

`train.py`는 상위 프로젝트의 `scformer_lab.datasets.sen2venus_dataset`과 `data/sen2venus` 분할 파일을 사용한다. 학습에는 해당 데이터셋, PyTorch, NumPy, rasterio, SciPy, scikit-image가 필요하다.

```bash
cd SSDB-Net
python train.py --device cuda
```

새 가중치는 `runs/train/`에 저장된다. 30,000 step, 배치 8, L1 + 0.03729560936303297 × SAM 손실, AdamW, cosine 학습률, 1,000 step마다 val100 PSNR 평가를 사용한다. 학습을 다시 실행하면 장치와 라이브러리 버전에 따라 선택 시점과 수치가 달라질 수 있다.

## 원 실험 위치

원 실험에서는 이 구조를 `MDDNet M1_192`로 기록했다. 아래 경로는 결과 확인을 위해 원래 이름 그대로 표기한다.

- 모델: `../scformer_lab/models/mddnet.py`의 `M1`, 192채널
- 학습 기록: `../results/mddnet_m_ablation/runs/M1_192/`
- 시험 결과: `../results/mddnet_m_ablation/evaluations/M1_192_5a0aea703a40/`
- 비교·절제 결과: `../results/p0_final/REPORT.md`

체크포인트 SHA-256: `5a0aea703a40e44cc4fe0d2616395258252520b338f8288ac73866661467bcfe`

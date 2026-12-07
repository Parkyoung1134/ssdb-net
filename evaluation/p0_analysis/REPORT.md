# P0 Additional Analysis Report

## 1. Reproduction check

| model      | metric   |   cached_value |   table3_value |   absolute_diff |   relative_diff |   tolerance | criterion   | passed   |
|:-----------|:---------|---------------:|---------------:|----------------:|----------------:|------------:|:------------|:---------|
| Bicubic    | psnr     |     40.022     |     40.022     |     8.09227e-09 |     2.02195e-10 |      0.001  | absolute    | True     |
| Bicubic    | ssim     |      0.955593  |      0.955593  |     0           |     0           |      0.0001 | relative    | True     |
| Bicubic    | sam_deg  |      1.60233   |      1.60233   |     0           |     0           |      0.0001 | absolute    | True     |
| Bicubic    | ergas    |      2.29522   |      2.29522   |     0           |     0           |      0.0001 | relative    | True     |
| Bicubic    | ndvi_mae |      0.0261347 |      0.0261347 |     4.85723e-17 |     1.85853e-15 |      0.0001 | relative    | True     |
| Bicubic    | ndwi_mae |      0.0197621 |      0.0197621 |     4.85723e-17 |     2.45784e-15 |      0.0001 | relative    | True     |
| EDSR       | psnr     |     42.4038    |     42.4038    |     0           |     0           |      0.001  | absolute    | True     |
| EDSR       | ssim     |      0.975489  |      0.975489  |     0           |     0           |      0.0001 | relative    | True     |
| EDSR       | sam_deg  |      1.26452   |      1.26452   |     0           |     0           |      0.0001 | absolute    | True     |
| EDSR       | ergas    |      1.77603   |      1.77603   |     0           |     0           |      0.0001 | relative    | True     |
| EDSR       | ndvi_mae |      0.0195555 |      0.0195555 |     4.85723e-17 |     2.48382e-15 |      0.0001 | relative    | True     |
| EDSR       | ndwi_mae |      0.015425  |      0.015425  |     4.85723e-17 |     3.14894e-15 |      0.0001 | relative    | True     |
| RCAN       | psnr     |     42.6558    |     42.6558    |     0           |     0           |      0.001  | absolute    | True     |
| RCAN       | ssim     |      0.976947  |      0.976947  |     1.11022e-16 |     1.13642e-16 |      0.0001 | relative    | True     |
| RCAN       | sam_deg  |      1.22654   |      1.22654   |     0           |     0           |      0.0001 | absolute    | True     |
| RCAN       | ergas    |      1.72671   |      1.72671   |     0           |     0           |      0.0001 | relative    | True     |
| RCAN       | ndvi_mae |      0.0189277 |      0.0189277 |     4.85723e-17 |     2.56621e-15 |      0.0001 | relative    | True     |
| RCAN       | ndwi_mae |      0.0149055 |      0.0149055 |     4.85723e-17 |     3.25867e-15 |      0.0001 | relative    | True     |
| SwinIR     | psnr     |     42.5126    |     42.5126    |     0           |     0           |      0.001  | absolute    | True     |
| SwinIR     | ssim     |      0.97601   |      0.97601   |     0           |     0           |      0.0001 | relative    | True     |
| SwinIR     | sam_deg  |      1.23996   |      1.23996   |     0           |     0           |      0.0001 | absolute    | True     |
| SwinIR     | ergas    |      1.75088   |      1.75088   |     0           |     0           |      0.0001 | relative    | True     |
| SwinIR     | ndvi_mae |      0.0192951 |      0.0192951 |     4.85723e-17 |     2.51734e-15 |      0.0001 | relative    | True     |
| SwinIR     | ndwi_mae |      0.0150754 |      0.0150754 |     4.68375e-17 |     3.10688e-15 |      0.0001 | relative    | True     |
| HAT        | psnr     |     42.5224    |     42.5224    |     0           |     0           |      0.001  | absolute    | True     |
| HAT        | ssim     |      0.97607   |      0.97607   |     0           |     0           |      0.0001 | relative    | True     |
| HAT        | sam_deg  |      1.22853   |      1.22853   |     0           |     0           |      0.0001 | absolute    | True     |
| HAT        | ergas    |      1.75272   |      1.75272   |     0           |     0           |      0.0001 | relative    | True     |
| HAT        | ndvi_mae |      0.0191325 |      0.0191325 |     4.85723e-17 |     2.53873e-15 |      0.0001 | relative    | True     |
| HAT        | ndwi_mae |      0.0148761 |      0.0148761 |     4.85723e-17 |     3.26512e-15 |      0.0001 | relative    | True     |
| PFT        | psnr     |     42.5091    |     42.5091    |     0           |     0           |      0.001  | absolute    | True     |
| PFT        | ssim     |      0.975783  |      0.975783  |     0           |     0           |      0.0001 | relative    | True     |
| PFT        | sam_deg  |      1.23488   |      1.23488   |     0           |     0           |      0.0001 | absolute    | True     |
| PFT        | ergas    |      1.75519   |      1.75519   |     0           |     0           |      0.0001 | relative    | True     |
| PFT        | ndvi_mae |      0.019263  |      0.019263  |     4.85723e-17 |     2.52153e-15 |      0.0001 | relative    | True     |
| PFT        | ndwi_mae |      0.0149678 |      0.0149678 |     4.85723e-17 |     3.24511e-15 |      0.0001 | relative    | True     |
| SSPSR      | psnr     |     42.1807    |     42.1807    |     0           |     0           |      0.001  | absolute    | True     |
| SSPSR      | ssim     |      0.974585  |      0.974585  |     0           |     0           |      0.0001 | relative    | True     |
| SSPSR      | sam_deg  |      1.28381   |      1.28381   |     0           |     0           |      0.0001 | absolute    | True     |
| SSPSR      | ergas    |      1.83714   |      1.83714   |     0           |     0           |      0.0001 | relative    | True     |
| SSPSR      | ndvi_mae |      0.0199029 |      0.0199029 |     4.85723e-17 |     2.44046e-15 |      0.0001 | relative    | True     |
| SSPSR      | ndwi_mae |      0.0157408 |      0.0157408 |     4.51028e-17 |     2.86535e-15 |      0.0001 | relative    | True     |
| ESSAformer | psnr     |     41.8598    |     41.8598    |     0           |     0           |      0.001  | absolute    | True     |
| ESSAformer | ssim     |      0.972484  |      0.972484  |     0           |     0           |      0.0001 | relative    | True     |
| ESSAformer | sam_deg  |      1.34962   |      1.34962   |     0           |     0           |      0.0001 | absolute    | True     |
| ESSAformer | ergas    |      1.91965   |      1.91965   |     0           |     0           |      0.0001 | relative    | True     |
| ESSAformer | ndvi_mae |      0.0208893 |      0.0208893 |     4.85723e-17 |     2.32522e-15 |      0.0001 | relative    | True     |
| ESSAformer | ndwi_mae |      0.0165393 |      0.0165393 |     4.85723e-17 |     2.93677e-15 |      0.0001 | relative    | True     |
| MSDformer  | psnr     |     41.3904    |     41.3904    |     0           |     0           |      0.001  | absolute    | True     |
| MSDformer  | ssim     |      0.968722  |      0.968722  |     0           |     0           |      0.0001 | relative    | True     |
| MSDformer  | sam_deg  |      1.41595   |      1.41595   |     0           |     0           |      0.0001 | absolute    | True     |
| MSDformer  | ergas    |      2.04104   |      2.04104   |     0           |     0           |      0.0001 | relative    | True     |
| MSDformer  | ndvi_mae |      0.0224265 |      0.0224265 |     4.85723e-17 |     2.16584e-15 |      0.0001 | relative    | True     |
| MSDformer  | ndwi_mae |      0.0174156 |      0.0174156 |     4.85723e-17 |     2.78901e-15 |      0.0001 | relative    | True     |
| Ours       | psnr     |     42.7115    |     42.7115    |     0           |     0           |      0.001  | absolute    | True     |
| Ours       | ssim     |      0.977164  |      0.977164  |     0           |     0           |      0.0001 | relative    | True     |
| Ours       | sam_deg  |      1.20942   |      1.20942   |     0           |     0           |      0.0001 | absolute    | True     |
| Ours       | ergas    |      1.71275   |      1.71275   |     0           |     0           |      0.0001 | relative    | True     |
| Ours       | ndvi_mae |      0.018682  |      0.018682  |     4.85723e-17 |     2.59995e-15 |      0.0001 | relative    | True     |
| Ours       | ndwi_mae |      0.0146721 |      0.0146721 |     4.85723e-17 |     3.31052e-15 |      0.0001 | relative    | True     |

## 2. Latency

| model      |   params |    gflops |   median_ms_run1 |   median_ms_run2 |   median_ms |   mean_ms |   median_gap_ms | excluded   | gpu                     |   sm_clock_mhz |   batch_size | precision   |   warmup |   iterations_per_round |
|:-----------|---------:|----------:|-----------------:|-----------------:|------------:|----------:|----------------:|:-----------|:------------------------|---------------:|-------------:|:------------|---------:|-----------------------:|
| HAT        | 20774704 |  172.905  |         63.1937  |         61.632   |    62.4128  |  62.496   |        1.56166  | False      | NVIDIA GeForce RTX 3090 |           1410 |            1 | FP32        |       20 |                    100 |
| EDSR       |  1518724 |   16.3263 |          1.64454 |          1.64653 |     1.64554 |   1.64575 |        0.001984 | False      | NVIDIA GeForce RTX 3090 |           1410 |            1 | FP32        |       20 |                    100 |
| MSDformer  | 12666872 |  169.586  |         30.4758  |         29.8783  |    30.177   |  30.3543  |        0.597505 | False      | NVIDIA GeForce RTX 3090 |           1410 |            1 | FP32        |       20 |                    100 |
| SwinIR     | 11902396 |  101.181  |         33.0747  |         32.7475  |    32.9111  |  33.6879  |        0.327217 | False      | NVIDIA GeForce RTX 3090 |           1410 |            1 | FP32        |       20 |                    100 |
| PFT        | 19773976 |  159.676  |        685.735   |        684.699   |   685.217   | 687.324   |        1.0368   | False      | NVIDIA GeForce RTX 3090 |           1410 |            1 | FP32        |       20 |                    100 |
| ESSAformer | 11069316 | 1574.73   |        102.285   |        104.123   |   103.204   | 103.005   |        1.83859  | False      | NVIDIA GeForce RTX 3090 |           1410 |            1 | FP32        |       20 |                    100 |
| RCAN       | 15593508 |  130.584  |         22.6483  |         22.9458  |    22.797   |  22.89    |        0.297456 | False      | NVIDIA GeForce RTX 3090 |           1410 |            1 | FP32        |       20 |                    100 |
| SSPSR      | 12679526 |  364.106  |         25.428   |         26.0091  |    25.7185  |  25.6667  |        0.581152 | False      | NVIDIA GeForce RTX 3090 |           1410 |            1 | FP32        |       20 |                    100 |
| Ours       | 12409924 |  134.449  |          8.99226 |          9.12282 |     9.05754 |   9.04542 |        0.13056  | False      | NVIDIA GeForce RTX 3090 |           1410 |            1 | FP32        |       20 |                    100 |

## 3. Edge-strength quintiles

| model      | bin   |        lower |       upper |   pixel_count |   sam_valid_count |   sam_excluded_count |   sam_deg |   ndvi_mae |
|:-----------|:------|-------------:|------------:|--------------:|------------------:|---------------------:|----------:|-----------:|
| Bicubic    | Q1    | -inf         |   0.021496  |      30893442 |          30893436 |                    6 |   1.22215 |  0.0184701 |
| Bicubic    | Q2    |    0.021496  |   0.0369164 |      30893789 |          30893789 |                    0 |   1.29313 |  0.0199142 |
| Bicubic    | Q3    |    0.0369164 |   0.0588682 |      30893779 |          30893779 |                    0 |   1.43298 |  0.0228418 |
| Bicubic    | Q4    |    0.0588682 |   0.1032    |      30893664 |          30893664 |                    0 |   1.68225 |  0.0279676 |
| Bicubic    | Q5    |    0.1032    | inf         |      30893678 |          30893678 |                    0 |   2.38111 |  0.0414798 |
| EDSR       | Q1    | -inf         |   0.021496  |      30893442 |          30893439 |                    3 |   1.05192 |  0.0152733 |
| EDSR       | Q2    |    0.021496  |   0.0369164 |      30893789 |          30893788 |                    1 |   1.09572 |  0.0161641 |
| EDSR       | Q3    |    0.0369164 |   0.0588682 |      30893779 |          30893779 |                    0 |   1.17595 |  0.0178556 |
| EDSR       | Q4    |    0.0588682 |   0.1032    |      30893664 |          30893662 |                    2 |   1.31189 |  0.0206797 |
| EDSR       | Q5    |    0.1032    | inf         |      30893678 |          30893677 |                    1 |   1.6871  |  0.0278046 |
| RCAN       | Q1    | -inf         |   0.021496  |      30893442 |          30893442 |                    0 |   1.0269  |  0.0149134 |
| RCAN       | Q2    |    0.021496  |   0.0369164 |      30893789 |          30893789 |                    0 |   1.06855 |  0.0157612 |
| RCAN       | Q3    |    0.0369164 |   0.0588682 |      30893779 |          30893779 |                    0 |   1.14515 |  0.0173726 |
| RCAN       | Q4    |    0.0588682 |   0.1032    |      30893664 |          30893664 |                    0 |   1.2728  |  0.0200195 |
| RCAN       | Q5    |    0.1032    | inf         |      30893678 |          30893678 |                    0 |   1.61932 |  0.0265716 |
| SwinIR     | Q1    | -inf         |   0.021496  |      30893442 |          30893441 |                    1 |   1.02896 |  0.0150844 |
| SwinIR     | Q2    |    0.021496  |   0.0369164 |      30893789 |          30893787 |                    2 |   1.0709  |  0.0159246 |
| SwinIR     | Q3    |    0.0369164 |   0.0588682 |      30893779 |          30893779 |                    0 |   1.15153 |  0.017611  |
| SwinIR     | Q4    |    0.0588682 |   0.1032    |      30893664 |          30893664 |                    0 |   1.28758 |  0.0204111 |
| SwinIR     | Q5    |    0.1032    | inf         |      30893678 |          30893678 |                    0 |   1.66083 |  0.0274443 |
| HAT        | Q1    | -inf         |   0.021496  |      30893442 |          30893441 |                    1 |   1.01702 |  0.0149194 |
| HAT        | Q2    |    0.021496  |   0.0369164 |      30893789 |          30893788 |                    1 |   1.05975 |  0.0157802 |
| HAT        | Q3    |    0.0369164 |   0.0588682 |      30893779 |          30893779 |                    0 |   1.14014 |  0.0174585 |
| HAT        | Q4    |    0.0588682 |   0.1032    |      30893664 |          30893664 |                    0 |   1.27603 |  0.0202499 |
| HAT        | Q5    |    0.1032    | inf         |      30893678 |          30893678 |                    0 |   1.64972 |  0.0272543 |
| PFT        | Q1    | -inf         |   0.021496  |      30893442 |          30893419 |                   23 |   1.01931 |  0.0149968 |
| PFT        | Q2    |    0.021496  |   0.0369164 |      30893789 |          30893785 |                    4 |   1.06344 |  0.015866  |
| PFT        | Q3    |    0.0369164 |   0.0588682 |      30893779 |          30893777 |                    2 |   1.14569 |  0.0175631 |
| PFT        | Q4    |    0.0588682 |   0.1032    |      30893664 |          30893664 |                    0 |   1.28361 |  0.0203826 |
| PFT        | Q5    |    0.1032    | inf         |      30893678 |          30893678 |                    0 |   1.66224 |  0.0275064 |
| SSPSR      | Q1    | -inf         |   0.021496  |      30893442 |          30893442 |                    0 |   1.06705 |  0.0155011 |
| SSPSR      | Q2    |    0.021496  |   0.0369164 |      30893789 |          30893789 |                    0 |   1.10952 |  0.0163676 |
| SSPSR      | Q3    |    0.0369164 |   0.0588682 |      30893779 |          30893779 |                    0 |   1.19113 |  0.0181058 |
| SSPSR      | Q4    |    0.0588682 |   0.1032    |      30893664 |          30893664 |                    0 |   1.33151 |  0.021045  |
| SSPSR      | Q5    |    0.1032    | inf         |      30893678 |          30893678 |                    0 |   1.71984 |  0.0284952 |
| ESSAformer | Q1    | -inf         |   0.021496  |      30893442 |          30893422 |                   20 |   1.1137  |  0.0162066 |
| ESSAformer | Q2    |    0.021496  |   0.0369164 |      30893789 |          30893784 |                    5 |   1.15558 |  0.0169999 |
| ESSAformer | Q3    |    0.0369164 |   0.0588682 |      30893779 |          30893772 |                    7 |   1.24502 |  0.0188504 |
| ESSAformer | Q4    |    0.0588682 |   0.1032    |      30893664 |          30893658 |                    6 |   1.39995 |  0.0220458 |
| ESSAformer | Q5    |    0.1032    | inf         |      30893678 |          30893662 |                   16 |   1.83371 |  0.0303437 |
| MSDformer  | Q1    | -inf         |   0.021496  |      30893442 |          30893422 |                   20 |   1.14736 |  0.0170704 |
| MSDformer  | Q2    |    0.021496  |   0.0369164 |      30893789 |          30893777 |                   12 |   1.19052 |  0.0179123 |
| MSDformer  | Q3    |    0.0369164 |   0.0588682 |      30893779 |          30893766 |                   13 |   1.2887  |  0.0199598 |
| MSDformer  | Q4    |    0.0588682 |   0.1032    |      30893664 |          30893650 |                   14 |   1.46622 |  0.0236113 |
| MSDformer  | Q5    |    0.1032    | inf         |      30893678 |          30893661 |                   17 |   1.9867  |  0.0335789 |
| Ours       | Q1    | -inf         |   0.021496  |      30893442 |          30893442 |                    0 |   1.00998 |  0.0146658 |
| Ours       | Q2    |    0.021496  |   0.0369164 |      30893789 |          30893789 |                    0 |   1.05272 |  0.0155255 |
| Ours       | Q3    |    0.0369164 |   0.0588682 |      30893779 |          30893779 |                    0 |   1.12879 |  0.0171327 |
| Ours       | Q4    |    0.0588682 |   0.1032    |      30893664 |          30893664 |                    0 |   1.25536 |  0.0197745 |
| Ours       | Q5    |    0.1032    | inf         |      30893678 |          30893678 |                    0 |   1.60025 |  0.0263114 |

| bin   | contrast   |   delta_sam_deg |      ci_lo |       ci_hi |
|:------|:-----------|----------------:|-----------:|------------:|
| Q1    | Ours-RCAN  |     -0.0169219  | -0.0303444 | -0.00559868 |
| Q1    | Ours-HAT   |     -0.00703849 | -0.0138235 |  0.00188845 |
| Q2    | Ours-RCAN  |     -0.0158356  | -0.0283475 | -0.00561828 |
| Q2    | Ours-HAT   |     -0.00702958 | -0.0143669 |  0.00262339 |
| Q3    | Ours-RCAN  |     -0.0163555  | -0.0286102 | -0.00727088 |
| Q3    | Ours-HAT   |     -0.0113432  | -0.0179647 | -0.00158639 |
| Q4    | Ours-RCAN  |     -0.0174392  | -0.0304037 | -0.00870061 |
| Q4    | Ours-HAT   |     -0.0206706  | -0.0257593 | -0.0115568  |
| Q5    | Ours-RCAN  |     -0.0190659  | -0.0353619 | -0.00809654 |
| Q5    | Ours-HAT   |     -0.0494618  | -0.0533999 | -0.0427836  |

## 4. Per-band accuracy

| model      | band   |   pixel_count |    psnr |       rmse | first   | second   |
|:-----------|:-------|--------------:|--------:|-----------:|:--------|:---------|
| Bicubic    | B2     |     154468352 | 43.4196 | 0.00674562 | Ours    | RCAN     |
| Bicubic    | B3     |     154468352 | 42.5055 | 0.00749421 | Ours    | RCAN     |
| Bicubic    | B4     |     154468352 | 39.434  | 0.0106733  | Ours    | RCAN     |
| Bicubic    | B8     |     154468352 | 36.2969 | 0.0153163  | Ours    | RCAN     |
| EDSR       | B2     |     154468352 | 45.2407 | 0.00546969 | Ours    | RCAN     |
| EDSR       | B3     |     154468352 | 44.4974 | 0.00595843 | Ours    | RCAN     |
| EDSR       | B4     |     154468352 | 41.9097 | 0.0080263  | Ours    | RCAN     |
| EDSR       | B8     |     154468352 | 38.4132 | 0.0120043  | Ours    | RCAN     |
| RCAN       | B2     |     154468352 | 45.4761 | 0.00532345 | Ours    | RCAN     |
| RCAN       | B3     |     154468352 | 44.7328 | 0.00579907 | Ours    | RCAN     |
| RCAN       | B4     |     154468352 | 42.1733 | 0.00778634 | Ours    | RCAN     |
| RCAN       | B8     |     154468352 | 38.6262 | 0.0117136  | Ours    | RCAN     |
| SwinIR     | B2     |     154468352 | 45.4054 | 0.00536698 | Ours    | RCAN     |
| SwinIR     | B3     |     154468352 | 44.6321 | 0.00586671 | Ours    | RCAN     |
| SwinIR     | B4     |     154468352 | 41.9994 | 0.00794383 | Ours    | RCAN     |
| SwinIR     | B8     |     154468352 | 38.5166 | 0.0118623  | Ours    | RCAN     |
| HAT        | B2     |     154468352 | 45.4082 | 0.00536527 | Ours    | RCAN     |
| HAT        | B3     |     154468352 | 44.6276 | 0.00586975 | Ours    | RCAN     |
| HAT        | B4     |     154468352 | 42.0073 | 0.0079366  | Ours    | RCAN     |
| HAT        | B8     |     154468352 | 38.5146 | 0.0118651  | Ours    | RCAN     |
| PFT        | B2     |     154468352 | 45.4114 | 0.00536324 | Ours    | RCAN     |
| PFT        | B3     |     154468352 | 44.6235 | 0.00587255 | Ours    | RCAN     |
| PFT        | B4     |     154468352 | 41.9887 | 0.00795367 | Ours    | RCAN     |
| PFT        | B8     |     154468352 | 38.5099 | 0.0118716  | Ours    | RCAN     |
| SSPSR      | B2     |     154468352 | 44.8869 | 0.0056971  | Ours    | RCAN     |
| SSPSR      | B3     |     154468352 | 44.1071 | 0.00623226 | Ours    | RCAN     |
| SSPSR      | B4     |     154468352 | 41.5348 | 0.00838031 | Ours    | RCAN     |
| SSPSR      | B8     |     154468352 | 38.2132 | 0.012284   | Ours    | RCAN     |
| ESSAformer | B2     |     154468352 | 44.5196 | 0.00594321 | Ours    | RCAN     |
| ESSAformer | B3     |     154468352 | 43.7995 | 0.00645694 | Ours    | RCAN     |
| ESSAformer | B4     |     154468352 | 41.1823 | 0.00872737 | Ours    | RCAN     |
| ESSAformer | B8     |     154468352 | 38.0026 | 0.0125855  | Ours    | RCAN     |
| MSDformer  | B2     |     154468352 | 44.1343 | 0.0062128  | Ours    | RCAN     |
| MSDformer  | B3     |     154468352 | 43.3564 | 0.00679488 | Ours    | RCAN     |
| MSDformer  | B4     |     154468352 | 40.6026 | 0.00932973 | Ours    | RCAN     |
| MSDformer  | B8     |     154468352 | 37.7012 | 0.0130299  | Ours    | RCAN     |
| Ours       | B2     |     154468352 | 45.5558 | 0.00527484 | Ours    | RCAN     |
| Ours       | B3     |     154468352 | 44.7925 | 0.00575937 | Ours    | RCAN     |
| Ours       | B4     |     154468352 | 42.2148 | 0.00774922 | Ours    | RCAN     |
| Ours       | B8     |     154468352 | 38.6681 | 0.0116572  | Ours    | RCAN     |

| band   | contrast   |   delta_psnr |       ci_lo |     ci_hi |
|:-------|:-----------|-------------:|------------:|----------:|
| B2     | Ours-RCAN  |    0.0796864 | -0.032978   | 0.218981  |
| B3     | Ours-RCAN  |    0.0596584 | -0.0034018  | 0.141071  |
| B4     | Ours-RCAN  |    0.0415058 |  0.00369569 | 0.0930531 |
| B8     | Ours-RCAN  |    0.0418941 |  0.00610586 | 0.0854999 |

## 5. GT NDVI bins

| model      | bin     |   pixel_count |   ndvi_mae |
|:-----------|:--------|--------------:|-----------:|
| Bicubic    | <0      |       1000903 |  0.136849  |
| Bicubic    | 0–0.2   |      20796580 |  0.0188915 |
| Bicubic    | 0.2–0.4 |      64965592 |  0.0222867 |
| Bicubic    | 0.4–0.6 |      32998497 |  0.0310409 |
| Bicubic    | ≥0.6    |      34706780 |  0.0298202 |
| EDSR       | <0      |       1000903 |  0.0757737 |
| EDSR       | 0–0.2   |      20796580 |  0.0143135 |
| EDSR       | 0.2–0.4 |      64965592 |  0.0172905 |
| EDSR       | 0.4–0.6 |      32998497 |  0.0238003 |
| EDSR       | ≥0.6    |      34706780 |  0.0212788 |
| RCAN       | <0      |       1000903 |  0.0702319 |
| RCAN       | 0–0.2   |      20796580 |  0.0136007 |
| RCAN       | 0.2–0.4 |      64965592 |  0.0167867 |
| RCAN       | 0.4–0.6 |      32998497 |  0.023154  |
| RCAN       | ≥0.6    |      34706780 |  0.0206291 |
| SwinIR     | <0      |       1000903 |  0.0757562 |
| SwinIR     | 0–0.2   |      20796580 |  0.0141397 |
| SwinIR     | 0.2–0.4 |      64965592 |  0.0171258 |
| SwinIR     | 0.4–0.6 |      32998497 |  0.0235795 |
| SwinIR     | ≥0.6    |      34706780 |  0.0207431 |
| HAT        | <0      |       1000903 |  0.0707283 |
| HAT        | 0–0.2   |      20796580 |  0.0138437 |
| HAT        | 0.2–0.4 |      64965592 |  0.0170361 |
| HAT        | 0.4–0.6 |      32998497 |  0.0233235 |
| HAT        | ≥0.6    |      34706780 |  0.020753  |
| PFT        | <0      |       1000903 |  0.0726814 |
| PFT        | 0–0.2   |      20796580 |  0.0144849 |
| PFT        | 0.2–0.4 |      64965592 |  0.0170468 |
| PFT        | 0.4–0.6 |      32998497 |  0.0233944 |
| PFT        | ≥0.6    |      34706780 |  0.0208059 |
| SSPSR      | <0      |       1000903 |  0.0789611 |
| SSPSR      | 0–0.2   |      20796580 |  0.0145179 |
| SSPSR      | 0.2–0.4 |      64965592 |  0.0175204 |
| SSPSR      | 0.4–0.6 |      32998497 |  0.0242091 |
| SSPSR      | ≥0.6    |      34706780 |  0.0217921 |
| ESSAformer | <0      |       1000903 |  0.0975301 |
| ESSAformer | 0–0.2   |      20796580 |  0.0152671 |
| ESSAformer | 0.2–0.4 |      64965592 |  0.0183332 |
| ESSAformer | 0.4–0.6 |      32998497 |  0.0249154 |
| ESSAformer | ≥0.6    |      34706780 |  0.0230045 |
| MSDformer  | <0      |       1000903 |  0.108619  |
| MSDformer  | 0–0.2   |      20796580 |  0.0166826 |
| MSDformer  | 0.2–0.4 |      64965592 |  0.0191267 |
| MSDformer  | 0.4–0.6 |      32998497 |  0.0261925 |
| MSDformer  | ≥0.6    |      34706780 |  0.0259788 |
| Ours       | <0      |       1000903 |  0.0633407 |
| Ours       | 0–0.2   |      20796580 |  0.013523  |
| Ours       | 0.2–0.4 |      64965592 |  0.0165031 |
| Ours       | 0.4–0.6 |      32998497 |  0.0229759 |
| Ours       | ≥0.6    |      34706780 |  0.0204813 |

| bin     | contrast   |   delta_ndvi_mae |        ci_lo |        ci_hi |
|:--------|:-----------|-----------------:|-------------:|-------------:|
| <0      | Ours-RCAN  |     -0.00689118  | -0.0155849   | -0.000755323 |
| 0–0.2   | Ours-RCAN  |     -7.77788e-05 | -0.000228789 |  2.87008e-05 |
| 0.2–0.4 | Ours-RCAN  |     -0.000283603 | -0.000389478 | -0.000179065 |
| 0.4–0.6 | Ours-RCAN  |     -0.00017819  | -0.000369217 |  3.25673e-05 |
| ≥0.6    | Ours-RCAN  |     -0.000147823 | -0.000406042 |  8.4732e-05  |

| model   |   pixel_count |       mae |       r2 |
|:--------|--------------:|----------:|---------:|
| Bicubic |     154468352 | 0.0261347 | 0.963001 |
| RCAN    |     154468352 | 0.0189277 | 0.982915 |
| Ours    |     154468352 | 0.018682  | 0.983544 |

## 6. Efficiency scatter data

| model      |   median_ms |   params |    gflops |   sam_deg |    psnr | excluded   |
|:-----------|------------:|---------:|----------:|----------:|--------:|:-----------|
| HAT        |    62.4128  | 20774704 |  172.905  |   1.22853 | 42.5224 | False      |
| EDSR       |     1.64554 |  1518724 |   16.3263 |   1.26452 | 42.4038 | False      |
| MSDformer  |    30.177   | 12666872 |  169.586  |   1.41595 | 41.3904 | False      |
| SwinIR     |    32.9111  | 11902396 |  101.181  |   1.23996 | 42.5126 | False      |
| PFT        |   685.217   | 19773976 |  159.676  |   1.23488 | 42.5091 | False      |
| ESSAformer |   103.204   | 11069316 | 1574.73   |   1.34962 | 41.8598 | False      |
| RCAN       |    22.797   | 15593508 |  130.584  |   1.22654 | 42.6558 | False      |
| SSPSR      |    25.7185  | 12679526 |  364.106  |   1.28381 | 42.1807 | False      |
| Ours       |     9.05754 | 12409924 |  134.449  |   1.20942 | 42.7115 | False      |

## 7. Forest plot data

| contrast      | metric   |      delta |      ci_lo |       ci_hi |   ratio_2d | model      |
|:--------------|:---------|-----------:|-----------:|------------:|-----------:|:-----------|
| P0-EDSR       | psnr     |  0.307685  |  0.224351  |  0.402765   |    6.35581 | EDSR       |
| P0-RCAN       | psnr     |  0.0557598 |  0.0191607 |  0.112142   |    1.15182 | RCAN       |
| P0-SwinIR     | psnr     |  0.198882  |  0.127541  |  0.25088    |    4.10828 | SwinIR     |
| P0-HAT        | psnr     |  0.189091  |  0.133492  |  0.241452   |    3.90604 | HAT        |
| P0-PFT        | psnr     |  0.202461  |  0.158694  |  0.234873   |    4.18221 | PFT        |
| P0-SSPSR      | psnr     |  0.530806  |  0.384569  |  0.658015   |   10.9648  | SSPSR      |
| P0-ESSAformer | psnr     |  0.851764  |  0.640707  |  1.011      |   17.5948  | ESSAformer |
| P0-MSDformer  | psnr     |  1.32113   |  1.02778   |  1.49778    |   27.2904  | MSDformer  |
| P0-EDSR       | sam_deg  | -0.0550977 | -0.0736852 | -0.0393384  |    5.05206 | EDSR       |
| P0-RCAN       | sam_deg  | -0.0171236 | -0.0304547 | -0.00759619 |    1.57011 | RCAN       |
| P0-SwinIR     | sam_deg  | -0.030541  | -0.0396221 | -0.0235757  |    2.80039 | SwinIR     |
| P0-HAT        | sam_deg  | -0.0191099 | -0.0245464 | -0.0108432  |    1.75224 | HAT        |
| P0-PFT        | sam_deg  | -0.025454  | -0.0358852 | -0.0170302  |    2.33395 | PFT        |
| P0-SSPSR      | sam_deg  | -0.0743875 | -0.0957315 | -0.0564104  |    6.82079 | SSPSR      |
| P0-ESSAformer | sam_deg  | -0.140201  | -0.187184  | -0.105586   |   12.8554  | ESSAformer |
| P0-MSDformer  | sam_deg  | -0.206526  | -0.247028  | -0.167161   |   18.9369  | MSDformer  |

## 8. Scene-group results

| group_id                       | short_id   | site   |
|:-------------------------------|:-----------|:-------|
| ARM:date_tile:20180405:14spf   | ARM-1      | ARM    |
| ARM:date_tile:20190321:14spf   | ARM-2      | ARM    |
| ARM:date_tile:20190629:14spf   | ARM-3      | ARM    |
| ARM:date_tile:20191206:14spf   | ARM-4      | ARM    |
| ARM:date_tile:20200325:14spf   | ARM-5      | ARM    |
| ARM:date_tile:20200802:14spf   | ARM-6      | ARM    |
| NARYN:date_tile:20180829:43tfg | NARYN-1    | NARYN  |
| NARYN:date_tile:20200512:43tfg | NARYN-2    | NARYN  |

| group_id                       | short_id   | model      |   patch_count |   sam_deg |    psnr | sam_first   | psnr_first   |
|:-------------------------------|:-----------|:-----------|--------------:|----------:|--------:|:------------|:-------------|
| ARM:date_tile:20180405:14spf   | ARM-1      | Bicubic    |           500 |   1.52596 | 40.9994 | Ours        | Ours         |
| ARM:date_tile:20190321:14spf   | ARM-2      | Bicubic    |           500 |   1.48891 | 40.482  | Ours        | Ours         |
| ARM:date_tile:20190629:14spf   | ARM-3      | Bicubic    |           472 |   1.59585 | 38.8569 | Ours        | Ours         |
| ARM:date_tile:20191206:14spf   | ARM-4      | Bicubic    |           157 |   1.91486 | 37.8496 | Ours        | Ours         |
| ARM:date_tile:20200325:14spf   | ARM-5      | Bicubic    |           500 |   1.51505 | 40.6162 | Ours        | Ours         |
| ARM:date_tile:20200802:14spf   | ARM-6      | Bicubic    |            52 |   1.62659 | 38.4711 | RCAN        | Ours         |
| NARYN:date_tile:20180829:43tfg | NARYN-1    | Bicubic    |           145 |   2.02999 | 40.5749 | Ours        | Ours         |
| NARYN:date_tile:20200512:43tfg | NARYN-2    | Bicubic    |            31 |   2.546   | 36.0147 | HAT         | PFT          |
| ARM:date_tile:20180405:14spf   | ARM-1      | EDSR       |           500 |   1.2132  | 43.6207 | Ours        | Ours         |
| ARM:date_tile:20190321:14spf   | ARM-2      | EDSR       |           500 |   1.17868 | 43.2179 | Ours        | Ours         |
| ARM:date_tile:20190629:14spf   | ARM-3      | EDSR       |           472 |   1.17607 | 41.1237 | Ours        | Ours         |
| ARM:date_tile:20191206:14spf   | ARM-4      | EDSR       |           157 |   1.71704 | 38.9212 | Ours        | Ours         |
| ARM:date_tile:20200325:14spf   | ARM-5      | EDSR       |           500 |   1.17375 | 43.1022 | Ours        | Ours         |
| ARM:date_tile:20200802:14spf   | ARM-6      | EDSR       |            52 |   1.15167 | 40.778  | RCAN        | Ours         |
| NARYN:date_tile:20180829:43tfg | NARYN-1    | EDSR       |           145 |   1.61903 | 42.7705 | Ours        | Ours         |
| NARYN:date_tile:20200512:43tfg | NARYN-2    | EDSR       |            31 |   2.52669 | 36.5237 | HAT         | PFT          |
| ARM:date_tile:20180405:14spf   | ARM-1      | RCAN       |           500 |   1.17243 | 43.9466 | Ours        | Ours         |
| ARM:date_tile:20190321:14spf   | ARM-2      | RCAN       |           500 |   1.1495  | 43.5121 | Ours        | Ours         |
| ARM:date_tile:20190629:14spf   | ARM-3      | RCAN       |           472 |   1.12691 | 41.3533 | Ours        | Ours         |
| ARM:date_tile:20191206:14spf   | ARM-4      | RCAN       |           157 |   1.69413 | 39.0554 | Ours        | Ours         |
| ARM:date_tile:20200325:14spf   | ARM-5      | RCAN       |           500 |   1.14161 | 43.2935 | Ours        | Ours         |
| ARM:date_tile:20200802:14spf   | ARM-6      | RCAN       |            52 |   1.12888 | 40.965  | RCAN        | Ours         |
| NARYN:date_tile:20180829:43tfg | NARYN-1    | RCAN       |           145 |   1.54215 | 43.1198 | Ours        | Ours         |
| NARYN:date_tile:20200512:43tfg | NARYN-2    | RCAN       |            31 |   2.54851 | 36.4677 | HAT         | PFT          |
| ARM:date_tile:20180405:14spf   | ARM-1      | SwinIR     |           500 |   1.17704 | 43.8097 | Ours        | Ours         |
| ARM:date_tile:20190321:14spf   | ARM-2      | SwinIR     |           500 |   1.16918 | 43.2894 | Ours        | Ours         |
| ARM:date_tile:20190629:14spf   | ARM-3      | SwinIR     |           472 |   1.13827 | 41.2749 | Ours        | Ours         |
| ARM:date_tile:20191206:14spf   | ARM-4      | SwinIR     |           157 |   1.69681 | 38.9841 | Ours        | Ours         |
| ARM:date_tile:20200325:14spf   | ARM-5      | SwinIR     |           500 |   1.159   | 43.1086 | Ours        | Ours         |
| ARM:date_tile:20200802:14spf   | ARM-6      | SwinIR     |            52 |   1.16781 | 40.8705 | RCAN        | Ours         |
| NARYN:date_tile:20180829:43tfg | NARYN-1    | SwinIR     |           145 |   1.55152 | 43.0499 | Ours        | Ours         |
| NARYN:date_tile:20200512:43tfg | NARYN-2    | SwinIR     |            31 |   2.60061 | 36.4114 | HAT         | PFT          |
| ARM:date_tile:20180405:14spf   | ARM-1      | HAT        |           500 |   1.14947 | 43.9345 | Ours        | Ours         |
| ARM:date_tile:20190321:14spf   | ARM-2      | HAT        |           500 |   1.16404 | 43.3739 | Ours        | Ours         |
| ARM:date_tile:20190629:14spf   | ARM-3      | HAT        |           472 |   1.13186 | 41.1674 | Ours        | Ours         |
| ARM:date_tile:20191206:14spf   | ARM-4      | HAT        |           157 |   1.70754 | 38.9545 | Ours        | Ours         |
| ARM:date_tile:20200325:14spf   | ARM-5      | HAT        |           500 |   1.15968 | 43.017  | Ours        | Ours         |
| ARM:date_tile:20200802:14spf   | ARM-6      | HAT        |            52 |   1.19426 | 40.7674 | RCAN        | Ours         |
| NARYN:date_tile:20180829:43tfg | NARYN-1    | HAT        |           145 |   1.51596 | 43.164  | Ours        | Ours         |
| NARYN:date_tile:20200512:43tfg | NARYN-2    | HAT        |            31 |   2.41341 | 36.6818 | HAT         | PFT          |
| ARM:date_tile:20180405:14spf   | ARM-1      | PFT        |           500 |   1.14965 | 43.8696 | Ours        | Ours         |
| ARM:date_tile:20190321:14spf   | ARM-2      | PFT        |           500 |   1.17114 | 43.286  | Ours        | Ours         |
| ARM:date_tile:20190629:14spf   | ARM-3      | PFT        |           472 |   1.1343  | 41.2103 | Ours        | Ours         |
| ARM:date_tile:20191206:14spf   | ARM-4      | PFT        |           157 |   1.70368 | 38.9275 | Ours        | Ours         |
| ARM:date_tile:20200325:14spf   | ARM-5      | PFT        |           500 |   1.16488 | 43.1129 | Ours        | Ours         |
| ARM:date_tile:20200802:14spf   | ARM-6      | PFT        |            52 |   1.28233 | 40.5096 | RCAN        | Ours         |
| NARYN:date_tile:20180829:43tfg | NARYN-1    | PFT        |           145 |   1.53284 | 43.1032 | Ours        | Ours         |
| NARYN:date_tile:20200512:43tfg | NARYN-2    | PFT        |            31 |   2.4501  | 36.7832 | HAT         | PFT          |
| ARM:date_tile:20180405:14spf   | ARM-1      | SSPSR      |           500 |   1.22668 | 43.4637 | Ours        | Ours         |
| ARM:date_tile:20190321:14spf   | ARM-2      | SSPSR      |           500 |   1.19901 | 43.0476 | Ours        | Ours         |
| ARM:date_tile:20190629:14spf   | ARM-3      | SSPSR      |           472 |   1.20147 | 40.617  | Ours        | Ours         |
| ARM:date_tile:20191206:14spf   | ARM-4      | SSPSR      |           157 |   1.72096 | 38.861  | Ours        | Ours         |
| ARM:date_tile:20200325:14spf   | ARM-5      | SSPSR      |           500 |   1.18656 | 42.9648 | Ours        | Ours         |
| ARM:date_tile:20200802:14spf   | ARM-6      | SSPSR      |            52 |   1.23863 | 40.3953 | RCAN        | Ours         |
| NARYN:date_tile:20180829:43tfg | NARYN-1    | SSPSR      |           145 |   1.65895 | 42.5804 | Ours        | Ours         |
| NARYN:date_tile:20200512:43tfg | NARYN-2    | SSPSR      |            31 |   2.50229 | 36.6073 | HAT         | PFT          |
| ARM:date_tile:20180405:14spf   | ARM-1      | ESSAformer |           500 |   1.26284 | 43.0708 | Ours        | Ours         |
| ARM:date_tile:20190321:14spf   | ARM-2      | ESSAformer |           500 |   1.25374 | 42.6781 | Ours        | Ours         |
| ARM:date_tile:20190629:14spf   | ARM-3      | ESSAformer |           472 |   1.34368 | 40.244  | Ours        | Ours         |
| ARM:date_tile:20191206:14spf   | ARM-4      | ESSAformer |           157 |   1.7691  | 38.7676 | Ours        | Ours         |
| ARM:date_tile:20200325:14spf   | ARM-5      | ESSAformer |           500 |   1.23308 | 42.6855 | Ours        | Ours         |
| ARM:date_tile:20200802:14spf   | ARM-6      | ESSAformer |            52 |   1.33539 | 39.9842 | RCAN        | Ours         |
| NARYN:date_tile:20180829:43tfg | NARYN-1    | ESSAformer |           145 |   1.69458 | 42.4667 | Ours        | Ours         |
| NARYN:date_tile:20200512:43tfg | NARYN-2    | ESSAformer |            31 |   2.55192 | 36.3777 | HAT         | PFT          |
| ARM:date_tile:20180405:14spf   | ARM-1      | MSDformer  |           500 |   1.34193 | 42.4456 | Ours        | Ours         |
| ARM:date_tile:20190321:14spf   | ARM-2      | MSDformer  |           500 |   1.31332 | 42.1092 | Ours        | Ours         |
| ARM:date_tile:20190629:14spf   | ARM-3      | MSDformer  |           472 |   1.4007  | 39.881  | Ours        | Ours         |
| ARM:date_tile:20191206:14spf   | ARM-4      | MSDformer  |           157 |   1.79646 | 38.5722 | Ours        | Ours         |
| ARM:date_tile:20200325:14spf   | ARM-5      | MSDformer  |           500 |   1.32613 | 42.1675 | Ours        | Ours         |
| ARM:date_tile:20200802:14spf   | ARM-6      | MSDformer  |            52 |   1.39164 | 39.6836 | RCAN        | Ours         |
| NARYN:date_tile:20180829:43tfg | NARYN-1    | MSDformer  |           145 |   1.7639  | 42.2224 | Ours        | Ours         |
| NARYN:date_tile:20200512:43tfg | NARYN-2    | MSDformer  |            31 |   2.43196 | 36.4708 | HAT         | PFT          |
| ARM:date_tile:20180405:14spf   | ARM-1      | Ours       |           500 |   1.13282 | 44.1009 | Ours        | Ours         |
| ARM:date_tile:20190321:14spf   | ARM-2      | Ours       |           500 |   1.14044 | 43.5317 | Ours        | Ours         |
| ARM:date_tile:20190629:14spf   | ARM-3      | Ours       |           472 |   1.11677 | 41.3676 | Ours        | Ours         |
| ARM:date_tile:20191206:14spf   | ARM-4      | Ours       |           157 |   1.67862 | 39.1116 | Ours        | Ours         |
| ARM:date_tile:20200325:14spf   | ARM-5      | Ours       |           500 |   1.13465 | 43.3162 | Ours        | Ours         |
| ARM:date_tile:20200802:14spf   | ARM-6      | Ours       |            52 |   1.14119 | 40.9772 | RCAN        | Ours         |
| NARYN:date_tile:20180829:43tfg | NARYN-1    | Ours       |           145 |   1.4999  | 43.2409 | Ours        | Ours         |
| NARYN:date_tile:20200512:43tfg | NARYN-2    | Ours       |            31 |   2.55355 | 36.4494 | HAT         | PFT          |

|   ours_sam_first_groups |   ours_psnr_first_groups |
|------------------------:|-------------------------:|
|                       6 |                        7 |

## 9. Figure 2 revisions

| figure   | patch_id               | group_id                     | model     |    psnr |     ssim |   sam_deg |   ergas |   ndvi_mae |   ndwi_mae |
|:---------|:-----------------------|:-----------------------------|:----------|--------:|---------:|----------:|--------:|-----------:|-----------:|
| fig2a    | ARM:20190321:14spf:265 | ARM:date_tile:20190321:14spf | Bicubic   | 37.7958 | 0.930285 |   1.88918 | 2.65173 |  0.0311161 |  0.0233214 |
| fig2a    | ARM:20190321:14spf:265 | ARM:date_tile:20190321:14spf | EDSR      | 41.5966 | 0.969072 |   1.48011 | 1.69459 |  0.0233794 |  0.0180045 |
| fig2a    | ARM:20190321:14spf:265 | ARM:date_tile:20190321:14spf | RCAN      | 42.2136 | 0.972683 |   1.3627  | 1.57818 |  0.0212564 |  0.016436  |
| fig2a    | ARM:20190321:14spf:265 | ARM:date_tile:20190321:14spf | SwinIR    | 41.7091 | 0.969979 |   1.42914 | 1.66737 |  0.0229605 |  0.0174398 |
| fig2a    | ARM:20190321:14spf:265 | ARM:date_tile:20190321:14spf | HAT       | 41.81   | 0.970331 |   1.39195 | 1.63915 |  0.0219928 |  0.0167259 |
| fig2a    | ARM:20190321:14spf:265 | ARM:date_tile:20190321:14spf | P0 (Ours) | 42.3483 | 0.973379 |   1.34657 | 1.52593 |  0.0214616 |  0.0163406 |
| fig2b    | ARM:20200325:14spf:259 | ARM:date_tile:20200325:14spf | Bicubic   | 37.3912 | 0.950954 |   1.75482 | 3.2044  |  0.0330912 |  0.0228831 |
| fig2b    | ARM:20200325:14spf:259 | ARM:date_tile:20200325:14spf | EDSR      | 40.3801 | 0.976492 |   1.31113 | 2.21372 |  0.0251874 |  0.0163963 |
| fig2b    | ARM:20200325:14spf:259 | ARM:date_tile:20200325:14spf | RCAN      | 41.2613 | 0.976811 |   1.34273 | 2.24141 |  0.0265308 |  0.0166481 |
| fig2b    | ARM:20200325:14spf:259 | ARM:date_tile:20200325:14spf | SwinIR    | 41.3048 | 0.976479 |   1.2609  | 2.17226 |  0.0250525 |  0.0148345 |
| fig2b    | ARM:20200325:14spf:259 | ARM:date_tile:20200325:14spf | HAT       | 41.914  | 0.978311 |   1.12653 | 2.01834 |  0.0218341 |  0.0129679 |
| fig2b    | ARM:20200325:14spf:259 | ARM:date_tile:20200325:14spf | P0 (Ours) | 41.6805 | 0.978905 |   1.12502 | 1.99086 |  0.0223816 |  0.0128679 |

| figure   | source   | same_patch   | title   | gt_error_panels   | panel   | colorbars                                |   colorbar_major_ticks | bottom_values                 |
|:---------|:---------|:-------------|:--------|:------------------|:--------|:-----------------------------------------|-----------------------:|:------------------------------|
| fig2a_v2 | fig2a    | True         | Ours    | blank             | (a)     | beside Ours error maps; equal map height |                      5 | PSNR (dB) / SAM (°); one line |
| fig2b_v2 | fig2b    | True         | Ours    | blank             | (b)     | beside Ours error maps; equal map height |                      5 | PSNR (dB) / SAM (°); one line |

## 10. Execution anomalies

| repro_gate   | training   | checkpoint_change   | pft_latency_excluded   | gpu                     |   observed_sm_clock_mhz | verified_fixed_clock_range   |
|:-------------|:-----------|:--------------------|:-----------------------|:------------------------|------------------------:|:-----------------------------|
| PASS         | none       | none                | False                  | NVIDIA GeForce RTX 3090 |                    1410 | False                        |

## 11. 논문용 그림·표 선별 및 근거

### 논문의 핵심 주장 범위

- 현재 test 2,357패치·8그룹에서 Ours는 10종 중 6지표 모두 1위다. RCAN 대비 PSNR 차이 +0.05576 dB (95% CI [+0.01916, +0.11214]), SAM 차이 -0.01712° (95% CI [-0.03045, -0.00760])다. 8개 비교 모델 각각에 대한 PSNR·SAM CI도 모두 0을 배제한다. RCAN 대비 차이는 사전 지정 2δ 기준의 각각 1.15배, 1.57배다.
- Ours 추론 중앙값은 9.058 ms, RCAN은 22.797 ms로 이 측정에서 Ours가 2.52배 빠르다. EDSR은 Ours보다 빠르지만 정확도는 낮다. 이 정확도·지연시간 조합은 제안 모델 채택의 핵심 근거가 된다.
- 그룹별 1위는 Ours가 SAM 6/8, PSNR 7/8이다. NARYN-2(31패치)에서는 두 지표 모두 1위가 아니다. 전체 그룹에서 항상 최고라고 표현하면 안 된다.
- 절제에서 SpecBlock(A1)은 PSNR·SAM 모두 기여가 확인되고, SAM 손실(A2)은 SAM에서만 기여가 확인된다. CrossGate(A3)는 두 핵심 지표의 CI가 모두 0을 포함한다. 게이트의 필수성은 현재 결과로 입증되지 않는다.
- 같은 L1 손실의 A2−RCAN 비교는 6지표 모두 95% CI가 0을 포함한다. 따라서 손실 효과를 분리한 구조 단독 우월성은 주장하지 않는다. 한 분할·한 시드·8그룹의 결과이므로 외부 데이터와 반복 시드에 대한 일반화도 아직 검증되지 않았다. 표시한 CI는 다중 비교 보정을 하지 않았다.

### 논문 그림 선정

| 위치 | 그림 | 판단 근거 |
|---|---|---|
| 본문 | [비교 forest](fig_forest_paper.png) · [PDF](fig_forest_paper.pdf) | 8개 모델에 대한 PSNR·SAM 차이와 95% CI를 직접 보여준다. 가장 중요한 성능 근거. |
| 본문 우선 | [절제 효과](fig_ablation_effect_paper.png) · [PDF](fig_ablation_effect_paper.pdf) | P0에서 요소를 제거했을 때의 PSNR 이득·SAM 감소량과 95% CI를 함께 보여준다. A1은 두 지표, A2는 SAM만 CI가 0을 배제하고 A3는 둘 다 포함한다. |
| 본문 또는 지면 부족 시 효율 표 | [효율–SAM](fig_eff_sam_paper.png) · [PDF](fig_eff_sam_paper.pdf) | 동일 모델 행에 PFT를 포함한 SAM과 지연시간 실측값을 나란히 표기했다. |
| 본문 또는 공간 부족 시 부록 | [경계 강도별 SAM](fig_edge_sam_paper.png) · [PDF](fig_edge_sam_paper.pdf) | Ours−RCAN ΔSAM 95% CI가 Q1–Q5 모두에서 0을 배제한다. 고경계에서만 좋아진다는 강한 주장은 피한다. |
| 본문 | [그림 2(a)](fig2a_v2.png) · [PDF](fig2a_v2.pdf) | 미리 고정한 고경계 후보 236개 중 ΔSAM 중앙값 사례. 시각적 보조 증거. |
| 부록 선택 | [그림 2(b)](fig2b_v2.png) · [PDF](fig2b_v2.pdf) | 개선 폭 최대 사례이므로 본문 근거로 쓰면 선택 편향 인상을 줄 수 있다. 선택 규칙과 함께 제시. |

| 제외할 기존 그림 | 이유 · 더 나은 표현 |
|---|---|
| `fig_edge_sam_reduction` | 경계 SAM과 같은 정보를 Bicubic 기준 비율로 반복한다. |
| `fig_eff_psnr` | 효율–SAM 그림과 축 구성·결론이 중복된다. PSNR은 주 결과 표와 forest로 충분하다. |
| `fig_ndvi_bins` | 5구간 중 3구간에서 Ours−RCAN CI가 0을 포함한다. 막대 높이보다 구간별 수치·CI 표가 정확하다. |
| `fig_ndvi_density` | 세 모델의 밀도 패턴이 비슷해 작은 오차 차이를 판독하기 어렵다. NDVI MAE 표를 쓴다. |
| `fig_group_sam` | 장면 그룹은 순서가 없는 범주인데 선이 연속 추세처럼 보인다. 그룹별 승자와 수치 표를 쓴다. |

파스텔 색상은 채택한 네 통계 그래프에만 적용했다. 그림 2의 원영상·오차 색 범위는 유지했다. 색상 대응은 [paper_palette.json](paper_palette.json)에 있다.

### 논문 표 1 · 주 성능 비교 (본문 필수)

패치 평균. ↑ 클수록 좋음, ↓ 작을수록 좋음. 원자료: [paper_accuracy_table.csv](paper_accuracy_table.csv).

| model      | psnr   | ssim   | sam_deg   | ergas   | ndvi_mae   | ndwi_mae   |
|:-----------|:-------|:-------|:----------|:--------|:-----------|:-----------|
| Bicubic    | 40.022 | 0.9556 | 1.6023    | 2.2952  | 0.02613    | 0.01976    |
| EDSR       | 42.404 | 0.9755 | 1.2645    | 1.7760  | 0.01956    | 0.01542    |
| RCAN       | 42.656 | 0.9769 | 1.2265    | 1.7267  | 0.01893    | 0.01491    |
| SwinIR     | 42.513 | 0.9760 | 1.2400    | 1.7509  | 0.01930    | 0.01508    |
| HAT        | 42.522 | 0.9761 | 1.2285    | 1.7527  | 0.01913    | 0.01488    |
| PFT        | 42.509 | 0.9758 | 1.2349    | 1.7552  | 0.01926    | 0.01497    |
| SSPSR      | 42.181 | 0.9746 | 1.2838    | 1.8371  | 0.01990    | 0.01574    |
| ESSAformer | 41.860 | 0.9725 | 1.3496    | 1.9196  | 0.02089    | 0.01654    |
| MSDformer  | 41.390 | 0.9687 | 1.4159    | 2.0410  | 0.02243    | 0.01742    |
| Ours       | 42.712 | 0.9772 | 1.2094    | 1.7127  | 0.01868    | 0.01467    |

### 논문 표 2 · 효율 (본문 필수)

배치 1·FP32·64×64, RTX 3090. GFLOPs는 1 MAC = 2 FLOPs. PFT 지연시간은 본 실험에서 사용한 PyTorch 호환 구현의 실측값이다. THOP가 PFT 함수형 sparse matmul 연산을 누락할 수 있으므로 GFLOPs는 THOP 집계값으로 해석한다. GPU 고정 클럭 범위는 확인되지 않았으며 측정 중 관측 SM 클럭은 1410 MHz다. 원자료: [paper_efficiency_table.csv](paper_efficiency_table.csv).

| model      | params_m   | gflops   | median_ms   | median_ms_run1   | median_ms_run2   | excluded   |
|:-----------|:-----------|:---------|:------------|:-----------------|:-----------------|:-----------|
| EDSR       | 1.52       | 16.3     | 1.646       | 1.645            | 1.647            | False      |
| RCAN       | 15.59      | 130.6    | 22.797      | 22.648           | 22.946           | False      |
| SwinIR     | 11.90      | 101.2    | 32.911      | 33.075           | 32.747           | False      |
| HAT        | 20.77      | 172.9    | 62.413      | 63.194           | 61.632           | False      |
| PFT        | 19.77      | 159.7    | 685.217     | 685.735          | 684.699          | False      |
| SSPSR      | 12.68      | 364.1    | 25.719      | 25.428           | 26.009           | False      |
| ESSAformer | 11.07      | 1574.7   | 103.204     | 102.285          | 104.123          | False      |
| MSDformer  | 12.67      | 169.6    | 30.177      | 30.476           | 29.878           | False      |
| Ours       | 12.41      | 134.4    | 9.058       | 8.992            | 9.123            | False      |

### 논문 표 3 · 단일 요소 절제 (본문 필수)

Δ = P0−절제 모델. 괄호는 8그룹 클러스터 부트스트랩 95% CI. A1=SpecBlock 제거, A2=SAM 손실 제거, A3=CrossGate 제거. 원자료: [paper_ablation_table.csv](paper_ablation_table.csv).

| removed_model   | params_m   | gflops   | psnr   | sam_deg   | delta_psnr   | psnr_ci_lo   | psnr_ci_hi   | delta_sam_deg   | sam_ci_lo   | sam_ci_hi   |
|:----------------|:-----------|:---------|:-------|:----------|:-------------|:-------------|:-------------|:----------------|:------------|:------------|
| P0              | 12.41      | 134.4    | 42.712 | 1.2094    | —            | —            | —            | —               | —           | —           |
| A1              | 12.19      | 133.2    | 42.605 | 1.2311    | +0.1063      | +0.0503      | +0.1750      | -0.0217         | -0.0378     | -0.0057     |
| A2              | 12.41      | 134.4    | 42.692 | 1.2174    | +0.0195      | -0.0017      | +0.0434      | -0.0080         | -0.0142     | -0.0018     |
| A3              | 12.26      | 133.2    | 42.681 | 1.2110    | +0.0305      | -0.0294      | +0.0873      | -0.0016         | -0.0111     | +0.0063     |

### 논문 표 4 · 같은 손실의 A2−RCAN 대조 (본문 짧은 표 또는 본문 문장)

두 모델 모두 L1 손실. Δ의 CI는 모든 지표에서 0을 포함한다. 원자료: [paper_same_loss_control.csv](paper_same_loss_control.csv).

| metric   | delta    | ci_lo    | ci_hi    |
|:---------|:---------|:---------|:---------|
| psnr     | +0.03628 | -0.01129 | +0.09088 |
| ssim     | +0.00009 | -0.00001 | +0.00020 |
| sam_deg  | -0.00916 | -0.01937 | +0.00158 |
| ergas    | -0.00702 | -0.01949 | +0.00600 |
| ndvi_mae | -0.00010 | -0.00024 | +0.00002 |
| ndwi_mae | -0.00014 | -0.00031 | +0.00006 |

### 부록 표 · 대역별 정확도

B4·B8에서 Ours−RCAN PSNR CI는 0을 배제하지만 B2·B3에서는 포함한다. 원자료: [paper_band_table.csv](paper_band_table.csv).

| band   | ours_psnr   | rcan_psnr   | ours_rmse   | rcan_rmse   | delta_psnr   | ci_lo   | ci_hi   |
|:-------|:------------|:------------|:------------|:------------|:-------------|:--------|:--------|
| B2     | 45.556      | 45.476      | 0.00527     | 0.00532     | +0.0797      | -0.0330 | +0.2190 |
| B3     | 44.792      | 44.733      | 0.00576     | 0.00580     | +0.0597      | -0.0034 | +0.1411 |
| B4     | 42.215      | 42.173      | 0.00775     | 0.00779     | +0.0415      | +0.0037 | +0.0931 |
| B8     | 38.668      | 38.626      | 0.01166     | 0.01171     | +0.0419      | +0.0061 | +0.0855 |

### 부록 표 · GT NDVI 구간별 오차

<0 및 0.2–0.4 구간에서 Ours−RCAN CI는 0을 배제한다. 다른 구간은 포함한다. 구간별 화소 수가 크게 다르므로 비율을 함께 해석한다. 원자료: [paper_ndvi_bin_table.csv](paper_ndvi_bin_table.csv).

| bin     | pixel_count   | ours_ndvi_mae   | rcan_ndvi_mae   | delta    | ci_lo    | ci_hi    |
|:--------|:--------------|:----------------|:----------------|:---------|:---------|:---------|
| <0      | 1000903       | 0.06334         | 0.07023         | -0.00689 | -0.01558 | -0.00076 |
| 0–0.2   | 20796580      | 0.01352         | 0.01360         | -0.00008 | -0.00023 | +0.00003 |
| 0.2–0.4 | 64965592      | 0.01650         | 0.01679         | -0.00028 | -0.00039 | -0.00018 |
| 0.4–0.6 | 32998497      | 0.02298         | 0.02315         | -0.00018 | -0.00037 | +0.00003 |
| ≥0.6    | 34706780      | 0.02048         | 0.02063         | -0.00015 | -0.00041 | +0.00008 |

### 부록 표 · 장면 그룹별 재현성

그룹 승자와 Ours·RCAN·HAT 수치. 원자료: [paper_group_table.csv](paper_group_table.csv).

| group   | patches   | ours_sam   | rcan_sam   | hat_sam   | sam_first   | ours_psnr   | rcan_psnr   | psnr_first   |
|:--------|:----------|:-----------|:-----------|:----------|:------------|:------------|:------------|:-------------|
| ARM-1   | 500       | 1.1328     | 1.1724     | 1.1495    | Ours        | 44.101      | 43.947      | Ours         |
| ARM-2   | 500       | 1.1404     | 1.1495     | 1.1640    | Ours        | 43.532      | 43.512      | Ours         |
| ARM-3   | 472       | 1.1168     | 1.1269     | 1.1319    | Ours        | 41.368      | 41.353      | Ours         |
| ARM-4   | 157       | 1.6786     | 1.6941     | 1.7075    | Ours        | 39.112      | 39.055      | Ours         |
| ARM-5   | 500       | 1.1347     | 1.1416     | 1.1597    | Ours        | 43.316      | 43.293      | Ours         |
| ARM-6   | 52        | 1.1412     | 1.1289     | 1.1943    | RCAN        | 40.977      | 40.965      | Ours         |
| NARYN-1 | 145       | 1.4999     | 1.5421     | 1.5160    | Ours        | 43.241      | 43.120      | Ours         |
| NARYN-2 | 31        | 2.5535     | 2.5485     | 2.4134    | HAT         | 36.449      | 36.468      | PFT          |

### 원자료와 재현성

- [repro_check.csv](repro_check.csv): 10종 × 6지표 = 60개 재현 확인 모두 통과.
- [edge_bins_contrast.csv](edge_bins_contrast.csv): 경계 5분위별 Ours−RCAN/HAT CI.
- [comparison_contrasts.csv](../p0_final/comparison_contrasts.csv): 8개 비교 모델의 6지표 대비 CI.
- [fig_ablation_effect_paper.csv](fig_ablation_effect_paper.csv): P0−A1/A2/A3의 PSNR 및 부호를 반전한 SAM 감소량. 기존 [ablation_contrasts.csv](../p0_final/ablation_contrasts.csv)에서 작도용으로 변환했다.
- [fig2_selection.md](../p0_final/figures/fig2_selection.md): 그림 2 패치 사전 선택 규칙과 후보 분포.

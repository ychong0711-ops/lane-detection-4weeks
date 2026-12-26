# Technical Report / 기술 리포트

## 1. Project Summary (EN)
**Title:** Lane Detection with Classical CV + Kalman Filter (4-week portfolio project)  
**Goal:** Build a reproducible lane-detection baseline and show how temporal filtering (Kalman) improves stability under noise/outliers/occlusion.  
**Stack:** Python, OpenCV, NumPy, Matplotlib, Docker.

### Method
1. **Detection pipeline** (`week2/day13_lane_pipeline`): color mask (white/yellow, HSV) → Canny edges → ROI mask → HoughLinesP → slope-based left/right separation → line averaging.
2. **Tracking** (`week3`, `week4/robustness_benchmark`): constant-velocity Kalman filter on lane bottom x-position (left/right). Added **outlier gating** (reject measurement when innovation > threshold) and **predict-only hold** when detection is missing.
3. **Evaluation**: synthetic GT pixel evaluation (`week4/day23_kitti_eval`) and robustness benchmark across scenarios (`week4/robustness_benchmark`).

### Measured Results
**Real-video smoke benchmark (Udacity `solidWhiteRight.mp4`, 960x540, 221 frames, no GT)**
- Processing FPS (detection+tracking): **78.04**
- Lane detection rate (L/R/both): **100% / 100% / 100%**
- Frame-to-frame jitter (std px, lower=smoother): raw L/R **4.18 / 3.54** → Kalman L/R **1.64 / 1.42**
- Artifact: `week4/real_video_benchmark/real_video_demo.gif`

**Pixel-level (synthetic GT, Day 23, seed=42, FN=10%/FP=1%)**
- Precision: **0.6972**
- Recall: **0.8999**
- F1: **0.7857**

**Robustness (640x480, 120 frames/scenario, measured)**
| Scenario | Detection-only MAE (px) | Kalman+gating MAE (px) | P95 (det/kalman) | Detection rate | Rejected outliers |
|---|---:|---:|---:|---:|---:|
| clean | 14.36 | 14.43 | 28.60 / 27.32 | 100.00% | 0 |
| noise | 25.18 | 24.13 | 54.28 / 44.28 | 100.00% | 0 |
| shadow | 6.98 | 7.02 | 9.74 / 8.40 | 100.00% | 0 |
| occlusion | 12.30 | 14.05 | 27.57 / 31.46 | 69.17% | 0 |
| outliers | 21.17 | 14.28 | 85.22 / 26.68 | 100.00% | 12 |

**Runtime (same script, detection+tracking loop):** detection-only 213.4 FPS / Kalman+gating 238.0 FPS.

### Interpretation
- Kalman+gating clearly helps on **outlier spikes** (large MAE/P95 reduction, 12 outliers rejected).
- Under **occlusion** (69.17% detection rate), Kalman provides predictive continuity when detections are missing; in this simple linear setup MAE was slightly higher than hold-last, showing tuning is needed for longer occlusions/motion models.
- Clean/shadow synthetic cases show limited gain because detections are already stable.

### Limitations
- Synthetic data only; **no real KITTI/road-video benchmark** included.
- Straight-lane synthetic geometry; no curved-lane polynomial fitting, no camera calibration/perspective-inverse lane model.
- Simple constant-velocity x-position tracking (not full lane model, no track management / IMM / outlier classification).
- Metrics are reproducible but not directly comparable to KITTI leaderboard numbers.

### Next Improvements
1. Evaluate on real driving clips/KITTI Road frames and report measured P/R/F1/FPS.
2. Add curved-lane fitting (2nd/3rd order polynomial) + perspective-space tracking.
3. Improve occlusion handling (tuned Q/R, gating by residual covariance, lane confidence).
4. Package as a small CLI/module with tests and config.

---

## 2. Projektzusammenfassung (DE)
**Titel:** Fahrspurerkennung mit klassischer Computer Vision + Kalman-Filter (4-Wochen-Portfolio)  
**Ziel:** Eine reproduzierbare Baseline für Lane Detection aufbauen und zeigen, wie zeitliche Filterung (Kalman) die Stabilität bei Rauschen/Ausreißern/Verdeckungen verbessert.

### Methode
- **Detektion:** Farbmaske (HSV) → Canny → ROI → HoughLinesP → Links/Rechts-Trennung → Linienmittelung.
- **Tracking:** Kalman-Filter (konstante Geschwindigkeit) für die x-Position der Fahrspur, plus **Ausreißer-Gating** und **Predict-only** bei fehlender Detektion.
- **Evaluation:** synthetische GT-Pixel-Evaluation und Robustheits-Benchmark.

### Gemessene Ergebnisse (synthetisch)
- Pixel-Evaluation: Precision 0.6972 / Recall 0.8999 / F1 0.7857
- Robustheit: deutlicher Vorteil bei Ausreißern (MAE 21.17→14.28 px, P95 85.22→26.68 px, 12 Ausreißer abgewiesen). Bei Verdeckung sinkt die Detektionsrate auf 69.17%; Kalman liefert prädiktive Kontinuität.

### Grenzen
- Nur synthetische Daten, keine echten KITTI/Real-World-Benchmarks.
- Einfache lineare Spurannahme; keine Kurvenanpassung, keine vollständige Fahrspurmodellierung.
- Ergebnisse sind reproduzierbar, aber nicht direkt mit KITTI-Leaderboard vergleichbar.

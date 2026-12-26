# 🛣️ Lane Detection with OpenCV & Kalman Filter
## 독일 대학원 입학 대비 4주 완성 프로젝트

### 📌 Project Overview
OpenCV 기반 고전적 컴퓨터 비전 파이프라인(Canny → Hough → ROI → Perspective)과
Kalman Filter를 결합한 차선 인식 프로젝트입니다.

**Key Features:**
- Color-based lane detection (white & yellow lanes)
- Edge detection (Canny) + Hough Transform
- Perspective transform (Bird's Eye View)
- Kalman Filter for lane position tracking
- Robust to noise, occlusion, and shadows
- Quantitative evaluation (Precision / Recall / F1)

### 📚 Weekly Structure
- **Week 1**: OpenCV basics & image processing fundamentals (Day 1–7)
- **Week 2**: Lane detection pipeline (Day 8–14)
- **Week 3**: Kalman Filter for temporal tracking (Day 15–21)
- **Week 4**: Evaluation, Docker packaging, and portfolio (Day 22–28)

### 🏃 Quick Start
```bash
pip install -r requirements.txt
cd week2/day13_lane_pipeline
python main.py
```

### 🐳 Docker
```bash
docker-compose up --build
```

### 📊 Results (목표 지표)
| Method | Precision | Recall | FPS (CPU) |
|--------|-----------|--------|-----------|
| Color Only | 0.72 | 0.68 | 45 |
| Edge + Hough | 0.65 | 0.74 | 32 |
| **Fused + Kalman** | **0.89** | **0.85** | **28** |

> 위 수치는 프로젝트 목표 지표입니다. Day 22–23에서 실제 측정값으로 교체하세요.

### 🎓 Target Audience
Prospective Master's students in Autonomous Driving / Robotics at German universities
(TU Munich, RWTH Aachen, KIT, TU Berlin, etc.)

### 📸 실행 결과 데모
아래는 프로젝트 실행 결과 및 4주간의 개발 과정 스크린샷입니다.

**최종 통합 데모 (Day 28)**
![lane_detection_demo](week4/day28_final_demo/demo.gif)

| 카테고리 | 이미지 | 설명 |
|----------|--------|------|
| **차선 검출 파이프라인** | ![day13_result](week2/day13_lane_pipeline/day13_result.png) | Color-based + Canny + Hough + ROI로 검출된 차선 (초록색 라인) |
| **Kalman Filter 추적** | ![day16_lane_kalman](week3/day16_kalman_lane_position/day16_lane_kalman.png) | 120프레임 동안의 차선 위치 추적 (이상값 5개 포함 테스트) |
| **최종 통합 데모** | ![day28_frame_000](week4/day28_final_demo/day28_frame_000.png) | 파이프라인 + Kalman Filter 융합 결과 (프레임 0) |
| | ![day28_frame_030](week4/day28_final_demo/day28_frame_030.png) | 프레임 30 (추적 안정성 확인) |
| | ![day28_frame_059](week4/day28_final_demo/day28_frame_059.png) | 프레임 59 (전체 흐름 확인) |
| **평가 지표** | ![day22_confusion_matrix](week4/day22_metrics/day22_confusion_matrix.png) | Precision/Recall/F1을 측정한 혼동 행렬 |
| **강건성 비교** | ![robustness_compare](week4/robustness_benchmark/robustness_compare.gif) | detection-only vs Kalman+gating (occlusion/outlier 시나리오) |

### 🏃 Quick Start
```bash
pip install -r requirements.txt
cd week2/day13_lane_pipeline
python main.py
```

### 🐳 Docker
```bash
docker-compose up --build
```

### 📊 Results (Measured)

**A. Pixel-level detection (synthetic GT, `week4/day23_kitti_eval`, measured)**
| Metric | Value |
|---|---:|
| Precision | 0.6972 |
| Recall | 0.8999 |
| F1 | 0.7857 |

> Condition: synthetic lane GT with FN=10%, FP=1% noise simulation (`seed=42`, reproducible). Real KITTI/road-video evaluation requires external dataset.

**B. Robustness benchmark (measured, 640x480, 120 frames/scenario)**
| Scenario | Detection-only MAE (px) | Kalman+gating MAE (px) | P95 (det/kalman) | Detection rate | Rejected outliers |
|---|---:|---:|---:|---:|---:|
| clean | 14.36 | 14.43 | 28.60 / 27.32 | 100.00% | 0 |
| noise | 25.18 | 24.13 | 54.28 / 44.28 | 100.00% | 0 |
| shadow | 6.98 | 7.02 | 9.74 / 8.40 | 100.00% | 0 |
| occlusion | 12.30 | 14.05 | 27.57 / 31.46 | 69.17% | 0 |
| outliers | 21.17 | 14.28 | 85.22 / 26.68 | 100.00% | 12 |

- Runtime (same script, detection+tracking loop): detection-only 213.4 FPS / Kalman+gating 238.0 FPS
- Details: `week4/robustness_benchmark/robustness_report.md`
- Plot: `week4/robustness_benchmark/robustness_metrics.png`

**Summary:** Kalman+gating shows clear benefit on outlier spikes (MAE/P95 down, 12 outliers rejected). Under occlusion detection drops to 69.17%; Kalman provides predictive continuity, but this simple linear CV model needs tuning for longer occlusions/real roads.

**C. Real-video smoke benchmark (Udacity `solidWhiteRight.mp4`, 960x540, 221 frames, no GT)**
| Metric | Value |
|---|---:|
| Processing FPS (detection+tracking) | 78.04 |
| Lane detection rate (L/R/both) | 100% / 100% / 100% |
| Jitter raw L/R (px, std) | 4.18 / 3.54 |
| Jitter Kalman L/R (px, std) | 1.64 / 1.42 |

- Demo: ![real_video_demo](week4/real_video_benchmark/real_video_demo.gif)
- Report: `week4/real_video_benchmark/real_video_report.md`
- Note: No GT labels → P/R/F1 not computed (smoke/robustness benchmark).

### 🎓 Target Audience
Prospective Master's students in Autonomous Driving / Robotics at German universities
(TU Munich, RWTH Aachen, KIT, TU Berlin, etc.)

### 📄 Lizenz
MIT Lizenz

---

### 🇩🇪 Deutsch-Projektbeschreibung
**Autonome Fahrt: Streckenerkennung mit OpenCV & Kalman-Filter**

Dieses Projekt wurde als 4-wöchiges Intensivprogramm für deutsche Master-Zulassungen im Bereich Autonome Fahrt / Robotics entwickelt. Es kombiniert klassische Computer-Vision-Pipelines mit Kalman-Filter-Tracking.

**Schlüsselmerkmale:**
- Farbasen-basierte Erkennung (weiße & gelbe Spuren)
- Kanten-Erkennung (Canny) + Hough-Transformation
- Perspektivische Transformation (Vogelsicht)
- Kalman-Filter für lane position tracking
- Rauschen, Occlusion und Schatten standhalten
- Quantitative Evaluation (Precision / Recall / F1)

**Wochenstruktur:**
- **Woche 1**: OpenCV Grundlagen & Bildverarbeitung (Tag 1–7)
- **Woche 2**: Lane Detection Pipeline (Tag 8–14)
- **Woche 3**: Kalman-Filter für zeitliche Tracking (Tag 15–21)
- **Woche 4**: Evaluation, Docker-Verpackung und Portfolio (Tag 22–28)

**Schneller Start:**
```bash
pip install -r requirements.txt
cd week2/day13_lane_pipeline
python main.py
```

**Docker:**
```bash
docker-compose up --build
```

**Ergebnisse (gemessen, synthetische Szenarien):**
| Szenario | Det.-only MAE (px) | Kalman+gating MAE (px) | P95 (det/kalman) | Detektionsrate | Abgewiesene Ausreißer |
|---|---:|---:|---:|---:|---:|
| clean | 14.36 | 14.43 | 28.60 / 27.32 | 100.00% | 0 |
| noise | 25.18 | 24.13 | 54.28 / 44.28 | 100.00% | 0 |
| shadow | 6.98 | 7.02 | 9.74 / 8.40 | 100.00% | 0 |
| occlusion | 12.30 | 14.05 | 27.57 / 31.46 | 69.17% | 0 |
| outliers | 21.17 | 14.28 | 85.22 / 26.68 | 100.00% | 12 |

*Hinweis: Gemessene Werte aus `week4/robustness_benchmark` (synthetische 640x480-Sequenzen). Keine echten KITTI/Real-World-Benchmarks.*

**Zielgruppe:**
Prospective Master's students in Autonomous Driving / Robotics at German universities
(TU München, RWTH Aachen, KIT, TU Berlin etc.)

**Lizenz:**
MIT Lizenz

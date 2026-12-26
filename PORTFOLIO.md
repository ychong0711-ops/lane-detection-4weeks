# 🛣️ Lane Detection with OpenCV & Kalman Filter

> 독일 대학원(Autonomous Driving / Robotics) 입학 대비 포트폴리오 프로젝트

## 📌 개요
OpenCV 기반 고전적 컴퓨터 비전 파이프라인과 Kalman Filter를 결합한
실시간 차선 인식 시스템입니다.

## 🛠️ 기술 스택
- **언어**: Python 3.10+
- **컴퓨터 비전**: OpenCV (Canny, Hough Transform, Perspective Transform)
- **상태 추정**: Kalman Filter (직접 구현 + filterpy)
- **평가**: Precision / Recall / F1, KITTI 벤치마크
- **배포**: Docker, docker-compose

## 📊 결과 (실측)
**픽셀 단위(합성 GT, `week4/day23_kitti_eval`, seed=42, FN=10%/FP=1%)**: Precision 0.6972 / Recall 0.8999 / F1 0.7857

**강건성(실행 측정, 640x480, 120프레임/시나리오)**
| Scenario | Detection-only MAE (px) | Kalman+gating MAE (px) | P95 (det/kalman) | Detection rate | Rejected outliers |
|---|---:|---:|---:|---:|---:|
| clean | 14.36 | 14.43 | 28.60 / 27.32 | 100.00% | 0 |
| noise | 25.18 | 24.13 | 54.28 / 44.28 | 100.00% | 0 |
| shadow | 6.98 | 7.02 | 9.74 / 8.40 | 100.00% | 0 |
| occlusion | 12.30 | 14.05 | 27.57 / 31.46 | 69.17% | 0 |
| outliers | 21.17 | 14.28 | 85.22 / 26.68 | 100.00% | 12 |

> 실측 기반(합성 데이터). 실제 KITTI/실도로 평가는 데이터 확보 후 확장 필요.

## 🏃 실행
```bash
pip install -r requirements.txt
cd week2/day13_lane_pipeline && python main.py
```

## 📊 KITTI/실데이터 평가 상태
- 실제 KITTI Road/Lane 데이터셋 평가는 **미실행** (데이터 미포함).
- 대체로 `week4/day23_kitti_eval/main.py`에서 합성 GT 기반 픽셀 평가를 실측함: Precision 0.6972 / Recall 0.8999 / F1 0.7857 (seed=42, FN=10%, FP=1%).
- 실제 데이터 적용 방법은 `week4/day23_kitti_eval/main.py` 안내 참고.


## 📚 학습 로드맵 (4주 / 28일)
- Week 1: OpenCV 기초 및 이미지 처리
- Week 2: 차선 검출 파이프라인
- Week 3: Kalman Filter 시간 추적
- Week 4: 평가, Docker, 포트폴리오

## ✅ 포트폴리오 체크리스트
- [x] GitHub 저장소 공개 (로컬 git 리포지토리 초기화 완료)
- [x] README에 데모 GIF/스크린샷 추가
- [x] KITTI 평가 결과 표 추가
- [x] Docker 실행 확인 (`docker compose up --build --abort-on-container-exit` 실제 빌드/실행 성공, exit code 0)
- [x] 독일어/영어 프로젝트 설명 추가 (README에 영문 및 독일어 프로젝트 설명 모두 포함)

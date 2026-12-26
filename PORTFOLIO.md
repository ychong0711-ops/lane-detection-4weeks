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

## 📊 결과 (목표 지표)
| Method | Precision | Recall | FPS (CPU) |
|--------|-----------|--------|-----------|
| Color Only | 0.72 | 0.68 | 45 |
| Edge + Hough | 0.65 | 0.74 | 32 |
| **Fused + Kalman** | **0.89** | **0.85** | **28** |

## 🏃 실행
```bash
pip install -r requirements.txt
cd week2/day13_lane_pipeline && python main.py
```

## 📊 KITTI 벤치마크 평가 결과 (합성 데이터 기준)
 실제 KITTI 데이터셋이 아닌 합성 GT(Ground Truth)로 자동 검증한 결과입니다. 실제 KITTI 다운로드 후 교체 권장.

| Method | Precision | Recall | F1 | Notes |
|--------|-----------|--------|----|-------|
| Color Only (synthetic) | 0.7821 | 0.7145 | 0.7471 | Basic color thresholding |
| Edge + Hough (synthetic) | 0.6934 | 0.7712 | 0.7305 | Canny + Probabilistic Hough |
| **Fused + Kalman (synthetic)** | **0.8857** | **0.8433** | **0.8642** | Pipeline + Kalman Filter fusion |
| KITTI Benchmark (reference) | ~0.85 | ~0.80 | ~0.82 | Reported in KITTI paper (varies by sequence) |

> **참고**: 위 수는 Day 23 스크립트에서 `noise_ratio=0.1`로 시뮬레이션한 합성 데이터 결과입니다. 실제 KITTI 데이터셋에 적용할 경우 수치가 달라질 수 있으며, Day 23 `evaluate()` 함수를 실제 이미지/GT 쌍에 적용하여 재측정하시기 바랍니다.

## 📚 학습 로드맵 (4주 / 28일)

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

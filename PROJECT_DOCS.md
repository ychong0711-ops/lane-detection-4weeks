# 📄 Project Documentation (자동 생성)

## 📁 프로젝트 구조

```
lane_detection_4weeks/
├── week1/   # OpenCV 기초 (Day 1–7)
├── week2/   # 차선 검출 파이프라인 (Day 8–14)
├── week3/   # Kalman Filter (Day 15–21)
├── week4/   # 평가/문서화 (Day 22–28)
├── common/  # 공통 유틸리티
├── data/    # 데이터
└── results/ # 결과물
```

## 📚 Day별 모듈

- `week1/day01_setup/main.py`
- `week1/day02_image_basics/main.py`
- `week1/day03_color_spaces/main.py`
- `week1/day04_roi/main.py`
- `week1/day05_blur_noise/main.py`
- `week1/day06_canny/main.py`
- `week1/day07_week1_review/main.py`
- `week2/day08_color_threshold/main.py`
- `week2/day09_hough/main.py`
- `week2/day10_probabilistic_hough/main.py`
- `week2/day11_roi_mask/main.py`
- `week2/day12_perspective/main.py`
- `week2/day13_lane_pipeline/main.py`
- `week2/day14_week2_review/main.py`
- `week3/day15_kalman_1d/main.py`
- `week3/day16_kalman_lane_position/main.py`
- `week3/day17_state_space/main.py`
- `week3/day18_multi_target/main.py`
- `week3/day19_occlusion/main.py`
- `week3/day20_kalman_hough_fusion/main.py`
- `week3/day21_week3_review/main.py`
- `week4/day22_metrics/main.py`
- `week4/day23_kitti_eval/main.py`
- `week4/day24_optimization/main.py`
- `week4/day25_docker/main.py`
- `week4/day26_documentation/main.py`
- `week4/day27_portfolio/main.py`
- `week4/day28_final_demo/main.py`

## 🏃 실행 방법

```bash
pip install -r requirements.txt
cd week2/day13_lane_pipeline && python main.py
```

## 🐳 Docker

```bash
docker-compose up --build
```
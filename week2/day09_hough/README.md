# Day 9: Hough Transform

## 🎯 목표
표준 Hough Transform으로 엣지 이미지에서 직선을 검출한다.

## 📖 이론
- 직선을 `(ρ, θ)` 파라미터로 표현: `ρ = x·cosθ + y·sinθ`
- 엣지 픽셀마다 가능한 모든 (ρ, θ) 쌍에 투표 → 피크가 직선
- `cv2.HoughLines(edges, rho, theta, threshold)`:
  - `rho`: ρ 해상도 (픽셀 단위)
  - `theta`: θ 해상도 (보통 π/180 = 1°)
  - `threshold`: 직선으로 인정할 최소 투표 수
- 한계: 직선의 **위치**만 주고 **길이/끝점**은 모름 → Day 10에서 해결

## 🏃 실행
```bash
python main.py
```

## 📤 결과물
- `day09_hough.png`: 원본 / 엣지 / Hough 직선 오버레이

## ✏️ 과제
1. threshold를 50, 150, 200으로 바꾸면 직선 수가 어떻게 변할까요?
2. (ρ, θ) 공간에서 피크가 왜 생기는지 직접 투표로 확인해 보세요

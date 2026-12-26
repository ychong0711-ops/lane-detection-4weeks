# Day 6: Canny 엣지 검출

## 🎯 목표
Canny 엣지 검출의 임계값과 파라미터가 결과에 미치는 영향을 이해한다.

## 📖 이론
Canny는 3단계로 동작합니다:
1. **Gaussian Blur** → 노이즈 제거
2. **Gradient 계산** (Sobel) → 기울기 크기/방향
3. **Non-Maximum Suppression + Hysteresis Thresholding** → 얇은 엣지 + 약한 엣지 연결

- `lowThreshold`, `highThreshold`: 보통 `high = 2~3 × low`
- `apertureSize`: Sobel 커널 크기 (3, 5, 7). 클수록 엣지가 두꺼워짐
- 임계값이 낮을수록 엣지 픽셀↑ (노이즈도↑), 높을수록 반대

## 🏃 실행
```bash
python main.py
```

## 📤 결과물
- `day06_canny.png`: 임계값/파라미터별 엣지 비교 + 엣지 픽셀 수 출력

## ✏️ 과제
1. 노이즈가 있는 이미지에서 임계값을 높이면 어떤 변화가 생길까요?
2. `cv2.Canny` 대신 `cv2.Laplacian`과 비교해 보세요

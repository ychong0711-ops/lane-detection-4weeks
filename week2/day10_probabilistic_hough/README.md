# Day 10: Probabilistic Hough Transform

## 🎯 목표
`HoughLinesP`로 선분(끝점 포함)을 검출하고, 기울기로 좌/우 차선을 분류한다.

## 📖 이론
- `cv2.HoughLinesP(edges, rho, theta, threshold, minLineLength, maxLineGap)`
  - 엣지 픽셀의 **부분집합**만 사용 → 빠르고 선분 단위 결과
  - `minLineLength`: 최소 선분 길이, `maxLineGap`: 끊긴 선분 연결 허용 간격
- **좌/우 분류**: 이미지 좌표계(y 아래 방향)에서
  - 왼쪽 차선: 기울기 < 0 (아래→위 이동 시 x 증가)
  - 오른쪽 차선: 기울기 > 0
- **평균 직선**: 같은 차선의 선분들을 평균내 하나의 직선으로 → 노이즈 감소

## 🏃 실행
```bash
python main.py
```

## 📤 결과물
- `day10_houghp.png`: 원본 / 엣지 / 선분+평균 차선 오버레이

## ✏️ 과제
1. `minLineLength`를 20 → 100으로 바꾸면 선분 수가 어떻게 변할까요?
2. 평균 대신 최소자승(linear regression)으로 직선을 피팅해 보세요

# Day 12: Perspective Transform

## 🎯 목표
원근 왜곡을 제거하고 조감도(Bird's Eye View)로 변환한다.

## 📖 이론
- `cv2.getPerspectiveTransform(src, dst)`: 4개 대응점으로 호모그래피 행렬 계산
- `cv2.warpPerspective(img, M, (w, h))`: 행렬 적용
- 변환 후 효과:
  - 기울어진 차선이 **수직선**이 됨 → 검출이 쉬워짐
  - 픽셀 ↔ 실제 거리 관계가 균일해짐 (차선 이탈 거리 계산 가능)
  - 곡선 차선이 직선에 가까워짐
- 실전에서는 카메라 캘리브레이션으로 정확한 변환 행렬을 구함

## 🏃 실행
```bash
python main.py
```

## 📤 결과물
- `day12_perspective.png`: 원본 / 조감도 비교

## ✏️ 과제
1. 변환 후 이미지에서 차선의 x좌표가 일정한지 확인
2. `dst`를 정사각형(예: 400×400)으로 바꾸면 어떤 차이가 생길까요?

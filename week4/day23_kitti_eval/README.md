# Day 23: KITTI 데이터셋 평가

## 🎯 목표
KITTI 데이터셋으로 정량 평가하는 하네스를 구축한다.

## 📖 이론
- **KITTI**: 독일 KIT(Karlsruhe Institute of Technology)가 제공하는 자율주행 벤치마크
- 차선/도로 평가: 픽셀 단위 TP/FP/FN으로 Precision/Recall/F1 계산
- 평가 시각화: TP(초록) / FP(빨강) / FN(파랑) — 오검출 패턴을 한눈에 파악
- 독일 대학원 지원 시 KITTI 평가 경험은 **강력한 포트폴리오**가 됨

## 🏃 실행
```bash
python main.py
```

## 📤 결과물
- `day23_eval_vis.png`: TP/FP/FN 시각화
- Precision/Recall/F1 출력

## ✏️ 과제
1. 실제 KITTI 이미지를 다운로드해 평가해 보세요
2. 노이즈 비율을 0.05, 0.2로 바꿔 F1 변화를 측정해 보세요

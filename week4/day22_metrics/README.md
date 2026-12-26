# Day 22: 평가 지표

## 🎯 목표
Precision, Recall, F1, Accuracy를 직접 구현하고 혼동 행렬을 그린다.

## 📖 이론
- **Precision** = TP / (TP + FP): 검출한 것 중 실제 차선 비율 (오검출 적을수록↑)
- **Recall** = TP / (TP + FN): 실제 차선 중 검출한 비율 (누락 적을수록↑)
- **F1** = 2·P·R / (P + R): Precision과 Recall의 조화평균
- **Accuracy** = (TP + TN) / 전체: 차선 검출처럼 불균형 데이터에서는 misleading
- 자율주행에서는 **Recall가 중요**: 차선을 놓치면( FN) 위험. Precision과 Recall의 트레이드오프를 임계값으로 조절

## 🏃 실행
```bash
python main.py
```

## 📤 결과물
- `day22_confusion_matrix.png`: 혼동 행렬 히트맵

## ✏️ 과제
1. 검출률을 85% → 95%로 높이면 Precision/Recall이 어떻게 변할까요?
2. sklearn의 `classification_report`와 결과를 비교해 보세요

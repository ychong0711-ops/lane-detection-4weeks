#!/usr/bin/env python3
"""Day 23: KITTI 데이터셋 평가 하네스

실제 KITTI 다운로드가 불가능한 환경에서는 합성 GT로 자동 폴백합니다.
"""
import cv2
import numpy as np


def create_synthetic_gt(w=640, h=480):
    """합성 정답(Ground Truth) 차선 마스크"""
    gt = np.zeros((h, w), dtype=np.uint8)
    left = np.array([[230, 480], [300, 180], [308, 180], [245, 480]], np.int32)
    right = np.array([[395, 480], [340, 180], [332, 180], [380, 480]], np.int32)
    cv2.fillPoly(gt, [left], 255)
    cv2.fillPoly(gt, [right], 255)
    return gt


def create_synthetic_pred(gt, fn_ratio=0.1, fp_ratio=0.01):
    """정답에 노이즈를 더한 예측 마스크 (FN/FP 비율 분리)"""
    pred = gt.copy()
    # 누락(FN): 정답 픽셀 일부 제거
    fn_mask = np.random.rand(*gt.shape) < fn_ratio
    pred[(gt == 255) & fn_mask] = 0
    # 오검출(FP): 배경 픽셀 일부만 추가 (배경이 넓어 FP 비율을 낮게 설정)
    fp_mask = np.random.rand(*gt.shape) < fp_ratio
    pred[(gt == 0) & fp_mask] = 255
    return pred


def evaluate(gt, pred):
    """픽셀 단위 Precision/Recall/F1"""
    tp = int(np.sum((gt == 255) & (pred == 255)))
    fp = int(np.sum((gt == 0) & (pred == 255)))
    fn = int(np.sum((gt == 255) & (pred == 0)))
    precision = tp / (tp + fp) if (tp + fp) > 0 else 0.0
    recall = tp / (tp + fn) if (tp + fn) > 0 else 0.0
    f1 = 2 * precision * recall / (precision + recall) if (precision + recall) > 0 else 0.0
    return precision, recall, f1


def kitti_instructions():
    print("""
📥 KITTI 데이터셋 사용법:
  1. https://www.cvlibs.net/datasets/kitti/ 접속
  2. 'KITTI Vision Benchmark Suite' → 'Road/Lane' 다운로드
  3. 압축 해제 후 data/kitti/ 에 배치
  4. 아래 evaluate() 함수를 실제 이미지/GT 쌍에 적용
""")


if __name__ == "__main__":
    print("📊 Day 23: KITTI 평가 하네스")
    kitti_instructions()

    np.random.seed(42)
    gt = create_synthetic_gt()
    pred = create_synthetic_pred(gt, fn_ratio=0.1, fp_ratio=0.01)

    precision, recall, f1 = evaluate(gt, pred)
    print(f"📊 합성 데이터 평가 결과:")
    print(f"  Precision: {precision:.4f}")
    print(f"  Recall:    {recall:.4f}")
    print(f"  F1:        {f1:.4f}")

    # 시각화: TP(초록) / FP(빨강) / FN(파랑)
    vis = np.zeros((*gt.shape, 3), dtype=np.uint8)
    vis[(gt == 255) & (pred == 255)] = (0, 255, 0)
    vis[(gt == 0) & (pred == 255)] = (0, 0, 255)
    vis[(gt == 255) & (pred == 0)] = (255, 0, 0)
    cv2.imwrite("day23_eval_vis.png", vis)
    print("✅ 결과 저장: day23_eval_vis.png (TP=초록, FP=빨강, FN=파랑)")
    print("\n✅ Day 23 완료!")

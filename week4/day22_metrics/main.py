#!/usr/bin/env python3
"""Day 22: 평가 지표 구현 - Precision / Recall / F1 / Confusion Matrix"""
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

import numpy as np


def confusion_matrix(y_true, y_pred):
    """이진 분류 혼동 행렬 [[TN, FP], [FN, TP]]"""
    tp = int(np.sum((y_true == 1) & (y_pred == 1)))
    tn = int(np.sum((y_true == 0) & (y_pred == 0)))
    fp = int(np.sum((y_true == 0) & (y_pred == 1)))
    fn = int(np.sum((y_true == 1) & (y_pred == 0)))
    return np.array([[tn, fp], [fn, tp]])


def compute_metrics(cm):
    tn, fp, fn, tp = cm[0, 0], cm[0, 1], cm[1, 0], cm[1, 1]
    precision = tp / (tp + fp) if (tp + fp) > 0 else 0.0
    recall = tp / (tp + fn) if (tp + fn) > 0 else 0.0
    f1 = 2 * precision * recall / (precision + recall) if (precision + recall) > 0 else 0.0
    accuracy = (tp + tn) / (tp + tn + fp + fn)
    return {"precision": precision, "recall": recall, "f1": f1, "accuracy": accuracy}


def plot_confusion_matrix(cm, title="Confusion Matrix"):
    fig, ax = plt.subplots(figsize=(6, 5))
    im = ax.imshow(cm, cmap="Blues")
    ax.set_xticks([0, 1])
    ax.set_yticks([0, 1])
    ax.set_xticklabels(["Pred: Negative", "Pred: Positive"])
    ax.set_yticklabels(["True: Negative", "True: Positive"])
    ax.set_title(title)
    for i in range(2):
        for j in range(2):
            ax.text(j, i, str(cm[i, j]), ha="center", va="center",
                    color="white" if cm[i, j] > cm.max() / 2 else "black",
                    fontsize=16)
    plt.colorbar(im, ax=ax)
    plt.tight_layout()
    plt.savefig("day22_confusion_matrix.png", dpi=150)
    plt.close()
    print("✅ 결과 저장: day22_confusion_matrix.png")


if __name__ == "__main__":
    print("📊 Day 22: 평가 지표")
    np.random.seed(42)

    # 시뮬레이션: 1000개 픽셀, 실제 차선 200개
    y_true = np.array([1] * 200 + [0] * 800)
    # 검출기: 차선 픽셀의 85% 검출, 비차선의 5% 오검출
    y_pred = np.array([1] * 170 + [0] * 30 + [1] * 40 + [0] * 760)
    np.random.shuffle(y_true)
    np.random.shuffle(y_pred)

    cm = confusion_matrix(y_true, y_pred)
    metrics = compute_metrics(cm)

    print(f"📊 Confusion Matrix:\n{cm}")
    for name, val in metrics.items():
        print(f"  {name}: {val:.4f}")

    plot_confusion_matrix(cm)
    print("\n✅ Day 22 완료!")

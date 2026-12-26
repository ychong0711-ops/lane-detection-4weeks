#!/usr/bin/env python3
"""Day 10: Probabilistic Hough + 기울기 기반 좌/우 차선 분류"""
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

import cv2
import numpy as np


def create_road_image():
    img = np.zeros((480, 640, 3), dtype=np.uint8)
    img[:] = (45, 45, 45)
    road = np.array([[100, 480], [540, 480], [400, 180], [240, 180]], np.int32)
    cv2.fillPoly(img, [road], (60, 60, 60))
    left = np.array([[230, 480], [300, 180], [308, 180], [245, 480]], np.int32)
    right = np.array([[395, 480], [340, 180], [332, 180], [380, 480]], np.int32)
    cv2.fillPoly(img, [left], (255, 255, 255))
    cv2.fillPoly(img, [right], (255, 255, 255))
    return img


def classify_and_average(lines):
    """기울기 부호로 좌/우 차선 분류 후 평균 직선 계산"""
    left_pts, right_pts = [], []
    if lines is None:
        return None, None

    for seg in lines.reshape(-1, 4):
        x1, y1, x2, y2 = seg
        if x1 == x2:
            continue
        slope = (y2 - y1) / (x2 - x1)
        if abs(slope) < 0.3:  # 수평선 제외
            continue
        # 이미지 좌표계(y 아래 방향): 왼쪽 차선 기울기 < 0, 오른쪽 > 0
        (left_pts if slope < 0 else right_pts).append(seg)

    def average(pts):
        if not pts:
            return None
        x1 = int(np.mean([p[0] for p in pts]))
        y1 = int(np.mean([p[1] for p in pts]))
        x2 = int(np.mean([p[2] for p in pts]))
        y2 = int(np.mean([p[3] for p in pts]))
        return (x1, y1, x2, y2)

    return average(left_pts), average(right_pts)


if __name__ == "__main__":
    print("📐 Day 10: Probabilistic Hough")

    img = create_road_image()
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    edges = cv2.Canny(cv2.GaussianBlur(gray, (5, 5), 0), 50, 150)

    lines = cv2.HoughLinesP(edges, 1, np.pi / 180, threshold=60,
                            minLineLength=40, maxLineGap=20)
    print(f"📊 검출된 선분 수: {0 if lines is None else len(lines)}")

    left, right = classify_and_average(lines)
    print(f"📊 왼쪽 차선 (평균): {left}")
    print(f"📊 오른쪽 차선 (평균): {right}")

    result = img.copy()
    if lines is not None:
        for seg in lines.reshape(-1, 4):
            cv2.line(result, (seg[0], seg[1]), (seg[2], seg[3]), (0, 0, 255), 1)
    if left:
        cv2.line(result, (left[0], left[1]), (left[2], left[3]), (0, 255, 0), 4)
    if right:
        cv2.line(result, (right[0], right[1]), (right[2], right[3]), (0, 255, 0), 4)

    fig, axes = plt.subplots(1, 3, figsize=(18, 6))
    axes[0].imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
    axes[0].set_title("Original")
    axes[0].axis("off")

    axes[1].imshow(edges, cmap="gray")
    axes[1].set_title("Canny Edges")
    axes[1].axis("off")

    axes[2].imshow(cv2.cvtColor(result, cv2.COLOR_BGR2RGB))
    axes[2].set_title("Segments (red) + Averaged Lanes (green)")
    axes[2].axis("off")

    plt.tight_layout()
    plt.savefig("day10_houghp.png", dpi=150)
    plt.close()
    print("✅ 결과 저장: day10_houghp.png")
    print("\n✅ Day 10 완료!")

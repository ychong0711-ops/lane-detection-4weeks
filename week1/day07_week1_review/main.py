#!/usr/bin/env python3
"""Day 7: Week 1 복습 미니 프로젝트 - 엣지 검출 파이프라인"""
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

import cv2
import numpy as np


def create_road_image(w=640, h=480):
    img = np.zeros((h, w, 3), dtype=np.uint8)
    img[:] = (45, 45, 45)
    road = np.array([[100, 480], [540, 480], [400, 180], [240, 180]], np.int32)
    cv2.fillPoly(img, [road], (60, 60, 60))
    left = np.array([[230, 480], [300, 180], [308, 180], [245, 480]], np.int32)
    right = np.array([[395, 480], [340, 180], [332, 180], [380, 480]], np.int32)
    cv2.fillPoly(img, [left], (255, 255, 255))
    cv2.fillPoly(img, [right], (255, 255, 255))
    # 노란색 중앙선
    center = np.array([[312, 480], [319, 180], [321, 180], [315, 480]], np.int32)
    cv2.fillPoly(img, [center], (0, 220, 255))
    return img


def edge_pipeline(img):
    """Week 1 복습: 그레이스케일 → 블러 → Canny"""
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)
    edges = cv2.Canny(blurred, 50, 150)
    return gray, blurred, edges


if __name__ == "__main__":
    print("📝 Day 7: Week 1 복습 미니 프로젝트")

    img = create_road_image()
    gray, blurred, edges = edge_pipeline(img)

    fig, axes = plt.subplots(1, 4, figsize=(20, 5))
    axes[0].imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
    axes[0].set_title("1. Original")
    axes[0].axis("off")

    axes[1].imshow(gray, cmap="gray")
    axes[1].set_title("2. Grayscale")
    axes[1].axis("off")

    axes[2].imshow(blurred, cmap="gray")
    axes[2].set_title("3. Gaussian Blur")
    axes[2].axis("off")

    axes[3].imshow(edges, cmap="gray")
    axes[3].set_title("4. Canny Edges")
    axes[3].axis("off")

    plt.tight_layout()
    plt.savefig("day07_pipeline.png", dpi=150)
    plt.close()

    print(f"✅ 결과 저장: day07_pipeline.png")
    print(f"📊 엣지 픽셀 수: {np.count_nonzero(edges)} / {edges.size}")
    print("\n✅ Day 7 완료! Week 1 복습 완료 🎉")

#!/usr/bin/env python3
"""Day 9: 표준 Hough Transform으로 직선 검출"""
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


def hough_lines(edges, threshold=100):
    """표준 Hough: (ρ, θ) 파라미터 공간에서 직선 검출"""
    lines = cv2.HoughLines(edges, 1, np.pi / 180, threshold)
    return lines


def draw_lines(img, lines, max_lines=10):
    out = img.copy()
    if lines is None:
        return out
    for i, line in enumerate(lines[:max_lines]):
        rho, theta = line[0]
        a, b = np.cos(theta), np.sin(theta)
        x0, y0 = a * rho, b * rho
        x1, y1 = int(x0 + 1000 * (-b)), int(y0 + 1000 * a)
        x2, y2 = int(x0 - 1000 * (-b)), int(y0 - 1000 * a)
        cv2.line(out, (x1, y1), (x2, y2), (0, 0, 255), 2)
    return out


if __name__ == "__main__":
    print("📐 Day 9: Hough Transform")

    img = create_road_image()
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    edges = cv2.Canny(cv2.GaussianBlur(gray, (5, 5), 0), 50, 150)

    lines = hough_lines(edges, threshold=100)
    print(f"📊 검출된 직선 수: {0 if lines is None else len(lines)}")

    result = draw_lines(img, lines)

    fig, axes = plt.subplots(1, 3, figsize=(18, 6))
    axes[0].imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
    axes[0].set_title("Original")
    axes[0].axis("off")

    axes[1].imshow(edges, cmap="gray")
    axes[1].set_title("Canny Edges")
    axes[1].axis("off")

    axes[2].imshow(cv2.cvtColor(result, cv2.COLOR_BGR2RGB))
    axes[2].set_title("Hough Lines (top 10)")
    axes[2].axis("off")

    plt.tight_layout()
    plt.savefig("day09_hough.png", dpi=150)
    plt.close()
    print("✅ 결과 저장: day09_hough.png")
    print("\n✅ Day 9 완료!")

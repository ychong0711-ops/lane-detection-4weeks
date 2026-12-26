#!/usr/bin/env python3
"""Day 6: Canny 엣지 검출 - 임계값/파라미터 튜닝"""
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

import cv2
import numpy as np


def create_road_image():
    img = np.zeros((400, 600, 3), dtype=np.uint8)
    img[:] = (45, 45, 45)
    road = np.array([[90, 400], [510, 400], [380, 150], [220, 150]], np.int32)
    cv2.fillPoly(img, [road], (60, 60, 60))
    left = np.array([[210, 400], [280, 150], [288, 150], [225, 400]], np.int32)
    right = np.array([[390, 400], [320, 150], [312, 150], [375, 400]], np.int32)
    cv2.fillPoly(img, [left], (255, 255, 255))
    cv2.fillPoly(img, [right], (255, 255, 255))
    return img


def compare_canny(img):
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)

    configs = [
        ("Low (30, 90)", 30, 90, 3),
        ("Medium (50, 150)", 50, 150, 3),
        ("High (100, 300)", 100, 300, 3),
        ("Aperture 5", 50, 150, 5),
        ("Aperture 7", 50, 150, 7),
        ("No Blur", 50, 150, 3),
    ]

    fig, axes = plt.subplots(2, 3, figsize=(15, 10))
    axes[0, 0].imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
    axes[0, 0].set_title("Original")
    axes[0, 0].axis("off")

    for ax, (title, low, high, ap) in zip(axes.flat[1:], configs):
        src = gray if title == "No Blur" else blurred
        edges = cv2.Canny(src, low, high, apertureSize=ap)
        ax.imshow(edges, cmap="gray")
        ax.set_title(f"Canny {title}")
        ax.axis("off")
        print(f"  {title}: 엣지 픽셀 = {np.count_nonzero(edges)}")

    plt.tight_layout()
    plt.savefig("day06_canny.png", dpi=150)
    plt.close()
    print("✅ 결과 저장: day06_canny.png")


if __name__ == "__main__":
    print("🔍 Day 6: Canny 엣지 검출")
    img = create_road_image()
    compare_canny(img)
    print("\n✅ Day 6 완료!")

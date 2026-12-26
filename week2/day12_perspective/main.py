#!/usr/bin/env python3
"""Day 12: Perspective Transform (Bird's Eye View)"""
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


def bird_eye_view(img):
    h, w = img.shape[:2]
    # 원본 사다리꼴 → 직사각형
    src = np.array([[int(w * 0.10), h],
                    [int(w * 0.90), h],
                    [int(w * 0.55), int(h * 0.60)],
                    [int(w * 0.45), int(h * 0.60)]], dtype=np.float32)
    dst = np.array([[0, h], [w, h], [w, 0], [0, 0]], dtype=np.float32)

    M = cv2.getPerspectiveTransform(src, dst)
    warped = cv2.warpPerspective(img, M, (w, h))
    return warped, src


if __name__ == "__main__":
    print("🦅 Day 12: Perspective Transform")

    img = create_road_image()
    warped, src = bird_eye_view(img)

    # 원본에 변환 영역 표시
    overlay = img.copy()
    cv2.polylines(overlay, [src.astype(np.int32)], True, (0, 255, 0), 3)

    fig, axes = plt.subplots(1, 2, figsize=(14, 6))
    axes[0].imshow(cv2.cvtColor(overlay, cv2.COLOR_BGR2RGB))
    axes[0].set_title("Original + Source Region")
    axes[0].axis("off")

    axes[1].imshow(cv2.cvtColor(warped, cv2.COLOR_BGR2RGB))
    axes[1].set_title("Bird's Eye View (lanes become vertical)")
    axes[1].axis("off")

    plt.tight_layout()
    plt.savefig("day12_perspective.png", dpi=150)
    plt.close()
    print("✅ 결과 저장: day12_perspective.png")
    print("\n✅ Day 12 완료!")

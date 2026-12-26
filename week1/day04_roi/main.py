#!/usr/bin/env python3
"""Day 4: ROI (관심 영역) 자르기 및 사다리꼴 마스크"""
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


def get_trapezoid(w, h):
    """도로 원근에 맞춘 사다리꼴 ROI"""
    return np.array([[int(w * 0.10), h],
                     [int(w * 0.45), int(h * 0.60)],
                     [int(w * 0.55), int(h * 0.60)],
                     [int(w * 0.90), h]], np.int32)


def apply_roi(img):
    h, w = img.shape[:2]
    roi = get_trapezoid(w, h)

    # 사다리꼴 마스크 생성
    mask = np.zeros(img.shape[:2], dtype=np.uint8)
    cv2.fillPoly(mask, [roi], 255)

    # 마스크 적용 (ROI 밖은 검은색)
    masked = cv2.bitwise_and(img, img, mask=mask)

    # 직사각형 크롭
    y1, y2 = int(h * 0.60), h
    x1, x2 = int(w * 0.10), int(w * 0.90)
    cropped = img[y1:y2, x1:x2]

    # 시각화
    overlay = img.copy()
    cv2.polylines(overlay, [roi], True, (0, 255, 0), 3)
    cv2.rectangle(overlay, (x1, y1), (x2, y2), (0, 0, 255), 2)

    fig, axes = plt.subplots(1, 3, figsize=(18, 6))
    axes[0].imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
    axes[0].set_title("Original")
    axes[0].axis("off")

    axes[1].imshow(cv2.cvtColor(masked, cv2.COLOR_BGR2RGB))
    axes[1].set_title("Trapezoid ROI Mask")
    axes[1].axis("off")

    axes[2].imshow(cv2.cvtColor(cropped, cv2.COLOR_BGR2RGB))
    axes[2].set_title("Rectangle Crop")
    axes[2].axis("off")

    plt.tight_layout()
    plt.savefig("day04_roi.png", dpi=150)
    plt.close()
    print("✅ 결과 저장: day04_roi.png")

    cv2.imwrite("day04_overlay.png", overlay)
    print("✅ 결과 저장: day04_overlay.png")


if __name__ == "__main__":
    print("✂️  Day 4: ROI")
    img = create_road_image()
    apply_roi(img)
    print("\n✅ Day 4 완료!")

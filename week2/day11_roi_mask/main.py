#!/usr/bin/env python3
"""Day 11: ROI 마스크 + Hough 미니 파이프라인"""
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
    # ROI 밖 노이즈 (건물/표지판 흉내)
    cv2.rectangle(img, (30, 40), (120, 130), (200, 200, 200), -1)
    cv2.rectangle(img, (520, 30), (610, 120), (180, 180, 180), -1)
    return img


def get_trapezoid(w, h):
    return np.array([[int(w * 0.10), h],
                     [int(w * 0.45), int(h * 0.60)],
                     [int(w * 0.55), int(h * 0.60)],
                     [int(w * 0.90), h]], np.int32)


def run_pipeline(img):
    h, w = img.shape[:2]
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    edges = cv2.Canny(cv2.GaussianBlur(gray, (5, 5), 0), 50, 150)

    # ROI 마스크 적용
    mask = np.zeros((h, w), dtype=np.uint8)
    cv2.fillPoly(mask, [get_trapezoid(w, h)], 255)
    edges_roi = cv2.bitwise_and(edges, edges, mask=mask)

    lines = cv2.HoughLinesP(edges_roi, 1, np.pi / 180, 60,
                            minLineLength=40, maxLineGap=20)
    return edges, edges_roi, lines


if __name__ == "__main__":
    print("✂️  Day 11: ROI 마스크 파이프라인")

    img = create_road_image()
    edges, edges_roi, lines = run_pipeline(img)
    print(f"📊 ROI 적용 후 선분 수: {0 if lines is None else len(lines)}")

    result = img.copy()
    if lines is not None:
        for seg in lines.reshape(-1, 4):
            cv2.line(result, (seg[0], seg[1]), (seg[2], seg[3]), (0, 255, 0), 2)

    fig, axes = plt.subplots(1, 4, figsize=(20, 5))
    axes[0].imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
    axes[0].set_title("Original (with noise)")
    axes[0].axis("off")

    axes[1].imshow(edges, cmap="gray")
    axes[1].set_title("Edges (no ROI)")
    axes[1].axis("off")

    axes[2].imshow(edges_roi, cmap="gray")
    axes[2].set_title("Edges (with ROI)")
    axes[2].axis("off")

    axes[3].imshow(cv2.cvtColor(result, cv2.COLOR_BGR2RGB))
    axes[3].set_title("Detected Lanes")
    axes[3].axis("off")

    plt.tight_layout()
    plt.savefig("day11_roi_pipeline.png", dpi=150)
    plt.close()
    print("✅ 결과 저장: day11_roi_pipeline.png")
    print("\n✅ Day 11 완료!")

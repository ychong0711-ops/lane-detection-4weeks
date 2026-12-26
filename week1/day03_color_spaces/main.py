#!/usr/bin/env python3
"""Day 3: 색상 공간 변환 및 차선에 적합한 범위 탐색"""
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

import cv2
import numpy as np


def create_lane_image():
    """흰색/노란색 차선이 있는 이미지 생성"""
    img = np.zeros((400, 600, 3), dtype=np.uint8)
    img[:] = (50, 50, 50)  # 아스팔트

    cv2.rectangle(img, (150, 300), (180, 100), (255, 255, 255), -1)  # 흰색
    cv2.rectangle(img, (420, 300), (450, 100), (0, 200, 255), -1)    # 노란색 (BGR)
    cv2.rectangle(img, (0, 200), (600, 250), (30, 30, 30), -1)       # 그림자

    return img


def compare_color_spaces(img):
    """여러 색상 공간 비교 + 흰색/노란색 마스크"""
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    hls = cv2.cvtColor(img, cv2.COLOR_BGR2HLS)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    fig, axes = plt.subplots(3, 3, figsize=(15, 15))

    axes[0, 0].imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
    axes[0, 0].set_title("Original (RGB)")
    axes[0, 0].axis("off")

    axes[0, 1].imshow(hsv[:, :, 0], cmap="hsv")
    axes[0, 1].set_title("HSV - Hue")
    axes[0, 1].axis("off")

    axes[0, 2].imshow(hsv[:, :, 1], cmap="gray")
    axes[0, 2].set_title("HSV - Saturation")
    axes[0, 2].axis("off")

    axes[1, 0].imshow(hsv[:, :, 2], cmap="gray")
    axes[1, 0].set_title("HSV - Value")
    axes[1, 0].axis("off")

    axes[1, 1].imshow(hls[:, :, 1], cmap="gray")
    axes[1, 1].set_title("HLS - Lightness")
    axes[1, 1].axis("off")

    axes[1, 2].imshow(hls[:, :, 2], cmap="gray")
    axes[1, 2].set_title("HLS - Saturation")
    axes[1, 2].axis("off")

    axes[2, 0].imshow(gray, cmap="gray")
    axes[2, 0].set_title("Grayscale")
    axes[2, 0].axis("off")

    # 흰색 차선 검출 (HSV: 낮은 채도 + 높은 명도)
    white_lower = np.array([0, 0, 180])
    white_upper = np.array([180, 40, 255])
    white_mask = cv2.inRange(hsv, white_lower, white_upper)
    axes[2, 1].imshow(white_mask, cmap="gray")
    axes[2, 1].set_title("White Lane Mask (HSV)")
    axes[2, 1].axis("off")

    # 노란색 차선 검출 (HSV: H 20~35)
    yellow_lower = np.array([18, 80, 80])
    yellow_upper = np.array([35, 255, 255])
    yellow_mask = cv2.inRange(hsv, yellow_lower, yellow_upper)
    axes[2, 2].imshow(yellow_mask, cmap="gray")
    axes[2, 2].set_title("Yellow Lane Mask (HSV)")
    axes[2, 2].axis("off")

    plt.tight_layout()
    plt.savefig("day03_color_spaces.png", dpi=150)
    plt.close()
    print("✅ 결과 저장: day03_color_spaces.png")


if __name__ == "__main__":
    print("🎨 Day 3: 색상 공간")
    img = create_lane_image()
    compare_color_spaces(img)
    print("\n✅ Day 3 완료!")

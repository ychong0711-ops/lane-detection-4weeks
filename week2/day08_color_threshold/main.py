#!/usr/bin/env python3
"""Day 8: 색상 임계값으로 흰색/노란색 차선 마스크 생성"""
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

import cv2
import numpy as np


def create_road_image():
    img = np.zeros((400, 640, 3), dtype=np.uint8)
    img[:] = (50, 50, 50)
    # 흰색 차선
    cv2.rectangle(img, (120, 350), (150, 80), (255, 255, 255), -1)
    # 노란색 차선 (BGR)
    cv2.rectangle(img, (300, 350), (330, 80), (0, 200, 255), -1)
    # 그림자 영역
    cv2.rectangle(img, (0, 180), (640, 230), (30, 30, 30), -1)
    return img


def lane_masks(img):
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

    # 흰색: 낮은 채도 + 높은 명도
    white = cv2.inRange(hsv, np.array([0, 0, 180]), np.array([180, 40, 255]))
    # 노란색: H 20~35
    yellow = cv2.inRange(hsv, np.array([18, 80, 80]), np.array([35, 255, 255]))

    combined = cv2.bitwise_or(white, yellow)
    return white, yellow, combined


if __name__ == "__main__":
    print("🎨 Day 8: 색상 임계값")

    img = create_road_image()
    white, yellow, combined = lane_masks(img)

    fig, axes = plt.subplots(1, 4, figsize=(20, 5))
    axes[0].imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
    axes[0].set_title("Original")
    axes[0].axis("off")

    axes[1].imshow(white, cmap="gray")
    axes[1].set_title("White Mask")
    axes[1].axis("off")

    axes[2].imshow(yellow, cmap="gray")
    axes[2].set_title("Yellow Mask")
    axes[2].axis("off")

    axes[3].imshow(combined, cmap="gray")
    axes[3].set_title("Combined")
    axes[3].axis("off")

    plt.tight_layout()
    plt.savefig("day08_masks.png", dpi=150)
    plt.close()
    print("✅ 결과 저장: day08_masks.png")

    print(f"📊 흰색 픽셀: {np.count_nonzero(white)}, "
          f"노란색 픽셀: {np.count_nonzero(yellow)}")
    print("\n✅ Day 8 완료!")

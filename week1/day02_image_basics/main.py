#!/usr/bin/env python3
"""Day 2: 이미지 읽기/쓰기/표시 및 색상 채널"""
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

import cv2
import numpy as np


def create_synthetic_road_image():
    """차선이 있는 합성 도로 이미지 생성"""
    img = np.zeros((400, 600, 3), dtype=np.uint8)
    img[:] = (40, 40, 40)  # 아스팔트

    # 흰색 차선 (왼쪽, 사선으로 원근감 표현)
    pts_left = np.array([[200, 400], [280, 200], [290, 200], [215, 400]],
                        dtype=np.int32)
    cv2.fillPoly(img, [pts_left], (255, 255, 255))

    # 흰색 차선 (오른쪽)
    pts_right = np.array([[400, 400], [320, 200], [310, 200], [385, 400]],
                         dtype=np.int32)
    cv2.fillPoly(img, [pts_right], (255, 255, 255))

    # 노란색 중앙선 (BGR)
    pts_center = np.array([[298, 400], [299, 200], [302, 200], [303, 400]],
                          dtype=np.int32)
    cv2.fillPoly(img, [pts_center], (0, 220, 255))

    return img


def explore_color_channels(img):
    """색상 채널 분리 및 분석"""
    B, G, R = cv2.split(img)

    fig, axes = plt.subplots(2, 3, figsize=(15, 10))

    axes[0, 0].imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
    axes[0, 0].set_title("Original (BGR→RGB)")
    axes[0, 0].axis("off")

    axes[0, 1].imshow(B, cmap="gray")
    axes[0, 1].set_title("Blue Channel")
    axes[0, 1].axis("off")

    axes[0, 2].imshow(G, cmap="gray")
    axes[0, 2].set_title("Green Channel")
    axes[0, 2].axis("off")

    axes[1, 0].imshow(R, cmap="gray")
    axes[1, 0].set_title("Red Channel")
    axes[1, 0].axis("off")

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    axes[1, 1].imshow(gray, cmap="gray")
    axes[1, 1].set_title("Grayscale")
    axes[1, 1].axis("off")

    colors = ("b", "g", "r")
    for i, color in enumerate(colors):
        hist = cv2.calcHist([img], [i], None, [256], [0, 256])
        axes[1, 2].plot(hist, color=color)
    axes[1, 2].set_title("Color Histogram")
    axes[1, 2].set_xlabel("Pixel Value")
    axes[1, 2].set_ylabel("Count")
    axes[1, 2].grid(True, alpha=0.3)

    plt.tight_layout()
    plt.savefig("day02_color_channels.png", dpi=150)
    plt.close()
    print("✅ 결과 저장: day02_color_channels.png")


if __name__ == "__main__":
    print("🖼️  Day 2: 이미지 기초")

    img = create_synthetic_road_image()
    cv2.imwrite("synthetic_road.png", img)
    print("✅ 합성 도로 이미지 생성: synthetic_road.png")

    explore_color_channels(img)

    print("\n📊 이미지 정보:")
    print(f"   크기: {img.shape}")
    print(f"   데이터 타입: {img.dtype}")
    print(f"   픽셀 값 범위: [{img.min()}, {img.max()}]")

    print("\n✅ Day 2 완료!")

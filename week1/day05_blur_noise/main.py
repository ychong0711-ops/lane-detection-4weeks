#!/usr/bin/env python3
"""Day 5: 블러(노이즈 제거) - Gaussian / Median / Bilateral 비교"""
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

import cv2
import numpy as np


def add_noise(img, sigma=25):
    """가우시안 노이즈 추가"""
    noise = np.random.normal(0, sigma, img.shape).astype(np.int16)
    return np.clip(img.astype(np.int16) + noise, 0, 255).astype(np.uint8)


def create_test_image():
    img = np.zeros((300, 500, 3), dtype=np.uint8)
    img[:] = (60, 60, 60)
    cv2.rectangle(img, (100, 80), (400, 220), (255, 255, 255), -1)
    cv2.circle(img, (250, 150), 40, (0, 0, 255), -1)
    return img


def compare_blurs(img):
    noisy = add_noise(img)

    gaussian = cv2.GaussianBlur(noisy, (9, 9), 0)
    median = cv2.medianBlur(noisy, 9)
    bilateral = cv2.bilateralFilter(noisy, 9, 75, 75)

    fig, axes = plt.subplots(2, 3, figsize=(15, 10))
    titles = ["Original", "Noisy", "Gaussian (9×9)",
              "Median (9×9)", "Bilateral", "Noisy Gray"]
    images = [img, noisy, gaussian, median, bilateral,
              cv2.cvtColor(noisy, cv2.COLOR_BGR2GRAY)]

    for ax, im, title in zip(axes.flat, images, titles):
        if len(im.shape) == 3:
            ax.imshow(cv2.cvtColor(im, cv2.COLOR_BGR2RGB))
        else:
            ax.imshow(im, cmap="gray")
        ax.set_title(title)
        ax.axis("off")

    plt.tight_layout()
    plt.savefig("day05_blur.png", dpi=150)
    plt.close()
    print("✅ 결과 저장: day05_blur.png")


if __name__ == "__main__":
    print("🌫️  Day 5: 블러")
    img = create_test_image()
    compare_blurs(img)
    print("\n✅ Day 5 완료!")

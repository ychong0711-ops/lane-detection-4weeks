#!/usr/bin/env python3
"""Day 14: Week 2 복습 - 다양한 환경에서 파이프라인 강건성 테스트"""
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

import cv2
import numpy as np


def create_road_image(w=640, h=480, noise=0, shadow=False, dark=False):
    img = np.zeros((h, w, 3), dtype=np.uint8)
    img[:] = (45, 45, 45)
    road = np.array([[100, 480], [540, 480], [400, 180], [240, 180]], np.int32)
    cv2.fillPoly(img, [road], (60, 60, 60))
    left = np.array([[230, 480], [300, 180], [308, 180], [245, 480]], np.int32)
    right = np.array([[395, 480], [340, 180], [332, 180], [380, 480]], np.int32)
    cv2.fillPoly(img, [left], (255, 255, 255))
    cv2.fillPoly(img, [right], (255, 255, 255))
    if shadow:
        cv2.rectangle(img, (0, 200), (w, 260), (25, 25, 25), -1)
    if dark:
        img = (img * 0.45).astype(np.uint8)
    if noise > 0:
        n = np.random.normal(0, noise, img.shape).astype(np.int16)
        img = np.clip(img.astype(np.int16) + n, 0, 255).astype(np.uint8)
    return img


def detect(img):
    """Day 13 파이프라인"""
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    white = cv2.inRange(hsv, np.array([0, 0, 180]), np.array([180, 40, 255]))
    yellow = cv2.inRange(hsv, np.array([18, 80, 80]), np.array([35, 255, 255]))
    mask = cv2.bitwise_or(white, yellow)

    h, w = mask.shape
    roi = np.array([[int(w * 0.10), h], [int(w * 0.45), int(h * 0.60)],
                    [int(w * 0.55), int(h * 0.60)], [int(w * 0.90), h]], np.int32)
    m = np.zeros_like(mask)
    cv2.fillPoly(m, [roi], 255)
    mask = cv2.bitwise_and(mask, m)

    edges = cv2.Canny(mask, 50, 150)
    lines = cv2.HoughLinesP(edges, 1, np.pi / 180, 60,
                            minLineLength=40, maxLineGap=20)

    left_pts, right_pts = [], []
    if lines is not None:
        for seg in lines.reshape(-1, 4):
            x1, y1, x2, y2 = seg
            if x1 == x2:
                continue
            slope = (y2 - y1) / (x2 - x1)
            if abs(slope) < 0.3:
                continue
            (left_pts if slope < 0 else right_pts).append(seg)

    def avg(pts):
        if not pts:
            return None
        return (int(np.mean([p[0] for p in pts])), int(np.mean([p[1] for p in pts])),
                int(np.mean([p[2] for p in pts])), int(np.mean([p[3] for p in pts])))

    return avg(left_pts), avg(right_pts)


if __name__ == "__main__":
    print("📝 Day 14: Week 2 복습 - 강건성 테스트")

    scenes = {
        "Normal": create_road_image(),
        "Shadow": create_road_image(shadow=True),
        "Noise": create_road_image(noise=25),
        "Night": create_road_image(dark=True),
    }

    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    for ax, (name, img) in zip(axes.flat, scenes.items()):
        left, right = detect(img)
        success = left is not None and right is not None
        out = img.copy()
        for lane in (left, right):
            if lane:
                cv2.line(out, (lane[0], lane[1]), (lane[2], lane[3]), (0, 255, 0), 4)
        ax.imshow(cv2.cvtColor(out, cv2.COLOR_BGR2RGB))
        ax.set_title(f"{name}: {'✅ OK' if success else '❌ FAIL'}")
        ax.axis("off")
        print(f"  {name}: {'✅ 검출 성공' if success else '❌ 검출 실패'}")

    plt.tight_layout()
    plt.savefig("day14_robustness.png", dpi=150)
    plt.close()
    print("✅ 결과 저장: day14_robustness.png")
    print("\n✅ Day 14 완료! Week 2 복습 완료 🎉")

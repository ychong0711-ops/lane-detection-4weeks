#!/usr/bin/env python3
"""Day 24: 성능 최적화 - 해상도별 FPS 벤치마크"""
import time

import cv2
import numpy as np


def create_road_image(w, h):
    img = np.zeros((h, w, 3), dtype=np.uint8)
    img[:] = (45, 45, 45)
    road = np.array([[int(w * 0.15), h], [int(w * 0.85), h],
                     [int(w * 0.62), int(h * 0.35)],
                     [int(w * 0.38), int(h * 0.35)]], np.int32)
    cv2.fillPoly(img, [road], (60, 60, 60))
    left = np.array([[int(w * 0.36), h], [int(w * 0.47), int(h * 0.35)],
                     [int(w * 0.48), int(h * 0.35)], [int(w * 0.38), h]], np.int32)
    right = np.array([[int(w * 0.62), h], [int(w * 0.53), int(h * 0.35)],
                      [int(w * 0.52), int(h * 0.35)], [int(w * 0.60), h]], np.int32)
    cv2.fillPoly(img, [left], (255, 255, 255))
    cv2.fillPoly(img, [right], (255, 255, 255))
    return img


def pipeline(img):
    """Day 13 파이프라인 (간소화)"""
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    white = cv2.inRange(hsv, np.array([0, 0, 180]), np.array([180, 40, 255]))
    yellow = cv2.inRange(hsv, np.array([18, 80, 80]), np.array([35, 255, 255]))
    mask = cv2.bitwise_or(white, yellow)
    edges = cv2.Canny(mask, 50, 150)
    lines = cv2.HoughLinesP(edges, 1, np.pi / 180, 60,
                            minLineLength=40, maxLineGap=20)
    return lines


def benchmark(w, h, iterations=20):
    img = create_road_image(w, h)
    # 워밍업
    pipeline(img)
    start = time.time()
    for _ in range(iterations):
        pipeline(img)
    elapsed = time.time() - start
    fps = iterations / elapsed
    return fps


if __name__ == "__main__":
    print("⚡ Day 24: 성능 최적화 벤치마크")

    resolutions = [(320, 240), (640, 480), (1280, 720), (1920, 1080)]
    results = []
    for w, h in resolutions:
        fps = benchmark(w, h)
        results.append((w, h, fps))
        print(f"  {w}×{h}: {fps:.1f} FPS")

    with open("day24_benchmark.txt", "w") as f:
        f.write("Resolution Benchmark\n")
        for w, h, fps in results:
            f.write(f"{w}x{h}: {fps:.1f} FPS\n")
    print("✅ 결과 저장: day24_benchmark.txt")
    print("\n💡 팁: 해상도를 절반으로 줄이면 FPS가 약 4배 증가합니다.")
    print("✅ Day 24 완료!")

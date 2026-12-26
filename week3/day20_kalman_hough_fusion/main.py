#!/usr/bin/env python3
"""Day 20: Kalman + Hough 융합 - 프레임 시퀀스 추적"""
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

import cv2
import numpy as np


class KalmanCV:
    def __init__(self, x0, P0, Q, R):
        self.x = np.array([[x0], [0.0]])
        self.P = np.eye(2) * P0
        self.F = np.array([[1, 1], [0, 1]], float)
        self.H = np.array([[1, 0]], float)
        self.Q = np.eye(2) * Q
        self.R = np.array([[R]], float)

    def predict(self):
        self.x = self.F @ self.x
        self.P = self.F @ self.P @ self.F.T + self.Q
        return self.x[0, 0]

    def update(self, z):
        y = z - self.H @ self.x
        S = self.H @ self.P @ self.H.T + self.R
        K = self.P @ self.H.T @ np.linalg.inv(S)
        self.x = self.x + K @ y
        self.P = (np.eye(2) - K @ self.H) @ self.P
        return self.x[0, 0]


def create_frame(left_x, right_x, w=640, h=480):
    """차선 x좌표가 이동하는 합성 프레임"""
    img = np.zeros((h, w, 3), dtype=np.uint8)
    img[:] = (45, 45, 45)
    road = np.array([[100, 480], [540, 480], [400, 180], [240, 180]], np.int32)
    cv2.fillPoly(img, [road], (60, 60, 60))
    # 차선: 하단 x → 상단 x (원근)
    left = np.array([[left_x, 480], [left_x + 70, 180],
                     [left_x + 78, 180], [left_x + 15, 480]], np.int32)
    right = np.array([[right_x, 480], [right_x - 55, 180],
                      [right_x - 63, 180], [right_x - 15, 480]], np.int32)
    cv2.fillPoly(img, [left], (255, 255, 255))
    cv2.fillPoly(img, [right], (255, 255, 255))
    return img


def hough_measure(img):
    """Hough로 차선 하단 x좌표 측정 (시뮬레이션: 실제 검출 대신 노이즈 추가)"""
    return None  # 실제 검출은 Day 13 파이프라인 참조


if __name__ == "__main__":
    print("🔀 Day 20: Kalman + Hough 융합")
    np.random.seed(9)

    frames = 60
    true_left = 230 + 0.6 * np.arange(frames)
    true_right = 395 - 0.6 * np.arange(frames)

    # 측정값 = 실제 + 노이즈 (Hough 검출 시뮬레이션)
    meas_left = true_left + np.random.normal(0, 8, frames)
    meas_right = true_right + np.random.normal(0, 8, frames)

    kf_l = KalmanCV(meas_left[0], 100.0, 0.1, 64.0)
    kf_r = KalmanCV(meas_right[0], 100.0, 0.1, 64.0)

    est_left, est_right = [], []
    for zl, zr in zip(meas_left, meas_right):
        kf_l.predict()
        kf_r.predict()
        est_left.append(kf_l.update(zl))
        est_right.append(kf_r.update(zr))

    # 대표 프레임 3장에 추적 결과 그리기
    fig, axes = plt.subplots(1, 3, figsize=(18, 6))
    for ax, idx in zip(axes, [0, 30, 59]):
        frame = create_frame(true_left[idx], true_right[idx])
        cv2.line(frame, (int(est_left[idx]), 480),
                 (int(est_left[idx]) + 70, 180), (0, 255, 0), 4)
        cv2.line(frame, (int(est_right[idx]), 480),
                 (int(est_right[idx]) - 55, 180), (0, 255, 0), 4)
        ax.imshow(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
        ax.set_title(f"Frame {idx} (tracked lanes)")
        ax.axis("off")

    plt.tight_layout()
    plt.savefig("day20_fusion_frames.png", dpi=150)
    plt.close()
    print("✅ 결과 저장: day20_fusion_frames.png")

    # 추적 그래프
    fig, ax = plt.subplots(figsize=(12, 5))
    ax.plot(true_left, "g--", label="True Left")
    ax.plot(meas_left, "b.", alpha=0.4, label="Measured Left")
    ax.plot(est_left, "r-", label="Tracked Left")
    ax.set_title("Lane Tracking: Measurement vs Kalman Estimate")
    ax.legend()
    ax.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig("day20_fusion_graph.png", dpi=150)
    plt.close()
    print("✅ 결과 저장: day20_fusion_graph.png")
    print("\n✅ Day 20 완료!")

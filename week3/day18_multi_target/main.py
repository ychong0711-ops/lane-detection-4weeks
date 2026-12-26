#!/usr/bin/env python3
"""Day 18: 좌/우 차선 동시 추적 (Multi-Target)"""
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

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


if __name__ == "__main__":
    print("🎯 Day 18: 다중 타겟 추적")
    np.random.seed(11)

    frames = 120
    # 왼쪽 차선: 오른쪽으로 이동 / 오른쪽 차선: 왼쪽으로 이동 (차량 회전 시뮬레이션)
    true_left = 250 + 0.8 * np.arange(frames)
    true_right = 390 - 0.8 * np.arange(frames)
    meas_left = true_left + np.random.normal(0, 7, frames)
    meas_right = true_right + np.random.normal(0, 7, frames)

    kf_left = KalmanCV(meas_left[0], 100.0, 0.1, 49.0)
    kf_right = KalmanCV(meas_right[0], 100.0, 0.1, 49.0)

    est_left, est_right = [], []
    for zl, zr in zip(meas_left, meas_right):
        kf_left.predict()
        kf_right.predict()
        est_left.append(kf_left.update(zl))
        est_right.append(kf_right.update(zr))

    fig, ax = plt.subplots(figsize=(12, 6))
    ax.plot(true_left, "g--", label="True Left Lane")
    ax.plot(true_right, "g--", label="True Right Lane")
    ax.plot(meas_left, "b.", alpha=0.4)
    ax.plot(meas_right, "b.", alpha=0.4)
    ax.plot(est_left, "r-", label="Estimated Left")
    ax.plot(est_right, "m-", label="Estimated Right")
    ax.set_title("Multi-Target Lane Tracking")
    ax.set_xlabel("Frame")
    ax.set_ylabel("x (pixel)")
    ax.legend()
    ax.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.savefig("day18_multi_target.png", dpi=150)
    plt.close()
    print("✅ 결과 저장: day18_multi_target.png")
    print("\n✅ Day 18 완료!")

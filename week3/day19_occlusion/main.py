#!/usr/bin/env python3
"""Day 19: 검출 누락(가림/폐색) 시 예측만으로 추적 유지"""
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
    print("🚧 Day 19: 폐색(occlusion) 처리")
    np.random.seed(5)

    frames = 120
    true_x = 300 + 1.0 * np.arange(frames)
    measurements = true_x + np.random.normal(0, 6, frames)

    # 40~65 프레임: 검출 누락 (차량 가림 시뮬레이션)
    missing = np.arange(40, 66)
    measurements[missing] = np.nan

    kf = KalmanCV(measurements[0], 100.0, 0.1, 36.0)
    estimates, uncertainties = [], []
    for z in measurements:
        kf.predict()
        if np.isnan(z):
            estimates.append(kf.x[0, 0])  # 예측만 사용
        else:
            estimates.append(kf.update(z))
        uncertainties.append(np.sqrt(kf.P[0, 0]))

    fig, ax = plt.subplots(figsize=(12, 6))
    ax.plot(true_x, "g--", label="True Position")
    valid = ~np.isnan(measurements)
    ax.plot(measurements[valid], "b.", alpha=0.5, label="Measurements")
    ax.plot(estimates, "r-", label="Kalman Estimate")
    ax.axvspan(40, 65, color="orange", alpha=0.3, label="Occlusion (no detection)")
    ax.fill_between(range(frames),
                    np.array(estimates) - np.array(uncertainties),
                    np.array(estimates) + np.array(uncertainties),
                    color="red", alpha=0.15, label="±1σ Uncertainty")
    ax.set_title("Tracking Through Occlusion")
    ax.set_xlabel("Frame")
    ax.set_ylabel("x (pixel)")
    ax.legend()
    ax.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.savefig("day19_occlusion.png", dpi=150)
    plt.close()
    print("✅ 결과 저장: day19_occlusion.png")
    print("📊 누락 구간(40~65)에서도 예측으로 추적 유지")
    print("\n✅ Day 19 완료!")

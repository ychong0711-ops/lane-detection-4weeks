#!/usr/bin/env python3
"""Day 17: 2차원 상태공간 모델 [위치, 속도] Kalman Filter"""
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

import numpy as np


class KalmanCV:
    """등속도(Constant Velocity) 모델 Kalman Filter"""

    def __init__(self, x0, P0, Q, R):
        self.x = np.array([[x0], [0.0]])   # 상태: [위치, 속도]
        self.P = np.eye(2) * P0
        self.F = np.array([[1, 1], [0, 1]], float)  # 상태 전이
        self.H = np.array([[1, 0]], float)          # 측정 행렬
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
    print("📊 Day 17: 상태공간 모델 [x, vx]")
    np.random.seed(3)

    # 실제: 일정 속도로 이동하는 차선
    velocity = 2.0
    true_x = 100 + velocity * np.arange(100)
    measurements = true_x + np.random.normal(0, 6, 100)

    kf = KalmanCV(x0=measurements[0], P0=100.0, Q=0.1, R=36.0)
    est_x, est_v = [], []
    for z in measurements:
        kf.predict()
        est_x.append(kf.update(z))
        est_v.append(kf.x[1, 0])

    fig, axes = plt.subplots(2, 1, figsize=(12, 8), sharex=True)
    axes[0].plot(true_x, "g--", label="True Position")
    axes[0].plot(measurements, "b.", alpha=0.5, label="Measurements")
    axes[0].plot(est_x, "r-", label="Estimated Position")
    axes[0].set_title("Position Estimation")
    axes[0].legend()
    axes[0].grid(True, alpha=0.3)

    axes[1].plot(np.full(100, velocity), "g--", label="True Velocity")
    axes[1].plot(est_v, "r-", label="Estimated Velocity")
    axes[1].set_title("Velocity Estimation")
    axes[1].legend()
    axes[1].grid(True, alpha=0.3)

    plt.tight_layout()
    plt.savefig("day17_state_space.png", dpi=150)
    plt.close()
    print("✅ 결과 저장: day17_state_space.png")
    print(f"📊 최종 속도 추정: {est_v[-1]:.2f} (실제: {velocity})")
    print("\n✅ Day 17 완료!")

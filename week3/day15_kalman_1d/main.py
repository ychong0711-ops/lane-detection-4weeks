#!/usr/bin/env python3
"""Day 15: 1차원 Kalman Filter - 노이즈 신호 추적"""
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

import numpy as np


class Kalman1D:
    """1차원 Kalman Filter: 상태 x, 측정 z"""

    def __init__(self, x0, P0, Q, R):
        self.x = x0      # 상태 추정치
        self.P = P0      # 상태 불확실성 (공분산)
        self.Q = Q      # 프로세스 노이즈
        self.R = R      # 측정 노이즈

    def predict(self):
        self.P = self.P + self.Q
        return self.x

    def update(self, z):
        K = self.P / (self.P + self.R)  # Kalman Gain
        self.x = self.x + K * (z - self.x)
        self.P = (1 - K) * self.P
        return self.x


if __name__ == "__main__":
    print("📊 Day 15: 1D Kalman Filter")
    np.random.seed(42)

    # 실제 신호: 상수 100 + 노이즈
    true_signal = np.full(100, 100.0)
    measurements = true_signal + np.random.normal(0, 15, 100)

    kf = Kalman1D(x0=0.0, P0=1000.0, Q=0.01, R=225.0)
    estimates = []
    for z in measurements:
        kf.predict()
        estimates.append(kf.update(z))

    fig, axes = plt.subplots(2, 1, figsize=(12, 8), sharex=True)
    axes[0].plot(true_signal, "g--", label="True Signal")
    axes[0].plot(measurements, "b.", alpha=0.5, label="Measurements (noisy)")
    axes[0].set_title("Noisy Measurements")
    axes[0].legend()
    axes[0].grid(True, alpha=0.3)

    axes[1].plot(true_signal, "g--", label="True Signal")
    axes[1].plot(estimates, "r-", label="Kalman Estimate")
    axes[1].set_title("Kalman Filter Estimate")
    axes[1].legend()
    axes[1].grid(True, alpha=0.3)

    plt.tight_layout()
    plt.savefig("day15_kalman1d.png", dpi=150)
    plt.close()
    print("✅ 결과 저장: day15_kalman1d.png")

    raw_err = np.mean(np.abs(measurements - true_signal))
    est_err = np.mean(np.abs(np.array(estimates) - true_signal))
    print(f"📊 평균 오차: 측정값 {raw_err:.2f} → Kalman {est_err:.2f}")
    print("\n✅ Day 15 완료!")

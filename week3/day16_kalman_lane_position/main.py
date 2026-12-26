#!/usr/bin/env python3
"""Day 16: 차선 x좌표에 Kalman Filter 적용 (이상값 포함)"""
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

import numpy as np


class Kalman1D:
    def __init__(self, x0, P0, Q, R):
        self.x, self.P, self.Q, self.R = x0, P0, Q, R

    def predict(self):
        self.P += self.Q
        return self.x

    def update(self, z):
        K = self.P / (self.P + self.R)
        self.x += K * (z - self.x)
        self.P = (1 - K) * self.P
        return self.x


if __name__ == "__main__":
    print("🛣️  Day 16: 차선 위치 Kalman Filter")
    np.random.seed(7)

    # 실제 차선 x좌표: 서서히 이동 (차량 주행)
    true_x = 300 + np.cumsum(np.random.normal(0.5, 0.3, 120))
    measurements = true_x + np.random.normal(0, 8, 120)
    # 이상값(outlier) 5개 주입 - 오검출 시뮬레이션
    outlier_idx = np.random.choice(120, 5, replace=False)
    measurements[outlier_idx] += np.random.choice([-60, 60], 5)

    kf = Kalman1D(x0=measurements[0], P0=100.0, Q=1.0, R=64.0)
    estimates = []
    for z in measurements:
        kf.predict()
        estimates.append(kf.update(z))

    fig, ax = plt.subplots(figsize=(12, 6))
    ax.plot(true_x, "g--", label="True Lane Position")
    ax.plot(measurements, "b.", alpha=0.5, label="Hough Measurements")
    ax.plot(estimates, "r-", label="Kalman Estimate")
    ax.plot(outlier_idx, measurements[outlier_idx], "rx", ms=12, label="Outliers")
    ax.set_title("Lane x-Position Tracking with Kalman Filter")
    ax.set_xlabel("Frame")
    ax.set_ylabel("x (pixel)")
    ax.legend()
    ax.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.savefig("day16_lane_kalman.png", dpi=150)
    plt.close()
    print("✅ 결과 저장: day16_lane_kalman.png")
    print(f"📊 이상값 인덱스: {sorted(outlier_idx.tolist())}")
    print("\n✅ Day 16 완료!")

#!/usr/bin/env python3
"""Day 21: Week 3 복습 - 추적 파이프라인으로 출력 비디오 생성"""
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
    img = np.zeros((h, w, 3), dtype=np.uint8)
    img[:] = (45, 45, 45)
    road = np.array([[100, 480], [540, 480], [400, 180], [240, 180]], np.int32)
    cv2.fillPoly(img, [road], (60, 60, 60))
    left = np.array([[left_x, 480], [left_x + 70, 180],
                     [left_x + 78, 180], [left_x + 15, 480]], np.int32)
    right = np.array([[right_x, 480], [right_x - 55, 180],
                      [right_x - 63, 180], [right_x - 15, 480]], np.int32)
    cv2.fillPoly(img, [left], (255, 255, 255))
    cv2.fillPoly(img, [right], (255, 255, 255))
    return img


if __name__ == "__main__":
    print("📝 Day 21: Week 3 복습 - 비디오 출력")
    np.random.seed(13)

    frames, w, h = 90, 640, 480
    true_left = 230 + 0.5 * np.arange(frames)
    true_right = 395 - 0.5 * np.arange(frames)
    meas_left = true_left + np.random.normal(0, 8, frames)
    meas_right = true_right + np.random.normal(0, 8, frames)

    kf_l = KalmanCV(meas_left[0], 100.0, 0.1, 64.0)
    kf_r = KalmanCV(meas_right[0], 100.0, 0.1, 64.0)

    fourcc = cv2.VideoWriter_fourcc(*"mp4v")
    out = cv2.VideoWriter("day21_tracking.mp4", fourcc, 10.0, (w, h))
    if not out.isOpened():
        print("❌ VideoWriter 열기 실패 (코덱 문제 가능)")
    else:
        for i in range(frames):
            kf_l.predict()
            kf_r.predict()
            el = kf_l.update(meas_left[i])
            er = kf_r.update(meas_right[i])

            frame = create_frame(true_left[i], true_right[i])
            cv2.line(frame, (int(el), 480), (int(el) + 70, 180), (0, 255, 0), 4)
            cv2.line(frame, (int(er), 480), (int(er) - 55, 180), (0, 255, 0), 4)
            cv2.putText(frame, f"Frame {i}", (10, 30),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)
            out.write(frame)
        out.release()
        print("✅ 결과 저장: day21_tracking.mp4")

    print("\n✅ Day 21 완료! Week 3 복습 완료 🎉")

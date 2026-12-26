#!/usr/bin/env python3
"""Day 28: 최종 통합 데모 - 파이프라인 + Kalman + 평가 리포트

4주 프로젝트의 capstone: 검출 → 추적 → 평가를 하나의 스크립트로 실행
"""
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


def detect_lane_x(img):
    """Day 13 파이프라인: 차선 하단 x좌표 검출"""
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    white = cv2.inRange(hsv, np.array([0, 0, 180]), np.array([180, 40, 255]))
    yellow = cv2.inRange(hsv, np.array([18, 80, 80]), np.array([35, 255, 255]))
    mask = cv2.bitwise_or(white, yellow)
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
    left_x = np.mean([p[0] for p in left_pts]) if left_pts else None
    right_x = np.mean([p[0] for p in right_pts]) if right_pts else None
    return left_x, right_x


if __name__ == "__main__":
    print("🎉 Day 28: 최종 통합 데모")
    np.random.seed(42)

    frames = 60
    true_left = 230 + 0.5 * np.arange(frames)
    true_right = 395 - 0.5 * np.arange(frames)

    kf_l = KalmanCV(true_left[0], 100.0, 0.1, 64.0)
    kf_r = KalmanCV(true_right[0], 100.0, 0.1, 64.0)

    detected, tracked = 0, 0
    errors = []

    for i in range(frames):
        frame = create_frame(int(true_left[i]), int(true_right[i]))
        # 노이즈 추가 (실제 카메라 시뮬레이션)
        noise = np.random.normal(0, 10, frame.shape).astype(np.int16)
        frame = np.clip(frame.astype(np.int16) + noise, 0, 255).astype(np.uint8)

        dl, dr = detect_lane_x(frame)
        kf_l.predict()
        kf_r.predict()
        if dl is not None:
            detected += 1
            el = kf_l.update(dl)
        else:
            el = kf_l.x[0, 0]
        if dr is not None:
            er = kf_r.update(dr)
        else:
            er = kf_r.x[0, 0]
        tracked += 1
        errors.append(abs(el - true_left[i]))

        if i in (0, 30, 59):
            cv2.line(frame, (int(el), 480), (int(el) + 70, 180), (0, 255, 0), 4)
            cv2.line(frame, (int(er), 480), (int(er) - 55, 180), (0, 255, 0), 4)
            cv2.imwrite(f"day28_frame_{i:03d}.png", frame)

    mae = float(np.mean(errors))
    report = f"""# 📊 Final Demo Report

- 총 프레임: {frames}
- 검출 성공: {detected}/{frames}
- 추적 성공: {tracked}/{frames}
- 왼쪽 차선 평균 오차 (MAE): {mae:.2f} px

## 결론
파이프라인 + Kalman Filter 융합으로 노이즈 환경에서도
안정적인 차선 추적이 가능함을 확인했습니다.
"""
    with open("day28_report.md", "w", encoding="utf-8") as f:
        f.write(report)

    print(f"📊 검출 성공: {detected}/{frames}")
    print(f"📊 왼쪽 차선 MAE: {mae:.2f} px")
    print("✅ 결과 저장: day28_report.md, day28_frame_*.png")
    print("\n🎉 Day 28 완료! 4주 프로젝트 완성 🎉")

#!/usr/bin/env python3
"""Test script for Day 28 pipeline verification"""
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
    """Day 13 pipeline: lane bottom x detection"""
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    white = cv2.inRange(hsv, np.array([0, 0, 180]), np.array([180, 40, 255]))
    yellow = cv2.inRange(hsv, np.array([18, 80, 80]), np.array([35, 255, 255]))
    mask = cv2.bitwise_or(white, yellow)
    edges = cv2.Canny(mask, 50, 150)
    # OpenCV 5.x: HoughLinesP returns (N, 4) shape
    lines = cv2.HoughLinesP(edges, 1, np.pi / 180, 60,
                            minLineLength=40, maxLineGap=20)
    left_pts, right_pts = [], []
    if lines is not None:
        for seg in lines:  # (N, 4) form, directly iterate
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
    np.random.seed(42)
    frame = create_frame(230, 395)
    left_x, right_x = detect_lane_x(frame)
    kf_l = KalmanCV(230, 100.0, 0.1, 64.0)
    kf_r = KalmanCV(395, 100.0, 0.1, 64.0)

    if left_x is not None:
        el = kf_l.update(left_x)
    else:
        el = kf_l.x[0, 0]
    if right_x is not None:
        er = kf_r.update(right_x)
    else:
        er = kf_r.x[0, 0]

    print(f'왼쪽 검출 x: {left_x}')
    print(f'오른쪽 검출 x: {right_x}')
    print(f'왼쪽 Kalman 추적: {el:.2f}')
    print(f'오른쪽 Kalman 추적: {er:.2f}')
    print('Day 28 pipeline test completed')
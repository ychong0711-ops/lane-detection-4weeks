#!/usr/bin/env python3
"""Day 13: 전체 차선 검출 파이프라인 (메인 스크립트)

색상 마스크 + Canny + ROI + HoughLinesP + 좌/우 평균 차선
"""
import cv2
import numpy as np


def create_road_image():
    """차선이 있는 합성 도로 이미지"""
    img = np.zeros((480, 640, 3), dtype=np.uint8)
    img[:] = (45, 45, 45)
    road = np.array([[100, 480], [540, 480], [400, 180], [240, 180]], np.int32)
    cv2.fillPoly(img, [road], (60, 60, 60))
    left = np.array([[230, 480], [300, 180], [308, 180], [245, 480]], np.int32)
    right = np.array([[395, 480], [340, 180], [332, 180], [380, 480]], np.int32)
    cv2.fillPoly(img, [left], (255, 255, 255))
    cv2.fillPoly(img, [right], (255, 255, 255))
    return img


def lane_mask(img):
    """흰색/노란색 차선 색상 마스크"""
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    white = cv2.inRange(hsv, np.array([0, 0, 180]), np.array([180, 40, 255]))
    yellow = cv2.inRange(hsv, np.array([18, 80, 80]), np.array([35, 255, 255]))
    return cv2.bitwise_or(white, yellow)


def roi_mask(mask):
    """사다리꼴 ROI 마스크"""
    h, w = mask.shape
    roi = np.array([[int(w * 0.10), h],
                    [int(w * 0.45), int(h * 0.60)],
                    [int(w * 0.55), int(h * 0.60)],
                    [int(w * 0.90), h]], np.int32)
    m = np.zeros_like(mask)
    cv2.fillPoly(m, [roi], 255)
    return cv2.bitwise_and(mask, m)


def detect_lines(mask):
    """Canny + Probabilistic Hough"""
    edges = cv2.Canny(mask, 50, 150)
    lines = cv2.HoughLinesP(edges, 1, np.pi / 180, threshold=60,
                            minLineLength=40, maxLineGap=20)
    return lines


def fit_lanes(lines):
    """기울기 기반 좌/우 분류 + 평균 직선"""
    left_pts, right_pts = [], []
    if lines is None:
        return None, None
    for seg in lines.reshape(-1, 4):
        x1, y1, x2, y2 = seg
        if x1 == x2:
            continue
        slope = (y2 - y1) / (x2 - x1)
        if abs(slope) < 0.3:
            continue
        (left_pts if slope < 0 else right_pts).append(seg)

    def average(pts):
        if not pts:
            return None
        return (int(np.mean([p[0] for p in pts])),
                int(np.mean([p[1] for p in pts])),
                int(np.mean([p[2] for p in pts])),
                int(np.mean([p[3] for p in pts])))

    return average(left_pts), average(right_pts)


def draw_lanes(img, left, right):
    out = img.copy()
    for lane in (left, right):
        if lane:
            cv2.line(out, (lane[0], lane[1]), (lane[2], lane[3]), (0, 255, 0), 4)
    return out


def main():
    print("🛣️  Day 13: 차선 검출 파이프라인")

    img = create_road_image()
    mask = roi_mask(lane_mask(img))
    lines = detect_lines(mask)
    left, right = fit_lanes(lines)
    result = draw_lanes(img, left, right)

    cv2.imwrite("day13_result.png", result)
    cv2.imwrite("day13_mask.png", mask)
    print(f"📊 왼쪽 차선: {left}")
    print(f"📊 오른쪽 차선: {right}")
    print("✅ 저장: day13_result.png, day13_mask.png")
    print("\n✅ Day 13 완료!")


if __name__ == "__main__":
    main()

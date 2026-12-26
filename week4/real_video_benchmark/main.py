#!/usr/bin/env python3
"""Real video benchmark (Udacity solidWhiteRight.mp4 sample).

No GT labels available -> report detection rate, FPS, stability (jitter), and visual outputs.
"""
import time
from pathlib import Path

import cv2
import matplotlib
import numpy as np

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image


class Kalman1D:
    def __init__(self, x0, P0=100.0, Q=1.0, R=100.0, gate=60.0):
        self.x = np.array([[float(x0)], [0.0]])
        self.P = np.eye(2) * P0
        self.F = np.array([[1, 1], [0, 1]], float)
        self.H = np.array([[1, 0]], float)
        self.Q = np.eye(2) * Q
        self.R = np.array([[R]], float)
        self.gate = gate

    def predict(self):
        self.x = self.F @ self.x
        self.P = self.F @ self.P @ self.F.T + self.Q
        return float(self.x[0, 0])

    def update(self, z):
        z = float(z)
        innov = z - float((self.H @ self.x)[0, 0])
        if abs(innov) > self.gate:
            return float(self.x[0, 0]), True
        S = self.H @ self.P @ self.H.T + self.R
        K = self.P @ self.H.T @ np.linalg.inv(S)
        self.x = self.x + K * innov
        self.P = (np.eye(2) - K @ self.H) @ self.P
        return float(self.x[0, 0]), False


def region_of_interest(edges):
    h, w = edges.shape
    mask = np.zeros_like(edges)
    polygon = np.array([[
        (int(w * 0.08), h),
        (int(w * 0.45), int(h * 0.60)),
        (int(w * 0.55), int(h * 0.60)),
        (int(w * 0.92), h),
    ]], dtype=np.int32)
    cv2.fillPoly(mask, polygon, 255)
    return cv2.bitwise_and(edges, mask)


def detect_lanes(frame):
    h, w = frame.shape[:2]
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    # white
    white = cv2.inRange(hsv, np.array([0, 0, 200]), np.array([180, 40, 255]))
    # yellow
    yellow = cv2.inRange(hsv, np.array([15, 80, 80]), np.array([35, 255, 255]))
    mask = cv2.bitwise_or(white, yellow)
    # also use grayscale edges to be more robust on real video
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(gray, (5, 5), 0)
    edges = cv2.Canny(blur, 50, 150)
    edges = cv2.bitwise_and(edges, cv2.dilate(mask, np.ones((3, 3), np.uint8), iterations=1) | edges)
    edges = region_of_interest(edges)

    lines = cv2.HoughLinesP(edges, 1, np.pi / 180, threshold=30, minLineLength=30, maxLineGap=120)
    left_pts, right_pts = [], []
    if lines is not None:
        for x1, y1, x2, y2 in lines.reshape(-1, 4):
            if x2 == x1:
                continue
            slope = (y2 - y1) / (x2 - x1)
            if abs(slope) < 0.4:
                continue
            length = np.hypot(x2 - x1, y2 - y1)
            if slope < 0:
                left_pts.append((x1, y1, x2, y2, length))
            else:
                right_pts.append((x1, y1, x2, y2, length))

    def average_line(pts, y_bottom, y_top):
        if not pts:
            return None
        xs, ys = [], []
        for x1, y1, x2, y2, length in pts:
            xs.extend([x1, x2])
            ys.extend([y1, y2])
        # fit x = m*y + b for stability
        m, b = np.polyfit(ys, xs, 1)
        x_bottom = int(m * y_bottom + b)
        x_top = int(m * y_top + b)
        return (x_bottom, y_bottom, x_top, y_top)

    y_bottom = h - 1
    y_top = int(h * 0.62)
    left = average_line(left_pts, y_bottom, y_top)
    right = average_line(right_pts, y_bottom, y_top)
    return left, right, edges


def draw_lane(frame, line, color, thickness=6):
    if line is None:
        return frame
    x1, y1, x2, y2 = line
    cv2.line(frame, (x1, y1), (x2, y2), color, thickness)
    return frame


def main():
    root = Path(__file__).resolve().parents[2]
    video_path = root / "data" / "solidWhiteRight.mp4"
    out_dir = Path(__file__).resolve().parent
    cap = cv2.VideoCapture(str(video_path))
    if not cap.isOpened():
        raise SystemExit(f"Cannot open video: {video_path}")

    fps_src = cap.get(cv2.CAP_PROP_FPS)
    w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

    kf_l = None
    kf_r = None
    rows = []
    frames_for_gif = []

    t0 = time.perf_counter()
    frame_idx = 0
    while True:
        ok, frame = cap.read()
        if not ok:
            break
        left, right, _ = detect_lanes(frame)
        det_l = left[0] if left else None
        det_r = right[0] if right else None

        if kf_l is None:
            kf_l = Kalman1D(det_l if det_l is not None else w * 0.3)
        if kf_r is None:
            kf_r = Kalman1D(det_r if det_r is not None else w * 0.7)

        pred_l = kf_l.predict()
        pred_r = kf_r.predict()

        l_rejected = r_rejected = False
        if det_l is not None:
            est_l, l_rejected = kf_l.update(det_l)
        else:
            est_l = pred_l
        if det_r is not None:
            est_r, r_rejected = kf_r.update(det_r)
        else:
            est_r = pred_r

        y_bottom = h - 1
        y_top = int(h * 0.62)
        # reconstruct lines using estimated bottom x and keep top from detection/prediction simple
        def line_from_bottom(est_bottom_x, det_line, is_left):
            if det_line is not None:
                # shift detection line horizontally to estimated bottom x
                dx = int(est_bottom_x - det_line[0])
                return (int(est_bottom_x), y_bottom, det_line[2] + dx, det_line[3])
            # fallback: use previous slope assumption
            top_x = int(est_bottom_x + (-120 if is_left else 120) * ((y_bottom - y_top) / (y_bottom - y_top)))
            # simpler fallback
            slope_x = -90 if is_left else 90
            return (int(est_bottom_x), y_bottom, int(est_bottom_x + slope_x), y_top)

        est_left_line = line_from_bottom(est_l, left, True)
        est_right_line = line_from_bottom(est_r, right, False)

        vis = frame.copy()
        # raw detection (blue/red thin)
        if left:
            draw_lane(vis, left, (255, 120, 0), 3)
        if right:
            draw_lane(vis, right, (255, 120, 0), 3)
        # kalman (green)
        draw_lane(vis, est_left_line, (0, 255, 0), 5)
        draw_lane(vis, est_right_line, (0, 255, 0), 5)

        cv2.putText(vis, f"frame {frame_idx}  det(L/R): {int(det_l is not None)}/{int(det_r is not None)}", (20, 35),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)
        cv2.putText(vis, "blue=raw detection  green=kalman+gating", (20, 65),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (230, 230, 230), 2)

        rows.append({
            "frame": frame_idx,
            "det_l": det_l,
            "det_r": det_r,
            "est_l": est_l,
            "est_r": est_r,
            "l_rejected": l_rejected,
            "r_rejected": r_rejected,
        })

        if frame_idx % 30 == 0 or frame_idx == 220:
            sample_path = out_dir / f"real_frame_{frame_idx:03d}.png"
            cv2.imwrite(str(sample_path), vis)
            frames_for_gif.append(Image.fromarray(cv2.cvtColor(vis, cv2.COLOR_BGR2RGB)).resize((640, 360)))

        frame_idx += 1

    elapsed = time.perf_counter() - t0
    cap.release()

    # metrics (no GT)
    n = len(rows)
    det_left_rate = sum(r["det_l"] is not None for r in rows) / n
    det_right_rate = sum(r["det_r"] is not None for r in rows) / n
    both_rate = sum((r["det_l"] is not None and r["det_r"] is not None) for r in rows) / n
    rej = sum(r["l_rejected"] or r["r_rejected"] for r in rows)

    def jitter(series):
        vals = [v for v in series if v is not None]
        if len(vals) < 3:
            return None
        diffs = np.diff(vals)
        return float(np.std(diffs))

    raw_l_jitter = jitter([r["det_l"] for r in rows])
    raw_r_jitter = jitter([r["det_r"] for r in rows])
    est_l_jitter = jitter([r["est_l"] for r in rows])
    est_r_jitter = jitter([r["est_r"] for r in rows])
    fps_proc = n / elapsed if elapsed > 0 else 0

    if frames_for_gif:
        frames_for_gif[0].save(out_dir / "real_video_demo.gif", save_all=True, append_images=frames_for_gif[1:], duration=700, loop=0)

    report = f"""# Real Video Benchmark

Source: Udacity CarND-LaneLines-P1 `solidWhiteRight.mp4` (960x540, 25 FPS, 221 frames)
Note: No ground-truth lane labels available, so this is a **real-video smoke/robustness benchmark** (not KITTI P/R/F1).

## Measured
- Frames processed: {n}
- Processing FPS (detection+tracking, Python/OpenCV): {fps_proc:.2f}
- Left lane detection rate: {det_left_rate:.2%}
- Right lane detection rate: {det_right_rate:.2%}
- Both lanes detected: {both_rate:.2%}
- Gated/rejected measurements: {rej}

## Stability proxy (frame-to-frame x jitter, std px; lower=smoother)
- Raw detection left/right jitter: {raw_l_jitter:.2f} / {raw_r_jitter:.2f}
- Kalman estimate left/right jitter: {est_l_jitter:.2f} / {est_r_jitter:.2f}

## Outputs
- `real_video_demo.gif`
- `real_frame_000.png`, `real_frame_030.png`, ...

## Interpretation / Limits
- Real-road video confirms the pipeline runs outside synthetic data.
- Without GT labels, Precision/Recall/F1 cannot be computed; reported metrics are detection-rate/FPS/jitter proxies.
- Fixed ROI/thresholds are tuned for simple highway scenes and may fail on curves, shadows, night, or worn markings.
"""
    (out_dir / "real_video_report.md").write_text(report, encoding="utf-8")
    print(report)
    print("Saved outputs to", out_dir)


if __name__ == "__main__":
    main()

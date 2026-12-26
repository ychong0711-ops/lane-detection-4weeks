# Real Video Benchmark

Source: Udacity CarND-LaneLines-P1 `solidWhiteRight.mp4` (960x540, 25 FPS, 221 frames)  
URL: https://raw.githubusercontent.com/udacity/CarND-LaneLines-P1/master/test_videos/solidWhiteRight.mp4  
Note: No ground-truth lane labels available, so this is a **real-video smoke/robustness benchmark** (not KITTI P/R/F1).

## Measured
- Frames processed: 221
- Processing FPS (detection+tracking, Python/OpenCV): 78.04
- Left lane detection rate: 100.00%
- Right lane detection rate: 100.00%
- Both lanes detected: 100.00%
- Gated/rejected measurements: 0

## Stability proxy (frame-to-frame x jitter, std px; lower=smoother)
- Raw detection left/right jitter: 4.18 / 3.54
- Kalman estimate left/right jitter: 1.64 / 1.42

## Outputs
- `real_video_demo.gif`
- `real_frame_000.png`, `real_frame_030.png`, ...

## Interpretation / Limits
- Real-road video confirms the pipeline runs outside synthetic data.
- Without GT labels, Precision/Recall/F1 cannot be computed; reported metrics are detection-rate/FPS/jitter proxies.
- Fixed ROI/thresholds are tuned for simple highway scenes and may fail on curves, shadows, night, or worn markings.

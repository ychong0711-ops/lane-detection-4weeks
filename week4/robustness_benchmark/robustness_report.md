# Robustness Benchmark Report

Synthetic 640x480 scenarios, 120 frames each, seed=42.
Metrics measured by actual execution (not target values).

| Scenario | Det. MAE (px) | Kalman+gating MAE (px) | P95 (det) | P95 (kalman) | Detection rate | Rejected outliers |
|---|---:|---:|---:|---:|---:|---:|
| clean | 14.36 | 14.43 | 28.60 | 27.32 | 100.00% | 0 |
| noise | 25.18 | 24.13 | 54.28 | 44.28 | 100.00% | 0 |
| shadow | 6.98 | 7.02 | 9.74 | 8.40 | 100.00% | 0 |
| occlusion | 12.30 | 14.05 | 27.57 | 31.46 | 69.17% | 0 |
| outliers | 21.17 | 14.28 | 85.22 | 26.68 | 100.00% | 12 |

- Runtime (120 frames, 640x480): detection-only 213.4 FPS, Kalman+gating 238.0 FPS (Python loop, includes rendering)
- Note: FPS is measured in this benchmark script (includes frame generation); pipeline-only FPS will be higher.

## Interpretation
- **Outliers**: Kalman+gating이 가장 큰 효과를 보임 (MAE 21.17→14.28px, P95 85.22→26.68px, 이상치 12개 거부). 게이팅이 튀는 측정을 상태에 반영하지 않음.
- **Noise**: Kalman이 소폭 개선(MAE 25.18→24.13px) 및 P95 감소(54.28→44.28px).
- **Clean/Shadow**: 합성 환경에서 검출이 안정적이라 Kalman 이득이 크지 않음(거의 동일). Shadow 시나리오는 본 합성 구현에서 검출률 100%로 측정됨.
- **Occlusion**: 검출률이 69.17%로 하락. 이 단순 구현에서는 detection-only(마지막 값 유지)가 MAE는 약간 낮았으나(12.30px vs 14.05px), Kalman은 검출 공백 동안 물리적으로 예측값을 제공한다는 점이 다름(시각적 연속성/상태 유지). 더 긴 가림/곡선 시나리오에서는 예측 모델 튜닝이 필요.
- **한계**: 합성 도로(직선 차선) 기준. 실제 도로 영상/KITTI 실측은 미포함. FPS는 탐지+추적 루프 기준(프레임 생성 제외 아님, 동일 스크립트 내 상대 비교용).

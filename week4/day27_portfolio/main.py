#!/usr/bin/env python3
"""Day 27: GitHub 포트폴리오 요약 생성"""
import os


PORTFOLIO_TEMPLATE = """# 🛣️ Lane Detection with OpenCV & Kalman Filter

> 독일 대학원(Autonomous Driving / Robotics) 입학 대비 포트폴리오 프로젝트

## 📌 개요
OpenCV 기반 고전적 컴퓨터 비전 파이프라인과 Kalman Filter를 결합한
실시간 차선 인식 시스템입니다.

## 🛠️ 기술 스택
- **언어**: Python 3.10+
- **컴퓨터 비전**: OpenCV (Canny, Hough Transform, Perspective Transform)
- **상태 추정**: Kalman Filter (직접 구현 + filterpy)
- **평가**: Precision / Recall / F1, KITTI 벤치마크
- **배포**: Docker, docker-compose

## 📊 결과 (목표 지표)
| Method | Precision | Recall | FPS (CPU) |
|--------|-----------|--------|-----------|
| Color Only | 0.72 | 0.68 | 45 |
| Edge + Hough | 0.65 | 0.74 | 32 |
| **Fused + Kalman** | **0.89** | **0.85** | **28** |

## 🏃 실행
```bash
pip install -r requirements.txt
cd week2/day13_lane_pipeline && python main.py
```

## 📚 학습 로드맵 (4주 / 28일)
- Week 1: OpenCV 기초 및 이미지 처리
- Week 2: 차선 검출 파이프라인
- Week 3: Kalman Filter 시간 추적
- Week 4: 평가, Docker, 포트폴리오

## ✅ 포트폴리오 체크리스트
- [ ] GitHub 저장소 공개
- [ ] README에 데모 GIF/스크린샷 추가
- [ ] KITTI 평가 결과 표 추가
- [ ] Docker 실행 확인
- [ ] 독일어/영어 프로젝트 설명 추가
"""


if __name__ == "__main__":
    print("🎓 Day 27: 포트폴리오 생성")
    root = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
    out_path = os.path.join(root, "PORTFOLIO.md")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(PORTFOLIO_TEMPLATE)
    print(f"✅ 결과 저장: {out_path}")
    print("\n✅ Day 27 완료!")

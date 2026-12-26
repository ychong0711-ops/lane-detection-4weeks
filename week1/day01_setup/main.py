#!/usr/bin/env python3
"""Day 1: OpenCV 설치 확인 및 프로젝트 구조 점검"""
import sys

import cv2
import numpy as np


def verify_installation():
    print("🔍 OpenCV 설치 확인")
    print("=" * 50)

    print(f"✓ OpenCV 버전: {cv2.__version__}")
    print(f"✓ NumPy 버전: {np.__version__}")
    print(f"✓ Python 버전: {sys.version.split()[0]}")

    # 테스트 이미지 생성 (BGR: 파란색)
    img = np.zeros((100, 200, 3), dtype=np.uint8)
    img[:] = (255, 0, 0)
    cv2.putText(img, "OpenCV Works!", (20, 60),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
    cv2.imwrite("test_opencv.png", img)
    print("✓ 테스트 이미지 생성: test_opencv.png")

    # 기본 연산 테스트
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    print(f"✓ 색상 변환 테스트: {img.shape} → {gray.shape}")

    print("\n✅ Day 1 완료! OpenCV 환경이 준비되었습니다.")


if __name__ == "__main__":
    verify_installation()

"""공통 유틸리티: 합성 도로 이미지 생성 등"""
import cv2
import numpy as np


def create_road_image(w=640, h=480, noise=0, shadow=False):
    """차선이 있는 합성 도로 이미지 생성

    Args:
        w, h: 이미지 크기
        noise: 가우시안 노이즈 표준편차 (0이면 없음)
        shadow: 그림자 영역 추가 여부
    """
    img = np.zeros((h, w, 3), dtype=np.uint8)
    img[:] = (45, 45, 45)  # 아스팔트

    # 도로 영역 (사다리꼴)
    road = np.array([[int(w * 0.15), h], [int(w * 0.85), h],
                     [int(w * 0.62), int(h * 0.35)],
                     [int(w * 0.38), int(h * 0.35)]], np.int32)
    cv2.fillPoly(img, [road], (60, 60, 60))

    # 왼쪽 흰색 차선
    left = np.array([[int(w * 0.36), h], [int(w * 0.47), int(h * 0.35)],
                     [int(w * 0.48), int(h * 0.35)],
                     [int(w * 0.38), h]], np.int32)
    # 오른쪽 흰색 차선
    right = np.array([[int(w * 0.62), h], [int(w * 0.53), int(h * 0.35)],
                      [int(w * 0.52), int(h * 0.35)],
                      [int(w * 0.60), h]], np.int32)
    cv2.fillPoly(img, [left], (255, 255, 255))
    cv2.fillPoly(img, [right], (255, 255, 255))

    if shadow:
        cv2.rectangle(img, (0, int(h * 0.40)), (w, int(h * 0.55)),
                      (25, 25, 25), -1)

    if noise > 0:
        n = np.random.normal(0, noise, img.shape).astype(np.int16)
        img = np.clip(img.astype(np.int16) + n, 0, 255).astype(np.uint8)

    return img


def save_image(path, img):
    cv2.imwrite(path, img)
    print(f"✅ 저장: {path}")

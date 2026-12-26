# Day 1: 프로젝트 환경 설정 및 OpenCV 설치

## 🎯 목표
OpenCV 기반 차선 인식 프로젝트를 위한 개발 환경을 구축한다.

## 📖 이론
- **왜 OpenCV인가?** 산업 표준(C++ 기반, Python 바인딩), CPU만으로도 실시간 처리 가능,
  KIT·TU Munich 등 독일 주요 연구실의 표준 도구
- **이미지 좌표계**: 원점 (0, 0)은 **왼쪽 위**. 좌표는 `(x, y)` = `(column, row)`
- **이미지 형태**: `(height, width, channels)` 순서의 3D 배열

## 🏃 실행
```bash
pip install -r ../../requirements.txt
python main.py
```

## 📤 결과물
- `test_opencv.png`: "OpenCV Works!" 텍스트가 그려진 테스트 이미지

## ✏️ 과제
1. `cv2.__version__`을 출력하고 4.5 이상인지 확인
2. 빨간색, 초록색 테스트 이미지를 추가로 생성해 보세요

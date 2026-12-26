# 📁 data/

이 폴더에 실제 이미지/비디오 파일을 넣으세요.

- 기본 스크립트는 합성 이미지를 자동 생성하므로 별도 데이터 없이 실행 가능합니다.
- 실제 도로 영상을 사용하려면 `*.mp4` 파일을 넣고 Day 13 스크립트의
  `create_road_image()` 부분을 `cv2.VideoCapture`로 교체하세요.
- KITTI 데이터셋: https://www.cvlibs.net/datasets/kitti/ (Day 23 참조)

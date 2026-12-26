# Day 25: Docker 패키징

## 🎯 목표
프로젝트를 Docker 컨테이너로 패키징해 어디서든 동일하게 실행한다.

## 📖 이론
- **Dockerfile**: 이미지 빌드 레시피 (베이스 이미지, 의존성, 실행 명령)
- **docker-compose.yml**: 여러 서비스 오케스트레이션 (본 프로젝트는 단일 서비스)
- `opencv-python-headless`: GUI 없이 서버 환경에서 동작하는 OpenCV
- 재현성(Reproducibility): 독일 대학원 연구에서 필수. "코드가 돌아갑니다"를 보장

## 🏃 실행
```bash
python main.py          # Docker 파일 검증
docker-compose up --build   # 실제 빌드/실행
```

## 📤 결과물
- 프로젝트 루트의 `Dockerfile`, `docker-compose.yml`

## ✏️ 과제
1. 컨테이너 안에서 Day 13 스크립트를 실행해 보세요
2. 결과물을 볼륨 마운트로 호스트에 저장해 보세요

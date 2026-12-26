#!/usr/bin/env python3
"""Day 25: Docker 설정 검증 및 사용법 안내"""
import os


def check_docker_files():
    """프로젝트 루트의 Docker 파일 존재 확인"""
    root = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
    files = ["Dockerfile", "docker-compose.yml", "requirements.txt"]
    print("🔍 Docker 파일 확인:")
    all_ok = True
    for f in files:
        path = os.path.join(root, f)
        exists = os.path.exists(path)
        all_ok &= exists
        print(f"  {'✅' if exists else '❌'} {f}")
    return all_ok


if __name__ == "__main__":
    print("🐳 Day 25: Docker 패키징")
    ok = check_docker_files()

    print("""
📋 사용법:
  # 이미지 빌드 + 실행
  docker-compose up --build

  # 또는 직접
  docker build -t lane-detection .
  docker run --rm lane-detection

💡 Docker를 쓰면 "내 컴퓨터에서는 되는데요" 문제를 원천 차단할 수 있습니다.
   독일 대학원 지원 포트폴리오에서 재현 가능성을 강조할 때 유용합니다.
""")
    print("✅ Day 25 완료!" if ok else "⚠️ Docker 파일이 누락되었습니다.")

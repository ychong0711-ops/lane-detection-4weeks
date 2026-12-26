#!/usr/bin/env python3
"""Day 26: 프로젝트 구조 자동 스캔 → 문서 생성"""
import os


def scan_project(root):
    """프로젝트 구조를 스캔해 Day 목록 수집"""
    days = []
    for dirpath, dirnames, filenames in os.walk(root):
        if "main.py" in filenames:
            rel = os.path.relpath(dirpath, root)
            if rel.startswith("week"):
                days.append(rel)
    return sorted(days)


def generate_docs(root, days):
    lines = [
        "# 📄 Project Documentation (자동 생성)",
        "",
        "## 📁 프로젝트 구조",
        "",
        "```",
        "lane_detection_4weeks/",
        "├── week1/   # OpenCV 기초 (Day 1–7)",
        "├── week2/   # 차선 검출 파이프라인 (Day 8–14)",
        "├── week3/   # Kalman Filter (Day 15–21)",
        "├── week4/   # 평가/문서화 (Day 22–28)",
        "├── common/  # 공통 유틸리티",
        "├── data/    # 데이터",
        "└── results/ # 결과물",
        "```",
        "",
        "## 📚 Day별 모듈",
        "",
    ]
    for d in days:
        lines.append(f"- `{d}/main.py`")
    lines += [
        "",
        "## 🏃 실행 방법",
        "",
        "```bash",
        "pip install -r requirements.txt",
        "cd week2/day13_lane_pipeline && python main.py",
        "```",
        "",
        "## 🐳 Docker",
        "",
        "```bash",
        "docker-compose up --build",
        "```",
    ]
    return "\n".join(lines)


if __name__ == "__main__":
    print("📄 Day 26: 문서화")
    root = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
    days = scan_project(root)
    print(f"📊 발견된 Day 모듈: {len(days)}개")

    docs = generate_docs(root, days)
    out_path = os.path.join(root, "PROJECT_DOCS.md")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(docs)
    print(f"✅ 결과 저장: {out_path}")
    print("\n✅ Day 26 완료!")

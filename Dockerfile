FROM python:3.10-slim

WORKDIR /app

# OpenCV headless 실행에 필요한 최소 라이브러리
RUN apt-get update && apt-get install -y --no-install-recommends libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
# GUI 의존성 제거를 위해 headless 버전으로 교체
RUN pip install --no-cache-dir -r requirements.txt \
    && pip uninstall -y opencv-python \
    && pip install --no-cache-dir opencv-python-headless

COPY . .

CMD ["python", "week2/day13_lane_pipeline/main.py"]

FROM python:3.11-slim

WORKDIR /app

# System deps (for whisper, pillow, ffmpeg, faiss native libs)
RUN apt-get update && apt-get install -y \
    ffmpeg \
    libgl1 \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

ENV PYTHONUNBUFFERED=1

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]

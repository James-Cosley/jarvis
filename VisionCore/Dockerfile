FROM python:3.12-slim
WORKDIR /app
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 CLOUD_MODE=1
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
EXPOSE 8091
CMD ["sh", "-c", "uvicorn visioncore_website:app --host 0.0.0.0 --port ${PORT:-8091}"]

# syntax=docker/dockerfile:1
FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
	PYTHONUNBUFFERED=1

WORKDIR /app

# System deps (optional minimal locales/tzdata can be added if needed)
RUN apt-get update \
	&& apt-get install -y --no-install-recommends \
		ca-certificates \
	&& rm -rf /var/lib/apt/lists/*

# Copy dependency spec first to leverage docker layer caching
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt || true

# Copy source
COPY app ./app
COPY main.py README.md ./
COPY examples ./examples

# Ensure runtime directories exist
RUN mkdir -p data backups exports \
	&& adduser --disabled-password --gecos "" appuser \
	&& chown -R appuser:appuser /app

VOLUME ["/app/data", "/app/backups", "/app/exports"]
USER appuser

CMD ["python", "main.py"]

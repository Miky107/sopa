# Mirrors .github/workflows/ci.yml: Python 3.11, standard library only, plus git
# for the release and marketplace tests.
FROM python:3.11-slim
RUN apt-get update && apt-get install -y --no-install-recommends git zip unzip \
    && rm -rf /var/lib/apt/lists/*
ENV PYTHONDONTWRITEBYTECODE=1

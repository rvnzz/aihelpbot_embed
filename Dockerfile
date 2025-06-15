FROM ghcr.io/astral-sh/uv:python3.12-bookworm-slim

WORKDIR /app

# Установка системных зависимостей
RUN apt-get update && apt-get install -y \
    build-essential \
    cmake \
    git \
    && rm -rf /var/lib/apt/lists/*


COPY ./app /app

# Создание директории для моделей
RUN mkdir -p models

# Установка зависимостей с помощью uv
RUN uv sync

EXPOSE 8000

CMD ["uv", "run", "python", "main.py"] 
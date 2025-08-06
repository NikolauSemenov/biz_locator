FROM python:3.12-slim-bookworm as base

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONPATH=/app

FROM base as builder

RUN apt-get update && apt-get install -y --no-install-recommends \
    curl \
    && rm -rf /var/lib/apt/lists/*

RUN pip install poetry==2.1.3

WORKDIR /app
COPY pyproject.toml poetry.lock* ./
RUN poetry install --only main --no-root --no-interaction --no-ansi

FROM base as runtime

RUN apt-get update && apt-get install -y --no-install-recommends \
    libpq-dev \
    libffi-dev \
    && rm -rf /var/lib/apt/lists/*

COPY --from=builder /usr/local/lib/python3.12/site-packages /usr/local/lib/python3.12/site-packages
COPY --from=builder /usr/local/bin/poetry /usr/local/bin/poetry

WORKDIR /app

COPY src ./src
COPY migrations ./migrations
COPY alembic.ini .
COPY .env .
COPY pyproject.toml .
COPY poetry.lock* .

RUN poetry install --only main --no-root --no-interaction --no-ansi

CMD ["poetry", "run", "python", "src/main.py"]

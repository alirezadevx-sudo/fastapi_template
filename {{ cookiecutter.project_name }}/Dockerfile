FROM python:3.14-slim AS base

WORKDIR /app

COPY pyproject.toml uv.lock ./

RUN pip install uv
RUN uv sync --frozen

COPY . .

RUN uv sync

EXPOSE 8000

CMD uv run uvicorn main:app --host 0.0.0.0 --port 8000

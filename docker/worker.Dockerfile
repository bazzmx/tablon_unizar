FROM python:3.12-slim

WORKDIR /code

RUN pip install uv

COPY pyproject.toml .
COPY README.md .

COPY app ./app

RUN uv sync

ENV PATH="/code/.venv/bin:$PATH"
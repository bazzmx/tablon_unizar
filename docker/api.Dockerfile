FROM python:3.14-slim

WORKDIR /code

RUN pip install uv

COPY pyproject.toml .
COPY README.md .
COPY alembic.ini .
COPY docker/entrypoint.sh /code/entrypoint.sh
COPY alembic ./alembic
COPY app ./app

RUN chmod +x /code/entrypoint.sh
RUN uv sync

ENV PATH="/code/.venv/bin:$PATH"

#CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
CMD ["/code/entrypoint.sh"]
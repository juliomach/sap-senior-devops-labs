FROM python:3.12-slim AS base
WORKDIR /app

FROM python:3.12-slim
WORKDIR /app
RUN useradd --create-home --uid 10001 appuser
COPY app.py .
USER 10001
EXPOSE 8080
CMD ["python", "app.py"]

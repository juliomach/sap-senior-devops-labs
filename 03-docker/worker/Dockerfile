FROM python:3.12-slim
WORKDIR /app
RUN useradd --create-home --uid 10001 appuser
COPY worker.py .
USER 10001
EXPOSE 8081
CMD ["python", "worker.py"]

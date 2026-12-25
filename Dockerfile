# Stage 1: install the libraries
FROM python:3.13-slim AS base
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app.py .

# Stage 2: run the tests
FROM base AS test
RUN pip install --no-cache-dir pytest==9.2.0
COPY tests/ tests/
RUN python -m pytest -q

# Stage 3: the final image (no tests, no root user)
FROM base AS runtime
RUN python -m pip uninstall -y pip && \
    useradd --uid 10001 --no-create-home appuser
USER 10001
EXPOSE 8000
HEALTHCHECK --interval=30s --timeout=3s --retries=3 \
  CMD ["python", "-c", "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/health', timeout=3)"]
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "--workers", "2", "--no-control-socket", "app:app"]

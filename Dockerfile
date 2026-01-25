FROM python:3.13-slim

WORKDIR /app

# Copier les fichiers de dependances
COPY requirements-app.txt pyproject.toml ./

RUN pip install --no-cache-dir -r requirements-app.txt || true

COPY mastermind/ ./mastermind/

ENV PYTHONPATH=/app

CMD ["python", "-m", "mastermind"]


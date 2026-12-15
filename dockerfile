
FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

WORKDIR /app

# Copy package metadata first
COPY pyproject.toml README.md ./

# Copy source and tests
COPY src/ ./src/
COPY tests/ ./tests/

# Install project and development dependencies
RUN python -m pip install --upgrade pip \
    && python -m pip install --no-cache-dir ".[dev]"

# Run the test suite by default
CMD ["python", "-m", "pytest", "-v"]

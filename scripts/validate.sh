
#!/usr/bin/env bash

set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

cd "$ROOT_DIR"

echo "=================================="
echo " HeII Lab - Local Validation"
echo "=================================="

echo ""
echo "[1/3] Running local tests..."

python -m pytest -v

echo ""
echo "[2/3] Building Docker image..."

docker compose build

echo ""
echo "[3/3] Running tests inside Docker..."

docker compose run --rm heii-lab

echo ""
echo "=================================="
echo " Validation completed successfully"
echo "=================================="

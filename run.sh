#!/bin/bash
set -e
cd "$(dirname "$0")"
export PYTHONPATH="."

echo "=== Этап 2: байты спецификации ==="
python3 -m src.main \
  --source fixtures/spec_cases.json \
  --output output/spec.bin \
  --test-mode

echo "=== Юнит-тесты ==="
python3 -m unittest discover -s tests -v

echo "=== ГОТОВО ==="

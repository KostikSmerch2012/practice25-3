#!/bin/bash
set -e
cd "$(dirname "$0")"
export PYTHONPATH="."

echo "=== Ошибка: нет --source ==="
set +e
python3 -m src.main --output output/program.bin
set -e

echo "=== Этап 1: поля A, B, C ==="
python3 -m src.main \
  --source fixtures/spec_cases.json \
  --output output/program.bin \
  --test-mode

echo "=== Юнит-тесты ==="
python3 -m unittest discover -s tests -v

echo "=== ГОТОВО ==="

#!/bin/bash
set -e
cd "$(dirname "$0")"
export PYTHONPATH="."

echo "=== Сборка программы копирования ==="
python3 -m src.main \
  --source fixtures/copy_array.json \
  --output output/copy.bin

echo "=== Интерпретатор: дамп 200-202 ==="
python3 -m src.machine \
  --binary output/copy.bin \
  --dump output/copy.xml \
  --range 200-202

echo "=== Юнит-тесты ==="
python3 -m unittest discover -s tests -v

echo "=== ГОТОВО ==="

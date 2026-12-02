#!/bin/bash
set -e
cd "$(dirname "$0")"
export PYTHONPATH="."

echo "=== Сборка и запуск sgn ==="
python3 -m src.main \
  --source fixtures/sgn_demo.json \
  --output output/sgn.bin

python3 -m src.machine \
  --binary output/sgn.bin \
  --dump output/sgn.xml \
  --range 410-412

echo "=== Юнит-тесты ==="
python3 -m unittest discover -s tests -v

echo "=== ГОТОВО ==="

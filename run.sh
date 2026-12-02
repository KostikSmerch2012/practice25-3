#!/bin/bash
set -e
cd "$(dirname "$0")"
export PYTHONPATH="."

run_vector() {
  name="$1"
  range="$2"
  python3 -m src.main \
    --source "fixtures/${name}.json" \
    --output "output/${name}.bin"
  python3 -m src.machine \
    --binary "output/${name}.bin" \
    --dump "output/${name}.xml" \
    --range "$range"
}

echo "=== Вектор A: 500-508 ==="
run_vector vector_a 500-508

echo "=== Вектор B: 600-608 ==="
run_vector vector_b 600-608

echo "=== Вектор C: 700-708 ==="
run_vector vector_c 700-708

echo "=== Юнит-тесты ==="
python3 -m unittest discover -s tests -v

echo "=== ГОТОВО ==="

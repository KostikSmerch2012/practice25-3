"""Три программы: sgn над вектором длины 9."""

import os
import sys
import unittest

ROOT = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..")
)
sys.path.insert(0, ROOT)

from src.constants import (
    BASE_VECTOR_A,
    BASE_VECTOR_B,
    BASE_VECTOR_C,
    EMPTY_COUNT,
    SGN_NEG,
    SGN_POS,
    VECTOR_LEN,
)
from src.cpu import run_program
from src.encode import encode_program
from src.translate import translate_file


def _fixture(name):
    """Путь к файлу в каталоге fixtures."""
    return os.path.join(ROOT, "fixtures", name)


def _run(name):
    """Собирает и выполняет программу."""
    program = translate_file(_fixture(name))
    _chunks, blob = encode_program(program)
    return run_program(blob)


class TestVector(unittest.TestCase):
    """Результат sgn записывается в тот же вектор."""

    def test_vector_a(self):
        """Смесь отрицательных, нуля и положительных."""
        expected = [
            SGN_NEG, SGN_NEG, EMPTY_COUNT,
            SGN_POS, SGN_POS, SGN_POS,
            SGN_POS, SGN_POS, SGN_POS,
        ]
        self._check("vector_a.json", BASE_VECTOR_A, expected)

    def test_vector_b(self):
        """Вектор из нулей остаётся нулевым."""
        expected = [EMPTY_COUNT] * VECTOR_LEN
        self._check("vector_b.json", BASE_VECTOR_B, expected)

    def test_vector_c(self):
        """Чередование знаков и нуля."""
        expected = [
            SGN_POS, SGN_NEG, SGN_POS,
            SGN_NEG, SGN_POS, SGN_NEG,
            SGN_POS, EMPTY_COUNT, SGN_POS,
        ]
        self._check("vector_c.json", BASE_VECTOR_C, expected)

    def _check(self, name, base, expected):
        """Сравнивает девять ячеек памяти с ожиданием."""
        memory = _run(name)
        self.assertEqual(len(expected), VECTOR_LEN)
        for index, value in enumerate(expected):
            self.assertEqual(memory[base + index], value)


if __name__ == "__main__":
    unittest.main()

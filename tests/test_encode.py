"""Тесты байтового кода по спецификации УВМ."""

import os
import sys
import unittest

ROOT = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..")
)
sys.path.insert(0, ROOT)

from src.constants import (
    SPEC_LOAD_CONST,
    SPEC_LOAD_MEM,
    SPEC_SGN,
    SPEC_STORE_MEM,
)
from src.encode import encode_program
from src.translate import translate_file


def _fixture(name):
    """Путь к файлу в каталоге fixtures."""
    return os.path.join(ROOT, "fixtures", name)


class TestEncode(unittest.TestCase):
    """Байты четырёх тестов совпадают с заданием."""

    def test_spec_bytes(self):
        """Каждая команда даёт свою тестовую последовательность."""
        program = translate_file(_fixture("spec_cases.json"))
        chunks, blob = encode_program(program)
        expected = [
            bytes(SPEC_LOAD_CONST),
            bytes(SPEC_LOAD_MEM),
            bytes(SPEC_STORE_MEM),
            bytes(SPEC_SGN),
        ]
        self.assertEqual(chunks, expected)
        self.assertEqual(blob, b"".join(expected))


if __name__ == "__main__":
    unittest.main()

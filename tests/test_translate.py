"""Тесты перевода JSON в поля A, B, C."""

import os
import sys
import unittest

ROOT = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..")
)
sys.path.insert(0, ROOT)

from src.constants import (
    OP_LOAD_CONST,
    OP_LOAD_MEM,
    OP_SGN,
    OP_STORE_MEM,
)
from src.translate import translate_file


def _fixture(name):
    """Путь к файлу в каталоге fixtures."""
    return os.path.join(ROOT, "fixtures", name)


class TestTranslate(unittest.TestCase):
    """Поля совпадают с тестами спецификации УВМ."""

    def test_spec_cases(self):
        """Четыре команды дают поля из задания."""
        program = translate_file(_fixture("spec_cases.json"))
        expected = [
            {"a": OP_LOAD_CONST, "b": 63, "c": 158},
            {"a": OP_LOAD_MEM, "b": 710, "c": 46},
            {"a": OP_STORE_MEM, "b": 11, "c": 9},
            {"a": OP_SGN, "b": 965, "c": 22},
        ]
        self.assertEqual(program, expected)


if __name__ == "__main__":
    unittest.main()

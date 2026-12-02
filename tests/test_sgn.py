"""Тест команды sgn."""

import os
import sys
import unittest

ROOT = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..")
)
sys.path.insert(0, ROOT)

from src.constants import EMPTY_COUNT, SGN_NEG, SGN_POS
from src.cpu import run_program
from src.encode import encode_program
from src.translate import translate_file


def _fixture(name):
    """Путь к файлу в каталоге fixtures."""
    return os.path.join(ROOT, "fixtures", name)


class TestSgn(unittest.TestCase):
    """Знак отрицательного, нуля и положительного числа."""

    def test_three_signs(self):
        """Результаты лежат в памяти по адресам 410–412."""
        program = translate_file(_fixture("sgn_demo.json"))
        _chunks, blob = encode_program(program)
        memory = run_program(blob)
        self.assertEqual(memory[410], SGN_NEG)
        self.assertEqual(memory[411], EMPTY_COUNT)
        self.assertEqual(memory[412], SGN_POS)


if __name__ == "__main__":
    unittest.main()

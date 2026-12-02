"""Тест копирования массива интерпретатором."""

import os
import sys
import tempfile
import unittest

ROOT = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..")
)
sys.path.insert(0, ROOT)

from src.cpu import run_program
from src.dump import read_dump, write_dump
from src.encode import encode_program
from src.translate import translate_file


def _fixture(name):
    """Путь к файлу в каталоге fixtures."""
    return os.path.join(ROOT, "fixtures", name)


class TestMachine(unittest.TestCase):
    """Массив с адресов 100–102 копируется на 200–202."""

    def test_copy_array(self):
        """После выполнения приёмник совпадает с источником."""
        program = translate_file(_fixture("copy_array.json"))
        _chunks, blob = encode_program(program)
        memory = run_program(blob)
        self.assertEqual(memory[200], memory[100])
        self.assertEqual(memory[201], memory[101])
        self.assertEqual(memory[202], memory[102])
        self.assertEqual(memory[200], 10)
        self.assertEqual(memory[201], 20)
        self.assertEqual(memory[202], 30)

    def test_xml_dump_roundtrip(self):
        """Дамп XML сохраняет выбранный диапазон."""
        memory = {200: 10, 201: 20, 202: 30}
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "dump.xml")
            write_dump(path, memory, 200, 202)
            loaded = read_dump(path)
        self.assertEqual(loaded[200], 10)
        self.assertEqual(loaded[202], 30)


if __name__ == "__main__":
    unittest.main()

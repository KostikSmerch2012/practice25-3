"""Проверка каталога команд, без трансляции."""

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
    SIZE_LOAD_CONST,
    SIZE_LOAD_MEM,
    SIZE_SGN,
    SIZE_STORE_MEM,
)
from src.isa import command_catalog, command_names


class TestIsa(unittest.TestCase):
    """Каталог совпадает со спецификацией варианта 25."""

    def test_four_commands(self):
        """В спецификации ровно четыре команды."""
        catalog = command_catalog()
        self.assertEqual(len(catalog), len(command_names()))
        self.assertEqual(
            command_names(),
            ["load_const", "load_mem", "store_mem", "sgn"],
        )

    def test_opcodes_and_sizes(self):
        """Коды операций и длины команд из задания."""
        by_name = {item["name"]: item for item in command_catalog()}
        self.assertEqual(by_name["load_const"]["opcode"], OP_LOAD_CONST)
        self.assertEqual(by_name["load_const"]["size"], SIZE_LOAD_CONST)
        self.assertEqual(by_name["load_mem"]["opcode"], OP_LOAD_MEM)
        self.assertEqual(by_name["load_mem"]["size"], SIZE_LOAD_MEM)
        self.assertEqual(by_name["store_mem"]["opcode"], OP_STORE_MEM)
        self.assertEqual(by_name["store_mem"]["size"], SIZE_STORE_MEM)
        self.assertEqual(by_name["sgn"]["opcode"], OP_SGN)
        self.assertEqual(by_name["sgn"]["size"], SIZE_SGN)


if __name__ == "__main__":
    unittest.main()

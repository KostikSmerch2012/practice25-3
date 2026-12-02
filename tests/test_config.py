"""Проверка каркаса CLI."""

import os
import sys
import unittest

ROOT = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..")
)
sys.path.insert(0, ROOT)

from src.config import build_parser, validate_config


class TestConfig(unittest.TestCase):
    """Аргументы этапа 1 объявлены, файлы ещё не читаются."""

    def test_defaults(self):
        """Пути пустые, тестовый режим выключен."""
        parser = build_parser()
        args = parser.parse_args([])
        self.assertEqual(args.source, "")
        self.assertEqual(args.output, "")
        self.assertFalse(args.test_mode)

    def test_flags_are_stored(self):
        """Парсер принимает три параметра задания."""
        parser = build_parser()
        args = parser.parse_args(
            [
                "--source",
                "fixtures/spec_cases.json",
                "--output",
                "output/program.bin",
                "--test-mode",
            ]
        )
        self.assertEqual(args.source, "fixtures/spec_cases.json")
        self.assertEqual(args.output, "output/program.bin")
        self.assertTrue(args.test_mode)

    def test_missing_source_exits(self):
        """Пустой --source завершает программу с ошибкой."""
        parser = build_parser()
        args = parser.parse_args(
            ["--output", "output/program.bin"]
        )
        with self.assertRaises(SystemExit):
            validate_config(args)


if __name__ == "__main__":
    unittest.main()

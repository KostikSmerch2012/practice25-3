"""Параметры командной строки ассемблера."""

import argparse
import os
import sys

from src.constants import EMPTY_COUNT, EXIT_ERROR


def build_parser():
    """Создаёт парсер CLI ассемблера."""
    parser = argparse.ArgumentParser(
        description="Ассемблер УВМ, вариант 25",
    )
    _add_paths(parser)
    _add_modes(parser)
    return parser


def _add_paths(parser):
    """Пути к исходнику JSON и будущему бинарному файлу."""
    parser.add_argument(
        "--source",
        default="",
        help="Путь к JSON-программе",
    )
    parser.add_argument(
        "--output",
        default="",
        help="Путь к двоичному файлу-результату",
    )


def _add_modes(parser):
    """Флаг печати полей A, B, C."""
    parser.add_argument(
        "--test-mode",
        action="store_true",
        help="Печать полей A, B, C",
    )


def validate_config(args):
    """Проверяет пути. Двоичный файл на этапе 1 не пишется."""
    source = args.source.strip()
    output = args.output.strip()
    if len(source) == EMPTY_COUNT:
        _fail("не задан параметр --source")
    if len(output) == EMPTY_COUNT:
        _fail("не задан параметр --output")
    if not os.path.isfile(source):
        _fail(f"исходный файл не найден: {source}")
    args.source = source
    args.output = output
    return args


def load_config(argv=None):
    """Разбирает argv и проверяет параметры."""
    parser = build_parser()
    args = parser.parse_args(argv)
    return validate_config(args)


def _fail(message):
    """Печатает ошибку и завершает процесс."""
    print(f"Ошибка: {message}", file=sys.stderr)
    sys.exit(EXIT_ERROR)

"""Параметры командной строки интерпретатора."""

import argparse
import os
import sys

from src.constants import EMPTY_COUNT, EXIT_ERROR


def load_machine_config(argv=None):
    """Разбирает аргументы интерпретатора."""
    parser = _build_parser()
    args = parser.parse_args(argv)
    return _validate(args)


def _build_parser():
    """Создаёт парсер интерпретатора."""
    parser = argparse.ArgumentParser(
        description="Интерпретатор УВМ, вариант 25",
    )
    parser.add_argument("--binary", default="", help="Двоичный файл")
    parser.add_argument("--dump", default="", help="XML-дамп памяти")
    parser.add_argument(
        "--range",
        default="",
        help="Диапазон адресов, например 200-202",
    )
    return parser


def _validate(args):
    """Проверяет пути и диапазон адресов."""
    binary = args.binary.strip()
    dump = args.dump.strip()
    if len(binary) == EMPTY_COUNT:
        _fail("не задан параметр --binary")
    if len(dump) == EMPTY_COUNT:
        _fail("не задан параметр --dump")
    if not os.path.isfile(binary):
        _fail(f"двоичный файл не найден: {binary}")
    start, end = _parse_range(args.range.strip())
    args.binary = binary
    args.dump = dump
    args.start = start
    args.end = end
    return args


def _parse_range(text):
    """Разбирает запись начала и конца диапазона."""
    left, sep, right = text.partition("-")
    if sep == "" or not left.isdigit() or not right.isdigit():
        _fail("диапазон задаётся как начало-конец")
    start = int(left)
    end = int(right)
    if end < start:
        _fail("конец диапазона меньше начала")
    return start, end


def _fail(message):
    """Печатает ошибку и завершает процесс."""
    print(f"Ошибка: {message}", file=sys.stderr)
    sys.exit(EXIT_ERROR)

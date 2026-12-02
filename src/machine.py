"""Точка входа интерпретатора."""

import sys

from src.constants import EXIT_OK
from src.cpu import run_program
from src.dump import write_dump
from src.machine_config import load_machine_config


def main(argv=None):
    """Выполняет двоичный файл и сохраняет дамп памяти."""
    args = load_machine_config(argv)
    code = _read_binary(args.binary)
    memory = run_program(code)
    write_dump(args.dump, memory, args.start, args.end)
    return EXIT_OK


def _read_binary(path):
    """Читает машинный код целиком."""
    with open(path, "rb") as handle:
        return handle.read()


if __name__ == "__main__":
    sys.exit(main())

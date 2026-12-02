"""Точка входа CLI — этап 1 (промежуточное представление)."""

import sys

from src.config import load_config
from src.constants import EXIT_OK
from src.translate import print_program, translate_file


def main(argv=None):
    """Читает JSON и в тестовом режиме печатает поля A, B, C."""
    args = load_config(argv)
    program = translate_file(args.source)
    if args.test_mode:
        print_program(program)
    return EXIT_OK


if __name__ == "__main__":
    sys.exit(main())

"""Точка входа ассемблера — этап 2 (машинный код)."""

import sys

from src.config import load_config
from src.constants import EXIT_OK
from src.encode import encode_program, print_bytes, write_binary
from src.translate import translate_file


def main(argv=None):
    """Переводит JSON в байты и записывает двоичный файл."""
    args = load_config(argv)
    program = translate_file(args.source)
    chunks, blob = encode_program(program)
    write_binary(args.output, blob)
    print(f"команд: {len(program)}")
    if args.test_mode:
        print_bytes(chunks)
    return EXIT_OK


if __name__ == "__main__":
    sys.exit(main())

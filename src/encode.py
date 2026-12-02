"""Упаковка команд в байты машинного кода."""

import os
import sys

from src.constants import (
    ADDR_BITS,
    BIT_SHIFT_B,
    C_SHIFT_FAR,
    C_SHIFT_NEAR,
    CONST_BITS,
    EXIT_ERROR,
    OP_LOAD_CONST,
    OP_LOAD_MEM,
    OP_SGN,
    REG_BITS,
)
from src.isa import command_catalog


def encode_program(program):
    """Возвращает список байтовых команд и общий код."""
    chunks = [encode_instruction(item) for item in program]
    blob = b"".join(chunks)
    return chunks, blob


def encode_instruction(instr):
    """Упаковывает одну команду в little-endian байты."""
    size = instruction_size(instr["a"])
    raw = _pack(instr)
    return raw.to_bytes(size, "little")


def instruction_size(opcode):
    """Длина команды в байтах по коду операции."""
    for item in command_catalog():
        if item["opcode"] == opcode:
            return item["size"]
    _fail(f"неизвестный код операции: {opcode}")


def write_binary(path, blob):
    """Записывает машинный код в выходной файл."""
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "wb") as handle:
        handle.write(blob)


def print_bytes(chunks):
    """Печатает команды в виде 0xEE, 0xF7, ..."""
    for chunk in chunks:
        parts = ", ".join(f"0x{byte:02X}" for byte in chunk)
        print(parts)


def _pack(instr):
    """Собирает битовые поля A, B и C в одно число."""
    b_bits, c_shift, c_bits = _layout(instr["a"])
    raw = instr["a"]
    raw |= _field(instr["b"], b_bits) << BIT_SHIFT_B
    raw |= _field(instr["c"], c_bits) << c_shift
    return raw


def _layout(opcode):
    """Сдвиги и ширины полей B и C."""
    if opcode == OP_LOAD_CONST:
        return REG_BITS, C_SHIFT_NEAR, CONST_BITS
    if opcode == OP_LOAD_MEM or opcode == OP_SGN:
        return ADDR_BITS, C_SHIFT_FAR, REG_BITS
    return REG_BITS, C_SHIFT_NEAR, REG_BITS


def _field(value, width):
    """Оставляет младшие биты поля."""
    mask = (1 << width) - 1
    return value & mask


def _fail(message):
    """Печатает ошибку и завершает процесс."""
    print(f"Ошибка: {message}", file=sys.stderr)
    sys.exit(EXIT_ERROR)

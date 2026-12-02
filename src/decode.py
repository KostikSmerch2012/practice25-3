"""Разбор машинной команды из общей памяти."""

from src.constants import (
    ADDR_BITS,
    BIT_SHIFT_B,
    BYTE_BITS,
    C_SHIFT_FAR,
    C_SHIFT_NEAR,
    CONST_BITS,
    OP_LOAD_CONST,
    OP_LOAD_MEM,
    OP_MASK,
    OP_SGN,
    REG_BITS,
)
from src.encode import instruction_size


def decode_at(memory, pc):
    """Читает команду по байтовому адресу и её длину."""
    opcode = memory.get(pc, 0) & OP_MASK
    size = instruction_size(opcode)
    raw = _read_raw(memory, pc, size)
    return _fields(opcode, raw), size


def _read_raw(memory, pc, size):
    """Собирает байты команды в одно число."""
    raw = 0
    shift = 0
    for offset in range(size):
        raw |= memory.get(pc + offset, 0) << shift
        shift += BYTE_BITS
    return raw


def _fields(opcode, raw):
    """Достаёт поля A, B и C из упакованного слова."""
    b_bits, c_shift, c_bits = _layout(opcode)
    return {
        "a": opcode,
        "b": _bits(raw, BIT_SHIFT_B, b_bits),
        "c": _bits(raw, c_shift, c_bits),
    }


def _layout(opcode):
    """Ширины полей такие же, как при упаковке."""
    if opcode == OP_LOAD_CONST:
        return REG_BITS, C_SHIFT_NEAR, CONST_BITS
    if opcode == OP_LOAD_MEM or opcode == OP_SGN:
        return ADDR_BITS, C_SHIFT_FAR, REG_BITS
    return REG_BITS, C_SHIFT_NEAR, REG_BITS


def _bits(raw, shift, width):
    """Вырезает поле заданной ширины."""
    mask = (1 << width) - 1
    return (raw >> shift) & mask

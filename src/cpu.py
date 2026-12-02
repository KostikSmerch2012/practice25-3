"""Цикл интерпретатора и команды работы с памятью."""

import sys

from src.constants import (
    CONST_BITS,
    EMPTY_COUNT,
    EXIT_ERROR,
    OP_LOAD_CONST,
    OP_LOAD_MEM,
    OP_SGN,
    OP_STORE_MEM,
    REG_COUNT,
    SGN_NEG,
    SGN_POS,
)
from src.decode import decode_at


def run_program(code):
    """Загружает код в общую память и выполняет его."""
    memory = {}
    regs = [EMPTY_COUNT] * REG_COUNT
    for index, byte in enumerate(code):
        memory[index] = byte
    _execute_code(memory, regs, len(code))
    return memory


def _execute_code(memory, regs, limit):
    """Читает команды, пока не кончится загруженный код."""
    pc = EMPTY_COUNT
    while pc < limit:
        instr, size = decode_at(memory, pc)
        if pc + size > limit:
            break
        _execute(instr, regs, memory)
        pc += size


def _execute(instr, regs, memory):
    """Выполняет одну команду УВМ."""
    opcode = instr["a"]
    if opcode == OP_LOAD_CONST:
        _load_const(regs, instr["b"], instr["c"])
        return
    if opcode == OP_LOAD_MEM:
        _load_mem(regs, memory, instr["b"], instr["c"])
        return
    if opcode == OP_STORE_MEM:
        _store_mem(regs, memory, instr["b"], instr["c"])
        return
    if opcode == OP_SGN:
        _sgn(regs, memory, instr["b"], instr["c"])
        return
    _fail(f"неизвестная команда: {opcode}")


def _load_const(regs, reg, value):
    """Кладёт константу в регистр, 17 бит со знаком."""
    regs[reg] = _to_signed(value)


def _load_mem(regs, memory, addr, reg):
    """Читает ячейку памяти в регистр."""
    regs[reg] = memory.get(addr, EMPTY_COUNT)


def _store_mem(regs, memory, src, addr_reg):
    """Пишет регистр в память по адресу из другого регистра."""
    memory[regs[addr_reg]] = regs[src]


def _sgn(regs, memory, addr, reg):
    """Пишет знак регистра в память по адресу."""
    memory[addr] = _sign(regs[reg])


def _sign(value):
    """Возвращает −1, 0 или 1."""
    if value > EMPTY_COUNT:
        return SGN_POS
    if value < EMPTY_COUNT:
        return SGN_NEG
    return EMPTY_COUNT


def _to_signed(value):
    """Переводит 17-битное поле в знаковое число."""
    sign_bit = 1 << (CONST_BITS - 1)
    modulus = 1 << CONST_BITS
    if value >= sign_bit:
        return value - modulus
    return value


def _fail(message):
    """Печатает ошибку и завершает процесс."""
    print(f"Ошибка: {message}", file=sys.stderr)
    sys.exit(EXIT_ERROR)

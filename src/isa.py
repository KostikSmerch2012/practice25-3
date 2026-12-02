"""Каталог команд УВМ. Логики исполнения здесь нет."""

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


def command_catalog():
    """Возвращает описание четырёх команд спецификации."""
    return [
        _load_const(),
        _load_mem(),
        _store_mem(),
        _sgn(),
    ]


def command_names():
    """Имена команд в языке ассемблера JSON."""
    return [item["name"] for item in command_catalog()]


def _load_const():
    """Загрузка константы C в регистр B."""
    return _spec(
        "load_const",
        OP_LOAD_CONST,
        SIZE_LOAD_CONST,
        "константа C пишется в регистр B",
    )


def _load_mem():
    """Чтение памяти B в регистр C."""
    return _spec(
        "load_mem",
        OP_LOAD_MEM,
        SIZE_LOAD_MEM,
        "память[B] пишется в регистр C",
    )


def _store_mem():
    """Запись регистра B по адресу из регистра C."""
    return _spec(
        "store_mem",
        OP_STORE_MEM,
        SIZE_STORE_MEM,
        "регистр B пишется в память[регистр C]",
    )


def _sgn():
    """Знак регистра C записывается в память B."""
    return _spec(
        "sgn",
        OP_SGN,
        SIZE_SGN,
        "sgn(регистр C) пишется в память[B]",
    )


def _spec(name, opcode, size, meaning):
    """Один элемент каталога: имя, код, размер, смысл."""
    return {
        "name": name,
        "opcode": opcode,
        "size": size,
        "fields": ("a", "b", "c"),
        "meaning": meaning,
    }

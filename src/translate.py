"""Перевод JSON-программы во внутренние поля A, B, C."""

import json
import sys

from src.constants import (
    EMPTY_COUNT,
    EXIT_ERROR,
    MAX_ADDR,
    MAX_CONST,
    MAX_REG,
)
from src.isa import command_catalog


def translate_file(path):
    """Читает JSON и возвращает список команд {a, b, c}."""
    data = _read_json(path)
    if not isinstance(data, list):
        _fail("программа должна быть массивом JSON")
    program = []
    for index, item in enumerate(data):
        program.append(_translate_one(item, index))
    return program


def print_program(program):
    """Печатает поля так, как в тестах спецификации."""
    for item in program:
        print(f"A={item['a']}, B={item['b']}, C={item['c']}")


def _read_json(path):
    """Загружает JSON-файл программы."""
    try:
        with open(path, encoding="utf-8") as handle:
            return json.load(handle)
    except json.JSONDecodeError as err:
        _fail(f"некорректный JSON: {err}")
    except OSError as err:
        _fail(f"не удалось прочитать файл: {err}")


def _translate_one(item, index):
    """Переводит одну команду JSON в поля A, B, C."""
    if not isinstance(item, dict):
        _fail(f"команда {index} должна быть объектом")
    name = item.get("op")
    opcode = _opcode(name, index)
    reg_b = _as_int(item.get("b"), index, "b")
    value_c = _as_int(item.get("c"), index, "c")
    _check_limits(name, reg_b, value_c, index)
    return {"a": opcode, "b": reg_b, "c": value_c}


def _opcode(name, index):
    """Возвращает код операции по имени команды."""
    table = {item["name"]: item["opcode"] for item in command_catalog()}
    if name not in table:
        _fail(f"команда {index}: неизвестная операция {name}")
    return table[name]


def _as_int(value, index, field):
    """Проверяет, что поле — целое число."""
    if isinstance(value, bool) or not isinstance(value, int):
        _fail(f"команда {index}: поле {field} должно быть целым")
    return value


def _check_limits(name, reg_b, value_c, index):
    """Проверяет, что B и C помещаются в поля команды."""
    limit_b, limit_c = _limits(name)
    _in_range(reg_b, limit_b, index, "b")
    _in_range(value_c, limit_c, index, "c")


def _limits(name):
    """Максимумы полей B и C для конкретной команды."""
    if name == "load_const":
        return MAX_REG, MAX_CONST
    if name == "store_mem":
        return MAX_REG, MAX_REG
    return MAX_ADDR, MAX_REG


def _in_range(value, limit, index, field):
    """Поле должно быть от нуля до предела включительно."""
    if value < EMPTY_COUNT or value > limit:
        _fail(
            f"команда {index}: поле {field} "
            f"вне диапазона 0..{limit}"
        )


def _fail(message):
    """Печатает ошибку и завершает процесс."""
    print(f"Ошибка: {message}", file=sys.stderr)
    sys.exit(EXIT_ERROR)

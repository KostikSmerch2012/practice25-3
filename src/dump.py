"""Дамп диапазона памяти в XML."""

import os
import xml.etree.ElementTree as etree

from src.constants import EMPTY_COUNT


def write_dump(path, memory, start, end):
    """Сохраняет ячейки от start до end включительно."""
    root = etree.Element("memory")
    addr = start
    while addr <= end:
        _add_cell(root, memory, addr)
        addr += 1
    _write_tree(path, root)


def read_dump(path):
    """Читает дамп в словарь адрес -> значение."""
    tree = etree.parse(path)
    result = {}
    for cell in tree.getroot():
        addr = int(cell.get("address"))
        result[addr] = int(cell.text)
    return result


def _add_cell(root, memory, addr):
    """Добавляет одну ячейку в XML."""
    cell = etree.SubElement(root, "cell")
    cell.set("address", str(addr))
    cell.text = str(memory.get(addr, EMPTY_COUNT))


def _write_tree(path, root):
    """Записывает XML-файл дампа."""
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    tree = etree.ElementTree(root)
    tree.write(path, encoding="utf-8", xml_declaration=True)

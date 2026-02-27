#!/usr/bin/env python3

import sys
from pathlib import Path

from colorama import Fore, Style, init

init(autoreset=True)


def _sort_key(path: Path) -> tuple:
    """Повертає ключ для сортування: спочатку директорії, потім файли, за абеткою."""
    return (not path.is_dir(), path.name.lower())


def print_tree(path: Path, prefix: str = "") -> None:
    """
    Рекурсивно виводить дерево директорії з кольоровим форматуванням
    """
    # Корінь директорії
    if prefix == "":
        name = path.name if path.name else path.resolve().name
        print(f"{Fore.BLUE} {name}{Style.RESET_ALL}")
    else:
        name = path.name

        if path.is_dir():
            print(f"{prefix}{Fore.CYAN}{name}{Style.RESET_ALL}")
        else:
            print(f"{prefix}{Fore.GREEN}{name}{Style.RESET_ALL}")

    if path.is_dir():
        try:
            children = sorted(path.iterdir(), key=_sort_key)
        except PermissionError:
            return

        for child in children:
            branch = "  " if prefix == "" else "    "
            print_tree(child, prefix + branch)


def main() -> None:
    """обробка аргументів та вивід структури."""
    if len(sys.argv) < 2:
        print(f"Використання: {sys.argv[0]} <шлях_до_директорії>")
        sys.exit(1)

    dir_path = Path(sys.argv[1])

    if not dir_path.exists():
        print(f"{Fore.RED}Помилка: шлях не існує: {dir_path}{Style.RESET_ALL}")
        sys.exit(1)

    if not dir_path.is_dir():
        print(f"{Fore.RED}Помилка: вказаний шлях не є директорією: {dir_path}{Style.RESET_ALL}")
        sys.exit(1)

    print_tree(dir_path)


if __name__ == "__main__":
    main()

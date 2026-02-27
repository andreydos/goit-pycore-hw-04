#!/usr/bin/env python3
"""
Бот для роботи з книгою контактів.
"""


def parse_input(user_input: str) -> tuple[str, list[str]]:
    """
    Розбирає рядок на команду та аргументи.
    """
    parts = user_input.strip().split()
    if not parts:
        return "", []
    cmd = parts[0].lower()
    args = parts[1:]
    return cmd, args


def add_contact(args: list[str], contacts: dict) -> str:
    """Додає новий контакт."""
    if len(args) != 2:
        return "Invalid command."
    name, phone = args[0], args[1]
    contacts[name] = phone
    return "Contact added."


def change_contact(args: list[str], contacts: dict) -> str:
    """Змінює номер телефону існуючого контакту. Очікує 2 аргументи: ім'я та новий номер."""
    if len(args) != 2:
        return "Invalid command."
    name, phone = args[0], args[1]
    if name not in contacts:
        return "Contact not found."
    contacts[name] = phone
    return "Contact updated."


def show_phone(args: list[str], contacts: dict) -> str:
    """Показує номер телефону контакту"""
    if len(args) != 1:
        return "Invalid command."
    name = args[0]
    if name not in contacts:
        return "Contact not found."
    return contacts[name]


def show_all(args: list[str], contacts: dict) -> str:
    """Показує всі збережені контакти."""
    if len(args) != 0:
        return "Invalid command."
    if not contacts:
        return "No contacts saved."
    lines = []
    for name, phone in contacts.items():
        lines.append(f"{name}: {phone}")
    return "\n".join(lines)


def main() -> None:
    contacts = {}
    print("Welcome to the assistant bot!")

    while True:
        user_input = input("Enter a command: ")
        command, args = parse_input(user_input)

        if command in ["close", "exit"]:
            print("Good bye!")
            break

        elif command == "hello":
            print("How can I help you?")

        elif command == "add":
            print(add_contact(args, contacts))

        elif command == "change":
            print(change_contact(args, contacts))

        elif command == "phone":
            print(show_phone(args, contacts))

        elif command == "all":
            print(show_all(args, contacts))

        else:
            print("Invalid command.")


if __name__ == "__main__":
    main()

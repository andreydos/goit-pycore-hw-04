def total_salary(path: str) -> tuple[float, float]:
    total = 0.0
    count = 0

    try:
        with open(path, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue

                parts = line.split(",")
                if len(parts) != 2:
                    raise ValueError(
                        f"Неправильний формат рядка: '{line}'. "
                        "Очікується формат: 'Ім'я,зарплата'"
                    )

                try:
                    salary = float(parts[1].strip())
                except ValueError:
                    raise ValueError(
                        f"Зарплата має бути числом: '{parts[1]}' у рядку '{line}'"
                    )

                total += salary
                count += 1

    except FileNotFoundError:
        raise FileNotFoundError(f"Файл не знайдено: {path}")
    except PermissionError:
        raise PermissionError(f"Немає доступу до файлу: {path}")

    if count == 0:
        return (0.0, 0.0)

    average = total / count
    return (total, average)


if __name__ == "__main__":
    try:
        total, average = total_salary("salary_file.txt")
        print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")
    except (FileNotFoundError, ValueError, PermissionError) as e:
        print(f"Помилка: {e}")

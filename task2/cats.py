def get_cats_info(path: str) -> list[dict]:
    cats_info = []

    try:
        with open(path, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue

                parts = line.split(",")
                if len(parts) != 3:
                    raise ValueError(
                        f"Неправильний формат рядка: '{line}'. "
                        "Очікується формат: 'id,ім'я,вік'"
                    )

                cat_id, name, age = parts[0].strip(), parts[1].strip(), parts[2].strip()
                cats_info.append({
                    "id": cat_id,
                    "name": name,
                    "age": age,
                })

    except FileNotFoundError:
        raise FileNotFoundError(f"Файл не знайдено: {path}")
    except PermissionError:
        raise PermissionError(f"Немає доступу до файлу: {path}")

    return cats_info


if __name__ == "__main__":
    try:
        cats_info = get_cats_info("cats_file.txt")
        print(cats_info)
    except (FileNotFoundError, ValueError, PermissionError) as e:
        print(f"Помилка: {e}")

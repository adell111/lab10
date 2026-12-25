def read_lines(filename):
    try:
        with open(filename, encoding="utf-8-sig") as file:
            return file.readlines()
    except (OSError, UnicodeError):
        # При ошибке функция всё равно возвращает список.
        print(f"Не удалось прочитать файл: {filename}")
        return []


if __name__ == "__main__":
    filename = input("Имя файла: ")
    for line in read_lines(filename):
        print(line, end="")

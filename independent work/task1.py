def show_notes():
    # Выводим весь файл, включая заметки из предыдущих запусков.
    with open("notes.txt", encoding="utf-8") as file:
        print("Все записи:")
        print(file.read(), end="")


def main():
    print("Введите заметки (пустая строка завершает ввод):")
    notes = []
    while True:
        try:
            note = input()
        except EOFError:
            break
        if not note:
            break
        notes.append(note)

    try:
        # Режим a дописывает новые заметки, сохраняя старые.
        with open("notes.txt", "a", encoding="utf-8") as file:
            if notes:
                with open("notes.txt", encoding="utf-8") as previous_file:
                    previous_notes = previous_file.read()
                # Если у старой записи нет перевода строки, отделяем её от новой.
                if previous_notes and not previous_notes.endswith("\n"):
                    file.write("\n")
                file.write("\n".join(notes) + "\n")
        show_notes()
    except (OSError, UnicodeError):
        print("Ошибка: не удалось прочитать или записать notes.txt.")


if __name__ == "__main__":
    main()

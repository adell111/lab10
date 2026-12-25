from math import isfinite


def main():
    numbers = []
    try:
        with open("numbers.txt", encoding="utf-8-sig") as file:
            for line_number, line in enumerate(file, 1):
                # Пустые строки пропускаем, а для неверных чисел показываем номер строки.
                if not line.strip():
                    continue
                try:
                    number = float(line)
                    if not isfinite(number):
                        raise ValueError
                except ValueError:
                    print(f"Пропущено некорректное число в строке {line_number}.")
                    continue
                numbers.append(number)

        # Без чисел среднее вычислить нельзя.
        if not numbers:
            print("В numbers.txt нет корректных чисел.")
            return

        total = sum(numbers)
        if not isfinite(total):
            print("Ошибка: сумма чисел слишком велика.")
            return

        # В файле остаётся только результат текущего расчёта.
        with open("result.txt", "w", encoding="utf-8") as file:
            file.write(f"Сумма: {total}\nСреднее: {total / len(numbers)}\n")
        print("Результат записан в result.txt.")
    except UnicodeError:
        print("Ошибка: numbers.txt должен быть в кодировке UTF-8.")
    except OSError as error:
        print(f"Ошибка доступа к файлу {error.filename or 'numbers.txt / result.txt'}.")


if __name__ == "__main__":
    main()

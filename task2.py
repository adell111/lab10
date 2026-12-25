import math

numbers = []
try:
    with open("numbers.txt", encoding="utf-8") as file:
        for line in file:
            try:
                number = float(line)
            except ValueError:
                continue
            if math.isfinite(number):
                numbers.append(number)
except FileNotFoundError:
    print("Файл numbers.txt не найден.")
except (OSError, UnicodeError):
    print("Не удалось прочитать файл numbers.txt.")
else:
    if numbers:
        total = sum(numbers)
        print(f"Сумма: {total}")
        print(f"Среднее: {total / len(numbers)}")
        print(f"Максимум: {max(numbers)}")
    else:
        print("В файле numbers.txt нет корректных чисел.")

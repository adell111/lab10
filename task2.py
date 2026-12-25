import math

numbers = []
try:
    # utf-8-sig убирает метку BOM в начале файла, если она есть.
    with open("numbers.txt", encoding="utf-8-sig") as file:
        for line in file:
            try:
                number = float(line)
            except ValueError:
                continue
            # nan и inf преобразуются в float, но не подходят для статистики.
            if math.isfinite(number):
                numbers.append(number)
except FileNotFoundError:
    print("Файл numbers.txt не найден.")
except (OSError, UnicodeError):
    print("Не удалось прочитать файл numbers.txt.")
else:
    if numbers:
        total = sum(numbers)
        # Даже сумма конечных чисел может оказаться слишком большой.
        if math.isfinite(total):
            print(f"Сумма: {total}")
            print(f"Среднее: {total / len(numbers)}")
            print(f"Максимум: {max(numbers)}")
        else:
            print("Ошибка: сумма чисел слишком велика.")
    else:
        print("В файле numbers.txt нет корректных чисел.")

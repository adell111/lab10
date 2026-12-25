import csv
from math import isfinite


def main():
    grades_by_student = {}
    try:
        # csv.reader учитывает запятые внутри полей в кавычках.
        with open("grades.csv", encoding="utf-8-sig", newline="") as file:
            reader = csv.reader(file, strict=True)
            header = next(reader, [])
            if [field.strip() for field in header] != ["ФИО", "Предмет", "Оценка"]:
                print("Ошибка: ожидается заголовок ФИО,Предмет,Оценка.")
                return

            for row in reader:
                if not row:
                    continue
                try:
                    name, subject, grade_text = (field.strip() for field in row)
                    grade = float(grade_text)
                    if not name or not subject or not isfinite(grade):
                        raise ValueError
                except ValueError:
                    print(f"Пропущено: неверные данные в строке {reader.line_num}.")
                    continue
                # Если ФИО встретилось впервые, создаём для него список оценок.
                grades_by_student.setdefault(name, []).append(grade)
    except (OSError, UnicodeError, csv.Error):
        print("Ошибка: не удалось прочитать grades.csv в формате CSV (UTF-8).")
        return

    if not grades_by_student:
        print("В grades.csv нет корректных оценок.")
        return

    print("Средние баллы:")
    for name, grades in grades_by_student.items():
        # :.2f выводит средний балл с двумя знаками после точки.
        print(f"{name}: {sum(grades) / len(grades):.2f}")


if __name__ == "__main__":
    main()

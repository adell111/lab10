import re


try:
    # newline="" сохраняет исходные переводы строк.
    with open("app.log", encoding="utf-8", newline="") as file:
        # Ищем целое слово ERROR, как в первом практическом задании.
        error_lines = [line for line in file if re.search(r"\bERROR\b", line)]

    # Открываем выходной файл только после успешного чтения лога.
    with open("errors.log", "w", encoding="utf-8", newline="") as file:
        file.writelines(error_lines)
    print("Строки со словом ERROR записаны в errors.log.")
except UnicodeError:
    print("Ошибка: app.log должен быть в кодировке UTF-8.")
except OSError as error:
    print(f"Ошибка доступа к файлу {error.filename or 'app.log / errors.log'}.")

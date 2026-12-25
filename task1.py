import re

try:
    with open("app.log", encoding="utf-8") as file:
        for line in file:
            if re.search(r"\bERROR\b", line):
                print(line.rstrip("\n"))
except FileNotFoundError:
    print("Файл app.log не найден.")
except (OSError, UnicodeError):
    print("Не удалось прочитать файл app.log.")

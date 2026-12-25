counts = {"ERROR": 0, "WARNING": 0, "INFO": 0}

try:
    with open("app.log", encoding="utf-8-sig") as file:
        for line in file:
            parts = line.split(maxsplit=3)
            if len(parts) != 4:
                continue

            # Уровень стоит после даты и времени. Сообщение не проверяем.
            for level in counts:
                if parts[2] == f"[{level}]":
                    counts[level] += 1
except (OSError, UnicodeError):
    print("Не удалось прочитать app.log.")
else:
    report = "\n".join(f"{level}: {count}" for level, count in counts.items())
    print(report)
    try:
        with open("report.txt", "w", encoding="utf-8") as file:
            file.write(report + "\n")
    except OSError:
        print("Не удалось записать report.txt.")

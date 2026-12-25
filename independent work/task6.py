try:
    with open("tasks.txt", encoding="utf-8") as file:
        tasks = file.read().splitlines()
except FileNotFoundError:
    # При первом запуске задач ещё нет.
    tasks = []
except (OSError, UnicodeError):
    print("Не удалось прочитать tasks.txt.")
    raise SystemExit(1)

while True:
    for number, task in enumerate(tasks, 1):
        print(f"{number}. {task}")

    choice = input("1 — добавить, 2 — отметить, 0 — выйти: ")
    if choice == "0":
        break
    if choice == "1":
        text = input("Задача: ").strip()
        if not text:
            continue
        tasks.append(f"[ ] {text}")
    elif choice == "2":
        try:
            number = int(input("Номер задачи: "))
        except ValueError:
            print("Неверный номер.")
            continue
        if not 1 <= number <= len(tasks):
            print("Неверный номер.")
            continue
        # Меняем только отметку, оставляя текст задачи.
        tasks[number - 1] = "[X]" + tasks[number - 1][3:]
    else:
        print("Выберите пункт меню.")
        continue

    # После каждого изменения сразу сохраняем список.
    try:
        with open("tasks.txt", "w", encoding="utf-8") as file:
            file.write("\n".join(tasks) + "\n")
    except OSError:
        print("Не удалось записать tasks.txt.")
        break

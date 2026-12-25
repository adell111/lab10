def get_hostname(address):
    # В этом задании разбираем полные адреса с разделителем ://.
    if "://" not in address:
        return None

    address = address.split("://", 1)[1]

    # Убираем путь, параметры запроса, фрагмент и порт.
    hostname = address.split("/")[0]
    hostname = hostname.split("?")[0]
    hostname = hostname.split("#")[0]
    hostname = hostname.split(":")[0]

    # Регистр букв не должен влиять на подсчёт доменов.
    return hostname.lower()


# Множество хранит каждый домен только один раз.
domains = set()

try:
    with open("urls.txt", encoding="utf-8-sig") as file:
        for line in file:
            hostname = get_hostname(line.strip())

            if hostname:
                domains.add(hostname)

    for domain in sorted(domains):
        print(domain)

    print(f"Количество уникальных доменов: {len(domains)}")

except FileNotFoundError:
    print("Файл urls.txt не найден.")

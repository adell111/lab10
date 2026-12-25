def get_hostname(address):
    if "://" not in address:
        return None

    address = address.split("://", 1)[1]

    hostname = address.split("/")[0]
    hostname = hostname.split("?")[0]
    hostname = hostname.split("#")[0]
    hostname = hostname.split(":")[0]

    return hostname.lower()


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
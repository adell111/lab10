from urllib.parse import urlsplit


def get_hostname(address):
    if any(char.isspace() for char in address):
        return None

    try:
        url = urlsplit(address)
        hostname = url.hostname
        if not url.scheme or not hostname or url.netloc.count("@") > 1:
            return None

        # Чтение port проверяет корректность порта.
        url.port

        if ":" not in hostname:
            hostname = hostname.removesuffix(".")
            for label in hostname.split("."):
                if label != label.strip("-") or not label.replace("-", "").isalnum():
                    return None
        return hostname
    except ValueError:
        return None


domains = set()
try:
    with open("urls.txt", encoding="utf-8-sig") as file:
        for line in file:
            hostname = get_hostname(line.strip())
            if hostname:
                domains.add(hostname)
except FileNotFoundError:
    print("Файл urls.txt не найден.")
except (OSError, UnicodeError):
    print("Не удалось прочитать файл urls.txt.")
else:
    for domain in sorted(domains):
        print(domain)
    print(f"Количество уникальных доменов: {len(domains)}")

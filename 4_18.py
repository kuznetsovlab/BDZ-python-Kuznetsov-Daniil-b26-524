import re
import json
import logging
from collections import Counter

logging.basicConfig(level=logging.INFO)

HTTP = Counter()
URL = Counter()
errors = 0

try:
    with open("access.log", "r") as file:
        logging.info("Начало чтения файла")

        for line in file:
            match = re.search(
                r"(\d{1,3}\.){3}\d{1,3}\s+"
                r"(GET|POST|PUT|DELETE|PATCH)\s+"
                r"(\S+)\s+"
                r"(\d{3})",
                line
            )

            if match:
                ip = match.group(0).split()[0]
                http = match.group(2)
                url = match.group(3)
                status = int(match.group(4))

                HTTP[http] += 1
                URL[url] += 1

                if 400 <= status < 500:
                    errors += 1

        logging.info("Чтение файла завершено")

    most_url = URL.most_common(1)[0][0] if URL else None

    result = {
        "HTTP": dict(HTTP),
        "errors_4xx": errors,
        "most_common_url": most_url
    }

    with open("result.json", "w") as file:
        json.dump(result, file, indent=4)

    print(result)

except OSError as e:
    logging.error(f"Ошибка работы с файлом: {e}")
def read_file(path):
    try:
        with open(path, "r", encoding="utf-8") as file:
            return file.read()

    except FileNotFoundError:
        print("Ошибка: файл не найден.")

    except PermissionError:
        print("Ошибка: нет прав доступа к файлу.")

    except UnicodeDecodeError:
        print("Ошибка: файл невозможно прочитать как текст.")

    except OSError as error:
        print(f"Ошибка операционной системы: {error}")

    return None


path = input("Введите путь к файлу: ")

content = read_file(path)

if content is not None:
    print("Содержимое файла:")
    print(content)
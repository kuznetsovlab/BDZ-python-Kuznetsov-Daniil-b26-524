from pathlib import Path


folder_name = input("Каталог: ")
extension = input("Расширение: ")

folder = Path(folder_name)

if not folder.exists():
    print("Каталог не существует")

if not folder.is_dir():
    print("Указанный путь не является каталогом")

else: 
    if not extension.startswith("."):
        extension = "." + extension

    search = "*" + extension

    dict_files = {}
    count = 0

    for item in folder.rglob(search):
        if item.is_file():
            size = item.stat().st_size
            print(item, "-", size, "байт")
            count += 1
    if count == 0:
        print("Файлы не найдены")


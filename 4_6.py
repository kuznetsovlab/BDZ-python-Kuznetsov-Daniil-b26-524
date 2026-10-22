from pathlib import Path 

folder = Path("my_folder")

file_count = 0
dir_count = 0
total_size = 0

py_files = []

for item in folder.rglob("*"):
    if item.is_file():
        file_count += 1
        total_size += item.stat().st_size
        if item.suffix == ".py":
            py_files.append(item)
    if item.is_dir():
        dir_count +=1

print("Количество файлов:", file_count)
print("Количество подкаталогов:", dir_count)
print("Суммарный размер файлов:", total_size)

print("Python-файлы:")
for file in py_files:
    print(file)
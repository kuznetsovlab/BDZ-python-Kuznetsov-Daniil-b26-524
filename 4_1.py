line_count = 0
word_count = 0
char_count = 0
max_line = 0

with open("data.txt", "r", encoding = "utf-8") as file:
    for line in file:
        line_count += 1
        word_count += len(line.split())
        char_count += len(line) # or line.rstrip("\n\t")
        clear_lenght = len(line.rstrip("\n\t"))
        max_line = max(max_line, clear_lenght)

print("Количество строк:", line_count)
print("Количество слов:", word_count)
print("Количество символов:", char_count)
print("Длина самой длинной строки:", max_line)
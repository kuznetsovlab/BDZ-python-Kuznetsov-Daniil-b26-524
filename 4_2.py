def is_number(n: str) -> bool:
    try:
        int(n)
        return True
    except ValueError:
        return False


with open("numbers.txt", "r", encoding="utf-8") as file:
    min_num = None
    max_num = None
    counter = 0
    summ = 0

    for number in file:
        number = number.strip()

        if is_number(number):
            num = int(number)

            summ += num
            counter += 1

            if min_num is None:
                min_num = num
                max_num = num
            else:
                max_num = max(max_num, num)
                min_num = min(min_num, num)


with open("result.txt", "w", encoding="utf-8") as file:
    if counter > 0:
        average = summ / counter

        file.write(f"Минимальное значение: {min_num}\n")
        file.write(f"Максимальное значение: {max_num}\n")
        file.write(f"Среднее арифметическое: {average}\n")
    else:
        file.write("В файле нет корректных чисел.\n")
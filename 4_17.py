with open("data.txt", "r") as file:
    minimum = None
    maximum = None
    summ = 0
    count = 0

    for line in file:
        num = int(line)

        if maximum is None:
            maximum = num

        if minimum is None:
            minimum = num

        maximum = max(maximum, num)
        minimum = min(minimum, num)

        summ += num
        count += 1

    average = summ / count if count > 0 else 0

print(f"Сумма: {summ}")
print(f"Минимум: {minimum}")
print(f"Максимум: {maximum}")
print(f"Количество: {count}")
print(f"Среднее: {average}")
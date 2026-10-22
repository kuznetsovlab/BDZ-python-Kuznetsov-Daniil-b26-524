import csv

total_score = 0
student_count = 0

max_score = None
best_student = None

groups = {}

with open("students.csv", "r", encoding="utf-8", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        name = row["name"]
        group = row["group"]
        score = int(row["score"])

        # Средний балл всех студентов
        total_score += score
        student_count += 1

        # Студент с максимальным баллом
        if max_score is None:
            max_score = score
            best_student = name

        if score > max_score:
            max_score = score
            best_student = name
        
        # Статистика групп
        if group not in groups:
            groups[group] = {
                "sum": 0,
                "count": 0
            }

        groups[group]["sum"] += score
        groups[group]["count"] += 1


average_score = total_score/student_count

print("Средний балл:", average_score)
print("Лучший студент:", best_student)
print("Максимальный балл:", max_score)

for group, data in groups.items():
    group_average = data["sum"] / data["count"]
    print(group, group_average)
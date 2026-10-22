import json

with open("students.json", "r", encoding="utf-8") as file:
    students = json.load(file)

max_score = None
best_student = None

for student in students:
    student["passed"] = student["score"] >= 60

    if max_score is None or student["score"] > max_score:
        max_score = student["score"]
        best_student = student["name"]


with open("result.json", "w", encoding="utf-8") as file:
    json.dump(
        students,
        file,
        ensure_ascii=False,
        indent=4
    )
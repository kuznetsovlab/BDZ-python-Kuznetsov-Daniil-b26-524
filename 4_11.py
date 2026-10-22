import re

with open("log.txt", "r") as file:
    users = []
    ERRORS = []
    users_with_error = []

    for line in file:
        user = re.findall(r"User (\d+)", line)
        user_with_error = re.findall(r"ERROR User (\d+)", line)

        users.extend(user)
        users_with_error.extend(user_with_error)

        if re.search(r"ERROR", line):
            ERRORS.append(line.strip())

print(users)
print(ERRORS)
print(users_with_error)
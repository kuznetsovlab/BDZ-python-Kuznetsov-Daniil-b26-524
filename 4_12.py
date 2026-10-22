import re

with open("contacts.txt", "r") as file:
    Emails = []

    for line in file:
        email = re.findall(r"[\w.-]+@[\w.-]+\.\w+", line)
        Emails.extend(email)

    Emails = set(Emails)

print(Emails)
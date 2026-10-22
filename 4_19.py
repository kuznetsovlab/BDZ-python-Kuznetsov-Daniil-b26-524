import re

line = ""
numbers = re.findall(r"(?:\+7|8)\s(?:\d{3}|\(\d{3}\))\s\d{3}-\d{2}-\d{2}", line)
for number in numbers:
    print(number)
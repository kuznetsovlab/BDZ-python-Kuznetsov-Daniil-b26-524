import re

INFO = []
WARNING = []
ERROR = []
users = set()

with open("log.txt", "r") as file:
    for line in file:

        info = re.findall(r"\bINFO\b", line)
        INFO.extend(info)

        warning = re.findall(r"\bWARNING\b", line)
        WARNING.extend(warning)

        error = re.findall(r"\bERROR\b", line)
        ERROR.extend(error)

        if error:
            user = re.findall(r"\bUser\s+(\d+)\b", line)
            users.update(user)

print(f"INFO: {len(INFO)}")
print(f"WARNING: {len(WARNING)}")
print(f"ERROR: {len(ERROR)}")
print(f"Users with errors: {sorted(users, key=int)}")
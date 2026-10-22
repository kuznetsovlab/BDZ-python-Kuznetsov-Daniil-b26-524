from io import StringIO

def count_lines(stream):
    count = 0

    for line in stream:
        count += 1

    return count


with open("data.txt", "r") as file:
    print(count_lines(file))

stream = StringIO("first\nsecond\nthird")
print(count_lines(stream))
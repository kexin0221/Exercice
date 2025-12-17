row = int(input("Please input the row:"))
for i in range(row):
    print(" " * (row - i - 1), end="")
    print("*" * (2 * i + 1))
for i in range(row - 1):
    print(" " * (i + 1), end="")
    print("*" * (2 * row - 2 * i - 3))

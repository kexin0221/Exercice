row = int(input())

for i in range(row):
    print('  ' * (row - 1 - i), end='')
    print('* ' * (2 * i - 1))


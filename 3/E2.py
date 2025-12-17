count = 0
for num in range(3, 101):
    for i in range(2, num):
        if num % i == 0:
            break
    else:
        count = count + 1
        print(num, end='\t')
        if count % 5 == 0:
            print()
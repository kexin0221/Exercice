import random
list = [random.randint(1, 100) for i in range(10)]
print(list)
# for i in range(len(list)):
#     for j in range(i + 1, len(list)):
#         if list[i] > list[j]:
#             list[i], list[j] = list[j], list[i]
list = sorted(list)
print(list)
num = random.randint(1, 100)
print(f'num = {num}')
list.append(num)
for i in range(len(list)):
    if num < list[i]:
        for j in range(len(list)-1, i, -1):
            list[j] = list[j - 1]
        list[i] = num
        break
print(list)
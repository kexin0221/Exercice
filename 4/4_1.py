import random

num = [1, 2, 3, 4, 5]
# for i in range(100):
#     j1 = random.randint(0, len(num) - 1)
#     j2 = random.randint(0, len(num) - 1)
#     num[j1], num[j2] = num[j2], num[j1]
random.shuffle(num)
print(num)

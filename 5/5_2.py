# sum = 0
# for i in range(1, 11):
#     sum += i ** 2
# print(sum)

# import numpy as np
# a = np.arange(1, 11)
# print(np.power(a, 2))

def powerSum(num, i):
    if num > 1:
        return num ** i + powerSum(num - 1, i)
    else:
        return 1
print(powerSum(10, 2))
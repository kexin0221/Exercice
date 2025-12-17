import random
nums = [1, 2, 3, 4, 5]
for i in range(len(nums) - 1):
    j = random.randint(i + 1, len(nums) - 1)
    nums[i], nums[j] = nums[j], nums[i]
print(nums)
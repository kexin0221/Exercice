import random

def generate_random_puzzle():
    # 生成1-8的数字列表
    numbers = list(range(1, 9))
    # 随机打乱顺序
    random.shuffle(numbers)
    # 转换为3x3矩阵，右下角留空
    puzzle = [
        [numbers[0], numbers[1], numbers[2]],
        [numbers[3], numbers[4], numbers[5]],
        [numbers[6], numbers[7], " "]
    ]
    return puzzle

puzzle = generate_random_puzzle()
for i in range(len(puzzle)):
    for j in range(len(puzzle[i])):
        print(puzzle[i][j], end='\t')
    print()
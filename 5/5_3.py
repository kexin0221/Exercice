# matrix1 = [[1, 2, 3], [2, 3, 4], [3, 4, 5]]
# matrix2 = [[2, 3, 4], [3, 4, 5], [4, 5, 6]]
# matrix3 = [[0] * 3, [0] * 3, [0] * 3]
# for i in range(len(matrix3)):
#     for j in range(len(matrix3[i])):
#         matrix3[i][j] = matrix1[i][j] + matrix2[i][j]
# print(matrix3)
import numpy as np
matrix1 = np.array([[1] * 3] * 3)
matrix2 = np.array([[2] * 3] * 3)
print(matrix1 + matrix2)
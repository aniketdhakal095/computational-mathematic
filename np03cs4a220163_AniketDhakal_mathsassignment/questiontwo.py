import numpy as np
def trace(matrix):
    mat = np.array(matrix)
    return np.trace(mat)
mat_3x3 = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
print(trace(mat_3x3)) 
mat_4x4 = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]]
print(trace(mat_4x4))
mat_6x6 = [[1, 2, 3, 4, 5, 6], [7, 8, 9, 10, 11, 12], [13, 14, 15, 16, 17, 18],
           [19, 20, 21, 22, 23, 24], [25, 26, 27, 28, 29, 30], [31, 32, 33, 34, 35, 36]]
print(trace(mat_6x6)) 
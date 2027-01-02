import numpy as np

def transform_matrix(A: list[list[int|float]], T: list[list[int|float]], S: list[list[int|float]]) -> list[list[int|float]]:

    if (len(T) != len(T[0])) and (len(S) != len(S[0])):
            return -1

    def dop(matrix, row, col):
        result = [row.copy() for row in matrix]
        del result[row]
        for i in range(len(result)):
            del result[i][col]
        if len(matrix) == 2:
            result = result[0][0]
        return result
        
    def calc_det(matrix):
        if isinstance(matrix, int):
            return matrix
        result = 0
        for i in range(len(matrix)):
            curr = (-1) ** i
            d = dop(matrix, 0, i)
            result += curr * matrix[0][i] * calc_det(d)
        return result
    
    det_T = calc_det(T)
    det_S = calc_det(S)

    if not(det_T and det_S):
        return -1
    
    def matrixmul(a, b):
        if len(a[0]) != len(b):
            return -1
        c = [[0 for _ in range(len(b[0]))] for _ in range(len(a))]
        def mul_rows(row_1, row_2):
            return sum(row_1[i] * row_2[i] for i in range(len(row_1)))
        for i in range(len(a)):
            for j in range(len(b[0])):
                curr = [b[k][j] for k in range(len(b))]
                c[i][j] = mul_rows(a[i], curr)
        return c
    
    def transpose_matrix(a):
        result = [[0 for _ in range(len(a))] for _ in range(len(a[0]))]
        for i in range(len(a[0])):
            for j in range(len(a)):
                result[i][j] = a[j][i]
        return result

    def scalar_multiply(matrix, scalar):
        for i in range(len(matrix)):
            for j in range(len(matrix[0])):
                matrix[i][j] *= scalar
        return matrix 

    T_T = transpose_matrix(T)

    T_head = [row.copy() for row in T_T]
    for i in range(len(T_T)):
        for j in range(len(T_T[0])):
            T_head[i][j] = (-1) ** (i + j) * calc_det(dop(T_T, i, j))
    
    T_inv = scalar_multiply(T_head, 1/calc_det(T)) 

    return matrixmul(matrixmul(T_inv, A), S)
    # ========== WITH NUMPY ==========
    # try:
    #     np.linalg.inv(S)
    #     transformed_matrix = np.linalg.inv(T) @ A @ S
    #     return transformed_matrix.tolist()
    # except:
    #     return -1
    
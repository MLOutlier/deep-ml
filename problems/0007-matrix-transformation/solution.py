import numpy as np

def transform_matrix(A: list[list[int|float]], T: list[list[int|float]], S: list[list[int|float]]) -> list[list[int|float]]:
    # if len(matrix) != len(matrix[0]):
    #         return -1
    # def calc_det(matrix):
    try:
        np.linalg.inv(S)
        transformed_matrix = np.linalg.inv(T) @ A @ S
        return transformed_matrix.tolist()
    except:
        return -1
    
import numpy as np

def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:
    matrix = np.array(matrix)
    means = matrix.mean(axis=0 if mode == "column" else 1)
    return means.tolist()
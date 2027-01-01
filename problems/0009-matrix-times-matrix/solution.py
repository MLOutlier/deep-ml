def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:
    # ========== WITHOUT NUMPY ==========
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
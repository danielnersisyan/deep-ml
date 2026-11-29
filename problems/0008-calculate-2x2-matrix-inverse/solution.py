def inverse_2x2(matrix: list[list[float]]) -> list[list[float]] | None:
    a = matrix[0][0]
    b = matrix[0][1]
    c = matrix[1][0]
    d = matrix[1][1]
    det = a*d - b*c
    if det == 0:
        return None
    row1 = [1/det*x for x in [d, -b]]
    row2 = [1/det*x for x in [-c, a]]

    return [row1, row2]

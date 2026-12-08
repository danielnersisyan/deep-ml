def shadow(arrow, direction):
    abs_b = (direction[0]**2 + direction[1]**2)**0.5
    ab = sum([x*y for x, y in zip(arrow, direction)])
    return ab/abs_b

def best_slope(xs, ys):
    slopes = [x*y for x, y in zip(xs, ys)]
    weights = [x**2 for x in xs]
    return sum(slopes)/sum(weights)

def effect(paths):
    out = 0
    for path in paths:
        prod = 1
        for element in path:
            prod*=element
        out+=prod
    return out

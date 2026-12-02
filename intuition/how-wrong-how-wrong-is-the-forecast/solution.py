def wrongness(forecast, actual):
    sq_err = [(x-y)**2 for x, y in zip(forecast, actual)]
    return (sum(sq_err)/len(sq_err))**0.5
import numpy as np

def distance(a, b):
    a = np.array(a)
    b = np.array(b)

    dists = a - b

    dists = dists ** 2

    return np.sqrt(np.sum(dists))
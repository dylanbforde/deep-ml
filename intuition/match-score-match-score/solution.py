import numpy as np

def match(taste, movie):
    taste = np.array(taste)
    movie = np.array(movie)

    taste_by_movie = taste * movie

    return np.sum(taste_by_movie)
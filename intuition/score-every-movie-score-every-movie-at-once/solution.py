import numpy as np

def scores(movies, taste):
    movie_x_taste = movies @ taste

    return movie_x_taste
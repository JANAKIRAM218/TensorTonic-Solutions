import numpy as np

def dot_product(x: list, y: list) -> float:
    sum_X=0
    for i in range(len(x)):
        sum_X+=(x[i]*y[i])
    return sum_X
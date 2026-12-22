import numpy as np

def expected_value_discrete(x: list, p: list) -> float:
    n=len(x)
    s=0
    for i in range(n):
        s+=x[i]*p[i]
    return s
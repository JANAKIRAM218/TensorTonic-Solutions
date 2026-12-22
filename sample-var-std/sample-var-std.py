import numpy as np

def sample_var_std(x: list) -> dict:
    n=len(x)
    s=0
    for i in x:
        s+=i 
    mean=s/n
    variance=0
    for i in x:
        variance+=((i-mean)**2)
    variance=variance/(n-1)
    d={}
    d["variance"]=variance
    d["standard_deviation"]=variance**0.5
    return d
        
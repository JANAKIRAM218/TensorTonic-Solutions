from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    d={}
    s=sum(x)/len(x)
    d['mean']=s
    m={}
    for i in x:
        if(i not in m):
            m[i]=1
        else:
            m[i]+=1 
    
    mode=0
    o=0
    for [key,value] in m.items():
        if(value>o):
            o=value
            mode=key 
    d['mode']=mode 
    x.sort()
    n=len(x)
    if n%2!=0:
        median=x[n//2]
    else:
        median=(x[n//2-1]+x[n//2])/2
    d['median']=median
        
    return d
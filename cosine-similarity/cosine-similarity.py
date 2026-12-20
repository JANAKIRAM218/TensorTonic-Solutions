import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    n=len(a)
    dp=0
    am=0
    bm=0
    for i in range(n):
        dp+=(a[i]*b[i])
        am+=a[i]**2
        bm+=b[i]**2
    am=am**0.5 
    bm=bm**0.5
    if am==0 or bm==0:
        return 0 

        
    res=dp/(am*bm)

    
    return res
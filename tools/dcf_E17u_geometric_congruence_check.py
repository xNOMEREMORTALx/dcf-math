import collections
from math import gcd
def plen(n,b):
    r,seen,k=1,{},0
    while r and r not in seen:
        seen[r]=k; r=r*b%n; k+=1
    return None if not r else k-seen[r]
N=bad=0; cond=collections.Counter(); condz=collections.Counter(); tvals=collections.Counter(); zero_notcond=0
for b in range(2,17):
    for n in range(400,3001):
        if gcd(n,b)!=1: continue
        L=plen(n,b)
        if not L: continue
        for a in range(1,7):
            if L%a: continue
            c=L//a
            if c%2: continue
            q=b**a
            r=1;T=0
            for k in range(c): T+=(-1)**k*r; r=r*q%n
            M=(q**c-1)//(q+1); assert M*(q+1)==q**c-1
            G=-M
            N+=1
            if (T-G)%n: bad+=1
            ok=(M%n==0)
            cond[ok]+=1; condz[ok]+=(T==0)
            if T==0 and not ok: zero_notcond+=1
            if ok: tvals[T//n]+=1
print("cases",N,"| T = -(q^c-1)/(q+1) mod n failures:",bad)
print("n | (q^c-1)/(q+1):",cond[True],"vanishing among them",condz[True],round(condz[True]/cond[True],4))
print("not satisfied:",cond[False],"vanishing among them",condz[False],"| T=0 without condition:",zero_notcond)
print("T/n distribution when condition holds (top):",tvals.most_common(8))

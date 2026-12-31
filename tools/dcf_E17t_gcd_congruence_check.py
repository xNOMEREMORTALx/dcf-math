import collections
from math import gcd
def plen(n,b):
    r,seen,k=1,{},0
    while r and r not in seen:
        seen[r]=k; r=r*b%n; k+=1
    return None if not r else k-seen[r]
tot=collections.Counter(); zero=collections.Counter(); viol_zero=0; modfail=0; N=0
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
            g=gcd(n,q+1)
            N+=1
            if (T-c)%g: modfail+=1
            div = (c%g==0)
            tot[div]+=1; zero[div]+=(T==0)
            if T==0 and not div: viol_zero+=1
print("cases",N,"| T = c mod gcd(n,q+1) failures:",modfail,"| vanishing cases with g not dividing c:",viol_zero)
for k in (True,False): print("g | c" if k else "g does not divide c", tot[k], zero[k], round(zero[k]/tot[k],4) if tot[k] else None)

from math import gcd
from collections import defaultdict
def plen(n,b):
    r,seen,k=1,{},0
    while r and r not in seen:
        seen[r]=k; r=r*b%n; k+=1
    return None if not r else k-seen[r]
D=defaultdict(lambda:[0,0,0])
for b in range(2,31):
    for n in range(3,3001):
        if gcd(n,b)!=1: continue
        L=plen(n,b)
        if not L: continue
        for a in range(1,7):
            if L%a: continue
            c=L//a
            if c%4!=2: continue
            q=b**a
            if (pow(q,c//2,n)+1)%n: continue
            M=(q**c-1)//(q+1); div=(M%n==0)
            T=sum((-1)**k*pow(q,k,n) for k in range(c))
            key=('odd' if n%2 else ('2||n' if n%4==2 else '4|n'),'n|M' if div else 'n∤M')
            D[key][0]+=1; D[key][1]+=(T==0)
            if div and T!=0: D[key][2]+=1
for k in sorted(D): print(k,D[k])

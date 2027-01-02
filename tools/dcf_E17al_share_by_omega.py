import sys
from math import gcd
from collections import defaultdict
from sympy import factorint
lo,hi=int(sys.argv[1]),int(sys.argv[2])
def plen(n,b):
    r,k=1,0
    while True:
        r=r*b%n; k+=1
        if r==1: return k
D=defaultdict(lambda:[0,0])
for b in range(2,17):
    for n in range(lo,hi+1):
        if gcd(n,b)!=1: continue
        L=plen(n,b); om=None
        for a in range(1,7):
            if L%a: continue
            c=L//a
            if c%2: continue
            q=b**a
            if pow(q,c,n*(q+1))!=1: continue
            if (pow(q,c//2,n)+1)%n==0: continue
            if om is None: om=min(len(factorint(n)),4)
            r=1;T=0
            for k in range(c):
                T+= r if k%2==0 else -r
                r=r*q%n
            D[om][0]+=1; D[om][1]+=(T==0)
for k in sorted(D): print(lo,"omega",k,D[k][0],D[k][1])

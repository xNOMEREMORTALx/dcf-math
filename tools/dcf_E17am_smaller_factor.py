import sys
from math import gcd
from collections import defaultdict
from sympy import factorint
from sympy.ntheory import n_order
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
        f=factorint(n)
        if len(f)!=2: continue
        L=plen(n,b)
        for a in range(1,7):
            if L%a: continue
            c=L//a
            if c%2: continue
            q=b**a
            if pow(q,c,n*(q+1))!=1: continue
            if (pow(q,c//2,n)+1)%n==0: continue
            (p1,e1),(p2,e2)=f.items(); m1=p1**e1; m2=p2**e2
            o1=n_order(q,m1); o2=n_order(q,m2)
            k1=c//o1; k2=c//o2     # cofactors
            r=1;T=0
            for k in range(c):
                T+= r if k%2==0 else -r
                r=r*q%n
            s=min(m1,m2); key=(0 if s<=10 else 1 if s<=50 else 2 if s<=200 else 3,)
            D[key][0]+=1; D[key][1]+=(T==0)
for k in sorted(D): print(lo,k[0],D[k][0],D[k][1])

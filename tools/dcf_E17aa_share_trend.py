import sys
from math import gcd
from collections import defaultdict
lo,hi=int(sys.argv[1]),int(sys.argv[2])
def plen(n,b):
    r,k=1,0
    while True:
        r=r*b%n; k+=1
        if r==1: return k
D=defaultdict(lambda:[0,0,0,0])
for b in range(2,17):
    for n in range(lo,hi+1):
        if gcd(n,b)!=1: continue
        L=plen(n,b)
        for a in range(1,7):
            if L%a: continue
            c=L//a
            if c%2: continue
            q=b**a
            nM=pow(q,c,n*(q+1))==1
            bin=(n//500)*500
            D[bin][0]+=1
            if not nM: continue
            r=1;T=0
            for k in range(c):
                T+= r if k%2==0 else -r
                r=r*q%n
            D[bin][1]+=1; D[bin][2]+=(T==0)
            xx=pow(q,c//2,n)
            if (xx+1)%n: D[bin][3]+=1
for k in sorted(D): print(k,*D[k])

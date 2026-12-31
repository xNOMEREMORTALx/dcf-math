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
            if pow(q,c,n*(q+1))!=1: continue
            if (pow(q,c//2,n)+1)%n==0: continue
            r=1;T=0
            for k in range(c):
                T+= r if k%2==0 else -r
                r=r*q%n
            i=0 if c<100 else 2
            bn=(n//1000)*1000
            D[bn][i]+=1; D[bn][i+1]+=(T==0)
for k in sorted(D): v=D[k]; print(k,"c<100:",v[0],round(v[1]/max(v[0],1),3),"| c>=100:",v[2],round(v[3]/max(v[2],1),3))

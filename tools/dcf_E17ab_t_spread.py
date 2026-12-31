import math
from math import gcd
from collections import defaultdict
def plen(n,b):
    r,k=1,0
    while True:
        r=r*b%n; k+=1
        if r==1: return k
D=defaultdict(list)
for b in range(2,17):
    for n in range(400,3001):
        if gcd(n,b)!=1: continue
        L=plen(n,b)
        for a in range(1,7):
            if L%a: continue
            c=L//a
            if c%2: continue
            q=b**a
            if pow(q,c,n*(q+1))!=1: continue
            if (pow(q,c//2,n)+1)%n==0: continue   # exclude complementary (forced by pairing)
            r=1;T=0
            for k in range(c):
                T+= r if k%2==0 else -r
                r=r*q%n
            D[c].append(T//n)
bins=[(2,10),(10,30),(30,100),(100,300),(300,1000),(1000,3001)]
print("c-bin | cases | P(t=0) | std(t) | std(t)/sqrt(c) | P0*std")
for lo,hi in bins:
    ts=[t for c,v in D.items() if lo<=c<hi for t in v]
    cs=[c for c,v in D.items() if lo<=c<hi for t in v]
    if not ts: continue
    p0=sum(1 for t in ts if t==0)/len(ts); m=sum(ts)/len(ts)
    sd=math.sqrt(sum((t-m)**2 for t in ts)/len(ts)); cm=sum(cs)/len(cs)
    print(f"{lo}-{hi} | {len(ts)} | {p0:.3f} | {sd:.2f} | {sd/math.sqrt(cm):.3f} | {p0*sd:.3f}  (mean c {cm:.0f})")

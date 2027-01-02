import numpy as np, random, sys
from math import gcd, isqrt
from collections import defaultdict
from sympy.ntheory import n_order
lo,hi,cnt=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3])
random.seed(20270107+lo)
def rseq(q,n,c):
    r=np.ones(1,dtype=np.int64)
    while len(r)<c:
        m=len(r); f=pow(q,m,n); r=np.concatenate([r,(r*f)%n])
    return r[:c]
D=defaultdict(lambda:[0,0])
for n in random.sample(range(lo,hi),cnt):
    for b in range(2,17):
        if gcd(n,b)!=1: continue
        L=n_order(b,n)
        for a in range(1,7):
            if L%a: continue
            c=L//a
            if c%2: continue
            q=b**a
            if pow(q,c,n*(q+1))!=1: continue
            r=rseq(q,n,c); T=int(r[0::2].sum())-int(r[1::2].sum())
            sq='square q' if isqrt(q)**2==q else 'non-square q'
            comp=(pow(q,c//2,n)+1)%n==0
            fam='comp' if comp else 'noncomp'
            D[(sq,fam)][0]+=1; D[(sq,fam)][1]+=(T==0)
            D[(sq,'all')][0]+=1; D[(sq,'all')][1]+=(T==0)
print(lo,hi)
for k in sorted(D): print("  ",k,D[k][0],round(D[k][1]/D[k][0],4))

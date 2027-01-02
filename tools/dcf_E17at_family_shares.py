import numpy as np, random, sys
from math import gcd
from collections import defaultdict
from sympy.ntheory import n_order
from sympy import factorint
lo,hi,cnt=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3])
random.seed(20270103+lo)
def rseq(q,n,c):
    r=np.ones(1,dtype=np.int64)
    while len(r)<c:
        m=len(r); f=pow(q,m,n); r=np.concatenate([r,(r*f)%n])
    return r[:c]
D=defaultdict(lambda:[0,0]); tot=0
for n in random.sample(range(lo,hi),cnt):
    om=len(factorint(n))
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
            comp=(pow(q,c//2,n)+1)%n==0
            if comp: fam='comp c%4=0' if c%4==0 else ('comp c=2 odd n' if n%2 else 'comp c=2 2||n')
            else: fam='noncomp w=%d'%min(om,4)
            D[fam][0]+=1; D[fam][1]+=(T==0); tot+=1
print(lo,hi,"cases",tot)
for k in sorted(D): print(f"  {k:18s} cases {D[k][0]:6d} frac {D[k][0]/tot:.3f} share {D[k][1]/D[k][0]:.3f}")

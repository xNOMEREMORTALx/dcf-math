import random, sys
from math import gcd
from collections import defaultdict
from sympy.ntheory import n_order
from sympy import factorint
lo,hi,cnt=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3])
random.seed(20270104+lo)
D=defaultdict(lambda:[0,0,0]); W=defaultdict(int)
for n in random.sample(range(lo,hi),cnt):
    om=min(len(factorint(n)),5); W[om]+=1
    for b in range(2,17):
        if gcd(n,b)!=1: continue
        L=n_order(b,n)
        for a in range(1,7):
            if L%a: continue
            c=L//a
            if c%2: continue
            q=b**a
            if pow(q,c,n*(q+1))!=1: continue
            comp=(pow(q,c//2,n)+1)%n==0
            D[om][0]+=1; D[om][1]+=comp; D[om][2]+=(comp and c%4==0)
print(lo,"omega mix of sampled n:",{k:round(v/cnt,3) for k,v in sorted(W.items())})
for k in sorted(D): print(f"  omega {k}: nM cases {D[k][0]:6d}  P(comp) {D[k][1]/D[k][0]:.3f}  P(comp & c%4=0) {D[k][2]/D[k][0]:.3f}")

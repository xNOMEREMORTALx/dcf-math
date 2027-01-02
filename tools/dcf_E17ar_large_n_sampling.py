# E17ar (development, not graded): share of T=0 among cases with n | (q^c-1)/(q+1), n sampled near 1e5.
# Predictions written BEFORE running (from note 40 fits at n=1e5): power law A n^-k 0.186; a+b/sqrt(ln n) 0.187; a+b/ln n 0.199;
# A/(ln n)^k 0.210; A/(ln n - c) 0.211.  (pure A/ln n, rejected: 0.229)
import numpy as np, random, sys
from math import gcd
from sympy.ntheory import n_order
random.seed(20270102)
def rseq(q,n,c):
    r=np.ones(1,dtype=np.int64); 
    while len(r)<c:
        m=len(r); f=pow(q,m,n); r=np.concatenate([r,(r*f)%n])
    return r[:c]
cases=zero=0; byc={}
lo,hi=int(sys.argv[1]),int(sys.argv[2]); cnt=int(sys.argv[3]); seed=sys.argv[4] if len(sys.argv)>4 else ''
random.seed(20270102+len(seed)+hash(seed)%1000 if False else 20270102+int(lo))
ns=random.sample(range(lo,hi),cnt)
for n in ns:
    for b in range(2,17):
        if gcd(n,b)!=1: continue
        L=n_order(b,n)
        for a in range(1,7):
            if L%a: continue
            c=L//a
            if c%2: continue
            q=b**a
            if pow(q,c,n*(q+1))!=1: continue
            r=rseq(q,n,c)
            # c power of two lengths: rseq doubles; T = sum (-1)^k r_k
            T=int(r[0::2].sum())-int(r[1::2].sum())
            cases+=1; zero+=(T==0)
print(lo,hi,"n sampled",cnt,"nM cases",cases,"zero",zero,"share",round(zero/cases,4) if cases else None)

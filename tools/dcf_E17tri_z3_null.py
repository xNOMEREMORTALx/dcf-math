import numpy as np
from math import gcd
rng=np.random.default_rng(20261231)
def plen(n,b):
    r,k=1,0
    while True:
        r=r*b%n; k+=1
        if r==1: return k
W={'(1,-1,0)':(1,-1,0),'(1,1,-2)':(1,1,-2)}
res={w:[0,0,0,0] for w in W}  # cases, zero, nullzero, nM(closed form cond) zero
alt=[0,0,0]
for b in range(2,17):
    for n in range(400,1501):
        if gcd(n,b)!=1: continue
        L=plen(n,b)
        for a in range(1,7):
            if L%a: continue
            c=L//a
            q=b**a
            r=[1]*c
            for k in range(1,c): r[k]=r[k-1]*q%n
            arr=np.array(r,dtype=np.int64)
            if c%2==0:
                sg=np.where(np.arange(c)%2==0,1,-1)
                alt[0]+=1; alt[1]+=int((sg*arr).sum()==0); alt[2]+=int((sg*rng.permutation(arr)).sum()==0)
            if c%3: continue
            for name,w in W.items():
                wt=np.array([w[k%3] for k in range(c)],dtype=np.int64)
                R=res[name]; R[0]+=1; R[1]+=int((wt*arr).sum()==0); R[2]+=int((wt*rng.permutation(arr)).sum()==0)
print("alternating (Z2) cases,zero,null:",alt, round(alt[1]/alt[0],4), round(alt[2]/alt[0],4))
for k,v in res.items(): print("Z3 weights",k,v, "share",round(v[1]/v[0],4),"null",round(v[2]/v[0],4))

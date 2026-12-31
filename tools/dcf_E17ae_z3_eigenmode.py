import numpy as np
from math import gcd
rng=np.random.default_rng(20261231)
def plen(n,b):
    r,k=1,0
    while True:
        r=r*b%n; k+=1
        if r==1: return k
R=[0,0,0,0,0]  # cases(3|c), R0=R1=R2, null, cond-holds(n|...)... , zero when fails
rows=[]
for b in range(2,17):
    for n in range(400,1501):
        if gcd(n,b)!=1: continue
        L=plen(n,b)
        for a in range(1,7):
            if L%a or (L//a)%3: continue
            c=L//a; q=b**a
            r=[1]*c
            for k in range(1,c): r[k]=r[k-1]*q%n
            s=[sum(r[j::3]) for j in range(3)]
            z=(s[0]==s[1]==s[2])
            arr=np.array(r); p=rng.permutation(arr); sn=[int(p[j::3].sum()) for j in range(3)]
            R[0]+=1; R[1]+=z; R[2]+=(sn[0]==sn[1]==sn[2])
            # necessary: n | (1-q)(q^c-1)/(q^3-1) and n | (1+q-2q^2)... both single-weight conditions
            c1=((1-q)*(q**c-1)//(q**3-1))%n==0; c2=((1+q-2*q*q)*(q**c-1)//(q**3-1))%n==0
            R[3]+=(c1 and c2); R[4]+=(z and not (c1 and c2))
            rows.append((n,z,c1 and c2))
print("cases",R[0],"eigenmode vanishes",R[1],round(R[1]/R[0],4),"null",R[2],"| both conds hold",R[3],"| zeros when not",R[4])
both=sum(1 for _,z,cc in rows if cc); zz=sum(1 for _,z,cc in rows if cc and z)
print("share when both conds hold:",round(zz/both,4))

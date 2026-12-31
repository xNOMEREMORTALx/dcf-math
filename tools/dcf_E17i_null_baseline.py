import numpy as np, collections
rng=np.random.default_rng(20261231)
def gcd(x,y):
    while y: x,y=y,x%y
    return x
def per(n,b):
    r,ds,seen=1,[],{}
    while r and r not in seen:
        seen[r]=len(ds); r*=b; ds.append(r//n); r%=n
    return None if not r else len(ds)-seen[r]
obs=collections.Counter(); nul=collections.Counter(); tot=collections.Counter()
P=20
for b in range(2,17):
    for n in range(400,1501):
        if gcd(n,b)!=1: continue
        L=per(n,b)
        if not L: continue
        for a in range(1,7):
            if L%a: continue
            c=L//a
            if c%2: continue
            q=b**a
            if (pow(q,c//2,n)+1)%n==0: continue   # non-complementary only
            r=np.empty(c,dtype=np.int64); x=1
            for k in range(c): r[k]=x; x=x*q%n
            sg=np.where(np.arange(c)%2==0,1,-1)
            key="c%4=0" if c%4==0 else "c%4=2"
            tot[key]+=1
            obs[key]+= int((sg*r).sum()==0)
            z=0
            for _ in range(P):
                z+= int((sg*rng.permutation(r)).sum()==0)
            nul[key]+=z
for k in sorted(tot):
    print(k,"cases",tot[k],"observed zero share",round(obs[k]/tot[k],4),"permutation-null share",round(nul[k]/(tot[k]*P),4))

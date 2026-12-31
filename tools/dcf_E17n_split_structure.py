import collections
from sympy import factorint
def gcd(x,y):
    while y: x,y=y,x%y
    return x
def period_len(n,b):
    r,seen,k=1,{},0
    while r and r not in seen:
        seen[r]=k; r=r*b%n; k+=1
    return None if not r else k-seen[r]
div_ok=collections.Counter(); share=collections.defaultdict(lambda:[0,0]); n_split=0
for b in range(2,17):
    for n in range(400,3001):
        if gcd(n,b)!=1: continue
        L=period_len(n,b)
        if not L: continue
        for a in range(1,7):
            if L%a: continue
            c=L//a
            if c%2: continue
            q=b**a
            x=pow(q,c//2,n)
            if (x+1)%n==0: continue
            d=e=1; mixed=False
            for p,k in factorint(n).items():
                pk=p**k
                if (x+1)%pk==0: d*=pk
                elif (x-1)%pk==0: e*=pk
                else: mixed=True
            if mixed: continue
            n_split+=1
            r=[1]
            for k in range(c-1): r.append(r[-1]*q%n)
            T=sum((-1)**k*r[k] for k in range(c))
            mod = d if c%4==0 else e
            div_ok[(c%4, T%mod==0)]+=1
            # reduced sum: T/mod = alternating sum of c/2 integers
            ekey = e if c%4==0 else d
            bucket = ekey if ekey<=12 else (13 if ekey<=50 else 51)
            share[(c%4,bucket)][0]+=1; share[(c%4,bucket)][1]+=(T==0)
print("split cases",n_split); print("divisibility (c mod4, T divisible by d (c=0) / e (c=2)):",dict(div_ok))
for k in sorted(share): print(k, share[k][0], share[k][1], round(share[k][1]/share[k][0],3))

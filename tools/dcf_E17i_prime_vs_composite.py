import collections
from sympy import isprime
def gcd(x,y):
    while y: x,y=y,x%y
    return x
def per(n,b):
    r,ds,seen=1,[],{}
    while r and r not in seen:
        seen[r]=len(ds); r*=b; ds.append(r//n); r%=n
    return None if not r else len(ds)-seen[r]
tot=collections.Counter(); z=collections.Counter()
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
            if (pow(q,c//2,n)+1)%n==0: continue
            T=sum((-1)**k*pow(q,k,n) for k in range(c))
            kind="prime" if isprime(n) else "composite"
            tot[kind]+=1; z[kind]+= (T==0)
for k in tot: print(k,tot[k],z[k],round(z[k]/tot[k],4))

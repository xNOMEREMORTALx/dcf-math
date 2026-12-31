from math import gcd
from sympy import factorint
def plen(n,b):
    r,seen,k=1,{},0
    while r and r not in seen:
        seen[r]=k; r=r*b%n; k+=1
    return None if not r else k-seen[r]
tot={'odd':[0,0],'two':[0,0]}; bad=[]
for b in range(2,31):
    for n in range(3,4001):
        if gcd(n,b)!=1: continue
        L=plen(n,b)
        if not L: continue
        for a in range(1,7):
            if L%a: continue
            c=L//a
            if c%2: continue
            q=b**a; M=(q**c-1)//(q+1)
            if M%n: continue
            x=pow(q,c//2,n)
            for p,e in factorint(n).items():
                m=p**e; y=x%m
                k='two' if p==2 else 'odd'
                tot[k][0]+=1
                if y not in (1,m-1):
                    tot[k][1]+=1
                    if len(bad)<8: bad.append((b,a,n,c,p,e))
print(tot,bad)

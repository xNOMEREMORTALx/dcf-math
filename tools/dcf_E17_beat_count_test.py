import collections
from sympy import factorint
from sympy.ntheory import n_order
def gcd(x,y):
    while y: x,y=y,x%y
    return x
def plen(n,b):
    r,seen,k=1,{},0
    while r and r not in seen:
        seen[r]=k; r=r*b%n; k+=1
    return None if not r else k-seen[r]
tab=collections.defaultdict(lambda:[0,0]); par=collections.Counter(); N=0
for b in range(2,17):
    for n in range(400,3001):
        if gcd(n,b)!=1: continue
        L=plen(n,b)
        if not L: continue
        for a in range(1,7):
            if L%a: continue
            c=L//a
            if c%2: continue
            q=b**a; x=pow(q,c//2,n)
            if (x+1)%n==0: continue
            d=e=1; mixed=False
            for p,k in factorint(n).items():
                pk=p**k
                if (x+1)%pk==0: d*=pk
                elif (x-1)%pk==0: e*=pk
                else: mixed=True
            if mixed: continue
            cd=n_order(q%d,d) if d>1 else 1; ce=n_order(q%e,e) if e>1 else 1
            kd=c//cd; ke=c//ce       # cycles of each component inside one full period c
            B=ke-kd                   # "beat count"
            par[(kd%2,ke%2)]+=1
            r=1; T=0
            for k in range(c):
                T+=(-1)**k*r; r=r*q%n
            key=B if abs(B)<=15 else (99 if B>0 else -99)
            tab[key][0]+=1; tab[key][1]+=(T==0); N+=1
print("split cases",N,"parity of (cycles_d,cycles_e):",dict(par))
print("B = cycles_e - cycles_d: cases, vanishing, share")
for k in sorted(tab): print(k,tab[k][0],tab[k][1],round(tab[k][1]/tab[k][0],3))

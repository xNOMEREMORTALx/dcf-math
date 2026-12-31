from sympy import primerange, n_order, Matrix, Rational
from math import gcd
from fractions import Fraction
def hclass(D):
    h=0;N=-D;a=1
    while 3*a*a<=N:
        for b in range(-a+1,a+1):
            if (b*b-D)%(4*a)==0:
                c=(b*b-D)//(4*a)
                if c<a or (c==a and b<0): continue
                if gcd(gcd(a,abs(b)),c)!=1: continue
                h+=1
        a+=1
    return h
# E17c: other bases, full-reptend primes, p = 3 mod 4: S = sum (-1)^k d_k (k from 0) should be -(b+1) h(-p)
for b in [2,3,5,6,7,10,11,12]:
    tot=bad=0
    for p in primerange(7,1500):
        if b%p==0 or n_order(b,p)!=p-1 or p%4!=3: continue
        r=[pow(b,k,p) for k in range(p-1)]
        d=[(b*x)//p for x in r]
        S=sum((-1)**k*d[k] for k in range(p-1))
        tot+=1
        if S!=-(b+1)*hclass(-p): bad+=1
    print("base",b,"primes p=3 mod 4 tested",tot,"mismatches",bad)
# E17b: base 10, p=3 mod 4, order (p-1)/2
rows=[]
for p in primerange(7,3000):
    if p%4!=3 or n_order(10,p)!=(p-1)//2: continue
    m=(p-1)//2
    r=[pow(10,k,p) for k in range(m)]
    d=[(10*x)//p for x in r]
    S=sum((-1)**k*d[k] for k in range(m))
    T=sum((-1)**k*r[k] for k in range(m))
    # block form: c=m odd so L4189 needs even c; use c=2m (two periods) not needed here
    rows.append((p,S,T,hclass(-p),hclass(-5*p)))
print(len(rows),"index-2 primes; first:",rows[:8])
# exact linear fit S = alpha*h1 + beta*h2 + gamma  (over rationals) using first 3 rows, test on rest
import itertools
A=Matrix([[r[3],r[4],1] for r in rows[:3]]); y=Matrix([r[1] for r in rows[:3]])
try:
    sol=A.LUsolve(y); print("fit",list(sol))
    bad=[r for r in rows if r[3]*sol[0]+r[4]*sol[1]+sol[2]!=r[1]]
    print("fit failures",len(bad),"of",len(rows))
except Exception as e: print("fit err",e)
import numpy as np
X=np.array([[r[3],r[4],1.0] for r in rows]); y=np.array([r[1] for r in rows],float)
coef,res,rk,sv=np.linalg.lstsq(X,y,rcond=None)
pred=X@coef; ss=((y-pred)**2).sum(); st=((y-y.mean())**2).sum()
print("lstsq coef",coef.round(3),"R^2",round(1-ss/st,4),"n",len(rows))

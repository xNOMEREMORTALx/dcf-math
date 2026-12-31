from sympy import primerange, n_order, isprime
from math import gcd, isqrt
def hclass(D):  # D<0 fundamental discriminant; count reduced primitive forms (a,b,c), b^2-4ac=D
    h=0; N=-D
    a=1
    while 3*a*a<=N:
        for b in range(-a+1,a+1):
            if (b*b-D)%(4*a)==0:
                c=(b*b-D)//(4*a)
                if c<a: continue
                if c==a and b<0: continue
                if gcd(gcd(a,abs(b)),c)!=1: continue
                h+=1
        a+=1
    return h
res=[];bad=[]
for n in primerange(7,4000):
    if n_order(10,n)!=n-1: continue   # full reptend primes only
    r=[pow(10,k,n) for k in range(n-1)]
    T=sum((-1)**k*r[k] for k in range(n-1))
    S=T*11//n; assert T*11==n*S
    # actual alternating digit-sum of the period, blocks a=1: digits d_k
    d=[(10*r[k])//n for k in range(n-1)]
    S2=sum((-1)**k*d[k] for k in range(n-1))
    assert S2==S
    if n%4==3:
        h=hclass(-n); pred=-n*h
    else: pred=0
    if T!=pred: bad.append((n,T,pred))
    res.append((n,n%4,T,pred))
print(len(res),"full-reptend primes <4000; mismatches:",bad[:5],len(bad))
print([r for r in res[:12]])

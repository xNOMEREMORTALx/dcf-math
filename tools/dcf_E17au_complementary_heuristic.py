import random
from math import gcd
from sympy import factorint
from sympy.ntheory import n_order
random.seed(20270105)
def stats(om,lo,hi,cnt):
    tot=comp=tn=0; tnm=cnm=0; k=0
    while k<cnt:
        n=random.randrange(lo,hi)
        f=factorint(n)
        if len(f)!=om or any(e>1 for e in f.values()) or n%2==0: continue
        k+=1
        for b in range(2,17):
            if gcd(n,b)!=1: continue
            L=n_order(b,n)
            for a in range(1,7):
                if L%a: continue
                c=L//a
                if c%2: continue
                q=b**a
                comp_=(pow(q,c//2,n)+1)%n==0
                tot+=1; comp+=comp_
                if pow(q,c,n*(q+1))==1: tnm+=1; cnm+=comp_
    return tot,comp/tot,tnm,cnm/max(tnm,1)
print("squarefree odd n; P(comp | c even) [unconditional], then P(comp | c even and n|M)")
for om,th in ((2,1/6),(3,0.0439),(4,0.0133)):
    t,p,tm,pm=stats(om,90000,110000,600 if om<4 else 400)
    print(f"omega {om}: cases {t}  P(comp|c even) {p:.4f}  theory(independent random primes) {th:.4f} | with n|M: cases {tm} P {pm:.4f}")

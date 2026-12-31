from math import gcd
def plen(n,b):
    r,k=1,0
    while True:
        r=r*b%n; k+=1
        if r==1: return k
cnt={'(1,-1,0)':[0,0,0,0],'(1,1,-2)':[0,0,0,0]}  # cond holds: cases,zero ; cond fails: cases,zero
for b in range(2,17):
    for n in range(400,1501):
        if gcd(n,b)!=1: continue
        L=plen(n,b)
        for a in range(1,7):
            if L%a or (L//a)%3: continue
            c=L//a; q=b**a
            r=[1]*c
            for k in range(1,c): r[k]=r[k-1]*q%n
            for name,w,coef in (('(1,-1,0)',(1,-1,0),(1-q)),('(1,1,-2)',(1,1,-2),(1+q-2*q*q))):
                T=sum(w[k%3]*r[k] for k in range(c))
                # T ≡ coef*(q^c-1)/(q^3-1) mod n
                num=coef*(q**c-1); den=q**3-1
                cond=(num//den)%n==0
                i=0 if cond else 2
                cnt[name][i]+=1; cnt[name][i+1]+=(T==0)
                assert T%n==((num//den)%n)  # congruence check
print(cnt)

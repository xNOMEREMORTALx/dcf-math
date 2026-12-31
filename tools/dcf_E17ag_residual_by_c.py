from math import gcd
from collections import Counter
def plen(n,b):
    r,k=1,0
    while True:
        r=r*b%n; k+=1
        if r==1: return k
A=Counter(); V=Counter()
for b in range(2,17):
    for n in range(400,1501):
        if gcd(n,b)!=1: continue
        L=plen(n,b)
        for a in range(1,7):
            if L%a or (L//a)%3: continue
            c=L//a; q=b**a
            if c%2==0 and (pow(q,c//2,n)+1)%n==0: continue
            r=[1]*c
            for k in range(1,c): r[k]=r[k-1]*q%n
            s=[sum(r[j::3]) for j in range(3)]
            key=('even' if c%2==0 else 'odd', 'c<50' if c<50 else ('50-199' if c<200 else 'c>=200'))
            A[key]+=1; V[key]+=(s[0]==s[1]==s[2])
for k in sorted(A): print(k,A[k],V[k],round(V[k]/A[k],3))

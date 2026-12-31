from math import gcd
from collections import Counter
from sympy import isprime
def plen(n,b):
    r,k=1,0
    while True:
        r=r*b%n; k+=1
        if r==1: return k
V=Counter(); A=Counter()
for b in range(2,17):
    for n in range(400,3001):
        if not isprime(n) or gcd(n,b)!=1: continue
        L=plen(n,b)
        for a in range(1,7):
            if L%a or (L//a)%3 or (L//a)%2==0: continue
            c=L//a; q=b**a
            r=[1]*c
            for k in range(1,c): r[k]=r[k-1]*q%n
            s=[sum(r[j::3]) for j in range(3)]
            A[c]+=1; V[c]+=(s[0]==s[1]==s[2])
small=sorted(A)[:12]
print([(c,A[c],V[c]) for c in small])
print("c>=100:",sum(A[c] for c in A if c>=100),sum(V[c] for c in V if c>=100)); print("c<100:",sum(A[c] for c in A if c<100),sum(V[c] for c in V if c<100))

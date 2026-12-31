from math import gcd
from collections import defaultdict
def plen(n,b):
    r,k=1,0
    while True:
        r=r*b%n; k+=1
        if r==1: return k
D=defaultdict(lambda:[0,0])
for b in range(2,17):
    for n in range(400,1501):
        if gcd(n,b)!=1: continue
        L=plen(n,b)
        for a in range(1,7):
            if L%a or (L//a)%3: continue
            c=L//a; q=b**a
            r=[1]*c
            for k in range(1,c): r[k]=r[k-1]*q%n
            s=[sum(r[j::3]) for j in range(3)]; z=(s[0]==s[1]==s[2])
            x=pow(q,c//3,n); cc=(1+x+x*x)%n==0
            key=("cube-compl" if cc else "other", ("c even, Z2-compl" if (pow(q,c//2,n)+1)%n==0 else "c even, not Z2-compl") if c%2==0 else "c odd")
            D[key][0]+=1; D[key][1]+=z
for k,v in sorted(D.items()): print(k,v,round(v[1]/v[0],3))

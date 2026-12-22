"""development: structure of the set of torus pairs for fixed n."""
from math import gcd
from itertools import permutations
def torus(n,a,b):
    c=(a+b)%n; S=[a%n,(-a)%n,b%n,(-b)%n,c,(-c)%n]
    return gcd(gcd(a,b),n)==1 and 0 not in S and len(set(S))==6
def pairs(n): return [(a,b) for a in range(1,n) for b in range(a,n) if torus(n,a,b)]
def gaps(n,a,b):
    c=(a+b)%n; return tuple(sorted((a%n,b%n,(n-c)%n)))
def triples(n):
    return {t for a in range(1,n) for b in range(a,n) if torus(n,a,b) for t in [gaps(n,a,b)]}
def orbits_units(n):
    """orbits of ORDERED torus pairs under unit scaling u*(a,b) and the 12-element symmetry of the triple"""
    P={(a,b) for a in range(1,n) for b in range(1,n) if torus(n,a,b)}
    units=[u for u in range(1,n) if gcd(u,n)==1]
    seen=set(); orb=0
    for p in sorted(P):
        if p in seen: continue
        orb+=1; stack=[p]
        while stack:
            a,b=stack.pop()
            if (a,b) in seen: continue
            seen.add((a,b))
            cands=[]
            for u in units: cands.append(((u*a)%n,(u*b)%n))
            c=(a+b)%n
            for x,y in [(b,a),(a,(n-c)%n),((n-c)%n,a),(b,(n-c)%n),((n-c)%n,b),((n-a)%n,(n-b)%n)]:
                cands.append((x%n,y%n))
            for q in cands:
                if q in P and q not in seen: stack.append(q)
    return orb
for n in list(range(7,31))+[36,37,41,48,53,60]:
    f=len(pairs(n)); t=len(triples(n)); o=orbits_units(n)
    print(n,'f',f,'triples',t,'f/t',round(f/t,3) if t else None,'orbits',o, 'phi',sum(1 for u in range(1,n) if gcd(u,n)==1))

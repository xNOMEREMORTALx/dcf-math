"""Did my census count DISCONNECTED unions as single tori? chi=0 holds for d disjoint tori too."""
from itertools import combinations
from math import gcd
def build(n,a,b):
    F=[tuple(sorted((x%n,(x+a)%n,(x+a+b)%n))) for x in range(n)]+\
      [tuple(sorted((x%n,(x+b)%n,(x+a+b)%n))) for x in range(n)]
    if any(len(set(f))<3 for f in F) or len(set(F))!=2*n: return None
    E={}
    for f in F:
        for e in combinations(f,2): E.setdefault(e,[]).append(f)
    if any(len(v)!=2 for v in E.values()): return None
    V={v for f in F for v in f}
    if len(V)-len(E)+len(F)!=0: return None
    return F,E,V
def components(F,V):
    adj={v:set() for v in V}
    for f in F:
        for u,w in combinations(f,2): adj[u].add(w); adj[w].add(u)
    seen=set(); c=0
    for v in V:
        if v in seen: continue
        c+=1; st=[v]; seen.add(v)
        while st:
            x=st.pop()
            for y in adj[x]:
                if y not in seen: seen.add(y); st.append(y)
    return c
tot=0; disc=0; byn={}
for n in range(3,25):
    cn=0; dn=0
    for a in range(1,n):
        for b in range(a,n):
            r=build(n,a,b)
            if r is None: continue
            F,E,V=r; tot+=1; cn+=1
            k=components(F,V)
            if k>1:
                disc+=1; dn+=1
                if dn<=2: print("  n=%2d (a,b)=(%2d,%2d): %d components, gcd(a,b,n)=%d"%(n,a,b,k,gcd(gcd(a,b),n)))
    byn[n]=(cn,dn)
print("\ntotal passing chi=0 etc: %d ; of these DISCONNECTED: %d"%(tot,disc))
print("\ncorrected census (connected tori only):")
print("n   : "+" ".join("%4d"%n for n in range(7,25)))
print("was : "+" ".join("%4d"%byn[n][0] for n in range(7,25)))
print("now : "+" ".join("%4d"%(byn[n][0]-byn[n][1]) for n in range(7,25)))

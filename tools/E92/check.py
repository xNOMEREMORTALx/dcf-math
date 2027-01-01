exec(open('iso.py').read().split('print("  n')[0])
from itertools import combinations
from math import gcd

print("=== VALIDATION 1: identity. iso(X,X) must succeed ===")
for (n,a,b) in [(12,3,4),(16,1,6),(24,1,10),(12,1,2)]:
    F=T(n,a,b); E=surface(F)
    print("  T(%d;%d,%d) -> itself : %s"%(n,a,b,"FOUND" if iso(F,E,F,E,n) else "*** FAILED ***"))

print("\n=== VALIDATION 2: unit relabelling x->ux must be found ===")
bad=0
for n in (12,16,20,24):
    for u in range(1,n):
        if gcd(u,n)!=1: continue
        for (a,b) in [(1,2),(1,n//2-2),(3,4)]:
            F1=T(n,a,b); F2=T(n,(u*a)%n,(u*b)%n)
            if F1 is None or F2 is None: continue
            E1,E2=surface(F1),surface(F2)
            if E1 is None or E2 is None: continue
            if not iso(F1,E1,F2,E2,n):
                print("  *** MISSED n=%d u=%d (a,b)=(%d,%d)"%(n,u,a,b)); bad+=1
print("  missed isomorphisms:",bad)

print("\n=== VALIDATION 3: connectivity of A6(n) ===")
for n in (16,24,32):
    F=A6(n); adj={v:set() for v in range(n)}
    for f in F:
        for u,v in combinations(f,2): adj[u].add(v); adj[v].add(u)
    seen={0}; st=[0]
    while st:
        x=st.pop()
        for y in adj[x]:
            if y not in seen: seen.add(y); st.append(y)
    print("  A6(%d): %d/%d vertices reached, degrees %s"%(n,len(seen),n,sorted({len(adj[v]) for v in range(n)})))

print("\n=== INDEPENDENT INVARIANTS: A6(n) vs L4309's claimed T(n;1,n/2-2) ===")
def inv(F,n):
    E=set()
    for f in F:
        for e in combinations(f,2): E.add(e)
    adj={v:set() for v in range(n)}
    for u,v in E: adj[u].add(v); adj[v].add(u)
    tri=sum(1 for t in combinations(range(n),3)
            if all(tuple(sorted(e)) in E for e in combinations(t,2)))
    nonface=tri-len(F)
    c4=0
    for u,v in combinations(range(n),2):
        k=len(adj[u]&adj[v]); c4+=k*(k-1)//2
    return len(E),tri,nonface,c4
print("   n   object            |E|  triangles  non-face tri  4-cycles")
for n in (16,24,32):
    h=n//2
    for name,F in [("A6(%d)"%n,A6(n)),("T(%d;1,%d)"%(n,h-2),T(n,1,h-2))]:
        if F is None: continue
        e,t,nf,c=inv(F,n)
        print("  %3d  %-16s %4d %9d %12d %9d"%(n,name,e,t,nf,c))

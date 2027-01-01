exec(open('iso.py').read().split('print("  n')[0])
from math import gcd
from itertools import combinations

def phi_closed(n,x):
    return ((x//2)*(n//2-2) + (x%2)*(n//2-1)) % n

print("=== (c) the closed-form map phi(x) = floor(x/2)*(n/2-2) + (x mod 2)*(n/2-1) ===")
print("   n  n%8  gcd(n/2-2,n)  phi bijective  phi(A6(n)) == T(n;1,n/2-2)")
for n in range(8,201,4):
    g=gcd(n//2-2,n)
    img=[phi_closed(n,x) for x in range(n)]
    bij=len(set(img))==n
    ok=False
    if bij:
        F1=A6(n); F2=T(n,1,n//2-2)
        ok = F2 is not None and {tuple(sorted(phi_closed(n,v) for v in f)) for f in F1}==F2
    if n<=60 or n%8==0:
        print("  %3d  %d  %8d      %-13s %s"%(n,n%8,g,bij,ok))
    if (n%8==0) != ok:
        print("   *** MISMATCH at n=%d"%n); break
else:
    print("\n  -> for EVERY n in 8..200: phi carries A6(n) onto T(n;1,n/2-2) exactly when 8|n.")

print("\n=== the arithmetic reason ===")
print("   gcd(n/2-2, n) = 2  <=>  8 | n ?")
bad=[n for n in range(8,4001,4) if (gcd(n//2-2,n)==2) != (n%8==0)]
print("   counterexamples for n = 8..4000, n = 0 mod 4:", bad if bad else "NONE")
print("   n = 8m   : n/2-2 = 2(2m-1), gcd(2(2m-1), 8m) = 2*gcd(2m-1,4m) = 2*1 = 2   -> bijection")
print("   n = 8m+4 : n/2-2 = 4m,      gcd(4m, 8m+4)    = 4*gcd(m,2m+1)  = 4       -> 4-to-1, fails")

print("\n=== (d) every connected T(n;a,b) has an orientation-preserving n-cycle ===")
def orient_data(F,E):
    def cyc(f,fl):
        a,b,c=f; return [(a,b),(b,c),(c,a)] if not fl else [(a,c),(c,b),(b,a)]
    Fl=list(F); o={Fl[0]:False}; st=[Fl[0]]
    while st:
        f=st.pop()
        for (u,v) in cyc(f,o[f]):
            for g in E[tuple(sorted((u,v)))]:
                if g==f: continue
                want=None
                for fl in (False,True):
                    if (v,u) in cyc(g,fl): want=fl
                if g in o:
                    if o[g]!=want: return None,None
                else: o[g]=want; st.append(g)
    return o,cyc
tot=0; viol=0
for n in range(4,33):
    for a in range(1,n):
        for b in range(a,n):
            F=T(n,a,b)
            if F is None: continue
            E=surface(F)
            if E is None: continue
            adj={v:set() for v in range(n)}
            for f in F:
                for u,v in combinations(f,2): adj[u].add(v); adj[v].add(u)
            seen={0}; st=[0]
            while st:
                x=st.pop()
                for y in adj[x]:
                    if y not in seen: seen.add(y); st.append(y)
            if len(seen)!=n: continue
            o,cyc=orient_data(F,E)
            if o is None: continue
            tot+=1
            sh={v:(v+1)%n for v in range(n)}
            good=True
            for f in F:
                img=tuple(sorted(sh[v] for v in f))
                pc=[(sh[u],sh[v]) for (u,v) in cyc(f,o[f])]
                if not all(e in cyc(img,o[img]) for e in pc): good=False; break
            if not good: viol+=1
print("   connected orientable T(n;a,b), n=4..32 : %d tested, %d where x->x+1 is NOT orientation-preserving"%(tot,viol))

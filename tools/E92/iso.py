"""E92: is A6(n) a Tonnetz? Exact simplicial isomorphism via flag propagation.
A triangulated surface is rigid: an isomorphism is determined by the image of ONE
oriented face, so only 6*|F| candidates need testing."""
from itertools import combinations

def A6(n):
    h=(n+2)//2
    return set([tuple(sorted((x%n,(x+1)%n,(x+2)%n))) for x in range(n)]+
               [tuple(sorted((x%n,(x+2)%n,(x+h)%n))) for x in range(n)])

def T(n,a,b):
    F=set([tuple(sorted((x%n,(x+a)%n,(x+a+b)%n))) for x in range(n)]+
          [tuple(sorted((x%n,(x+b)%n,(x+a+b)%n))) for x in range(n)])
    if any(len(set(f))<3 for f in F) or len(F)!=2*n: return None
    return F

def surface(F):
    """edge->faces; require every edge in exactly 2 faces"""
    E={}
    for f in F:
        for e in combinations(f,2): E.setdefault(e,[]).append(f)
    if any(len(v)!=2 for v in E.values()): return None
    return E

def orientable(F,E):
    def cyc(f,fl):
        a,b,c=f; return [(a,b),(b,c),(c,a)] if not fl else [(a,c),(c,b),(b,a)]
    F=list(F); o={F[0]:False}; st=[F[0]]
    while st:
        f=st.pop()
        for (u,v) in cyc(f,o[f]):
            for g in E[tuple(sorted((u,v)))]:
                if g==f: continue
                want=None
                for fl in (False,True):
                    if (v,u) in cyc(g,fl): want=fl
                if g in o:
                    if o[g]!=want: return False
                else: o[g]=want; st.append(g)
    return True

def iso(F1,E1,F2,E2,n):
    """try to map a fixed face of F1 onto every face of F2 in all 6 ways"""
    f0=next(iter(F1))
    from itertools import permutations
    for g0 in F2:
        for p in permutations(g0):
            phi=dict(zip(f0,p))
            fmap={f0:tuple(p)}
            st=[(f0,tuple(p))]; ok=True
            while st and ok:
                f,g=st.pop()
                for i in range(3):
                    u,v=f[i],f[(i+1)%3]; w=f[(i+2)%3]
                    gu,gv,gw=g[i],g[(i+1)%3],g[(i+2)%3]
                    fs=tuple(sorted(f)); gs=tuple(sorted(g))
                    nb=[x for x in E1[tuple(sorted((u,v)))] if x!=fs]
                    nb2=[x for x in E2[tuple(sorted((gu,gv)))] if x!=gs]
                    if not nb or not nb2: ok=False; break
                    f2=nb[0]; g2=nb2[0]
                    w2=[x for x in f2 if x not in (u,v)][0]
                    gw2=[x for x in g2 if x not in (gu,gv)][0]
                    if w2 in phi:
                        if phi[w2]!=gw2: ok=False; break
                    else: phi[w2]=gw2
                    key=tuple(sorted(f2))
                    if key not in fmap:
                        fmap[key]=True
                        st.append((f2,tuple(phi[x] for x in f2)))
            if ok and len(phi)==n and len(set(phi.values()))==n:
                if all(tuple(sorted(phi[x] for x in f)) in F2 for f in F1):
                    return phi
    return None

print("  n  n%8  A6 is a surface  orientable   isomorphic to T(n;a,b)?")
for n in range(8,49,2):
    F1=A6(n)
    if len(F1)!=2*n: print("%3d  %d   degenerate"%(n,n%8)); continue
    E1=surface(F1)
    if E1 is None: print("%3d  %d   not a surface"%(n,n%8)); continue
    orb=orientable(F1,E1)
    hit=None
    if orb:
        for a in range(1,n):
            for b in range(a,n):
                F2=T(n,a,b)
                if F2 is None: continue
                E2=surface(F2)
                if E2 is None: continue
                if not orientable(F2,E2): continue
                if iso(F1,E1,F2,E2,n): hit=(a,b); break
            if hit: break
    print("%3d  %d   %-16s %-12s %s"%(n,n%8,"yes",orb,
          ("YES  T(%d;%d,%d)"%(n,hit[0],hit[1])) if hit else ("no" if orb else "-- (non-orientable)")))

exec(open('iso.py').read().split('print("  n')[0])
from itertools import combinations, permutations

def all_auts(F,E,n):
    """every automorphism, by flag propagation (complete for a connected surface)"""
    f0=next(iter(F)); out=[]
    for g0 in F:
        for p in permutations(g0):
            phi=iso_from(F,E,F,E,n,f0,p)
            if phi: out.append(phi)
    return out

def iso_from(F1,E1,F2,E2,n,f0,p):
    phi=dict(zip(f0,p)); fmap={f0:True}; st=[(f0,tuple(p))]
    while st:
        f,g=st.pop()
        for i in range(3):
            u,v,w=f[i],f[(i+1)%3],f[(i+2)%3]
            gu,gv=g[i],g[(i+1)%3]
            fs=tuple(sorted(f)); gs=tuple(sorted(g))
            nb=[x for x in E1[tuple(sorted((u,v)))] if x!=fs]
            nb2=[x for x in E2[tuple(sorted((gu,gv)))] if x!=gs]
            if not nb or not nb2: return None
            f2,g2=nb[0],nb2[0]
            w2=[x for x in f2 if x not in (u,v)][0]
            gw2=[x for x in g2 if x not in (gu,gv)][0]
            if w2 in phi:
                if phi[w2]!=gw2: return None
            else: phi[w2]=gw2
            if f2 not in fmap:
                fmap[f2]=True; st.append((f2,tuple(phi[x] for x in f2)))
    if len(phi)!=n or len(set(phi.values()))!=n: return None
    if not all(tuple(sorted(phi[x] for x in f)) in F2 for f in F1): return None
    return phi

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

def preserves(phi,F,o,cyc):
    for f in F:
        img=tuple(sorted(phi[v] for v in f))
        pc=[(phi[u],phi[v]) for (u,v) in cyc(f,o[f])]
        if not all(e in cyc(img,o[img]) for e in pc): return False
    return True

print("=== (a) the explicit isomorphism A6(n) -> T(n;1,n/2-2) for 8|n ===")
for n in (8,16,24,32,40):
    F1=A6(n); E1=surface(F1); F2=T(n,1,n//2-2); E2=surface(F2)
    phi=iso(F1,E1,F2,E2,n)
    img=[phi[x] for x in range(n)]
    print("  n=%2d  phi = %s"%(n,img))
    d=[(img[(x+1)%n]-img[x])%n for x in range(n)]
    print("        consecutive differences: %s"%d)

print("\n=== (b) the lattice criterion: a simply transitive orientation-preserving subgroup? ===")
print("    (by the lattice theorem every connected Tonnetz has one: its translations)")
print("   n  n%8  |Aut|  orient-pres  simply-transitive o-p subgroup   is a Tonnetz")
for n in (8,12,16,20,24,28,32,36):
    F=A6(n); E=surface(F)
    o,cyc=orient_data(F,E)
    if o is None:
        print("  %3d  %d   -- non-orientable"%(n,n%8)); continue
    A=all_auts(F,E,n)
    OP=[p for p in A if preserves(p,F,o,cyc)]
    # simply transitive: a subgroup of order n, no non-identity fixed point, transitive on vertices
    free=[p for p in OP if all(p[v]!=v for v in range(n))]
    st_exists=False
    for p in free:
        orb={0}; x=0
        for _ in range(n):
            x=p[x]; orb.add(x)
        if len(orb)==n: st_exists=True; break
    ton = iso(F,E,T(n,1,n//2-2),surface(T(n,1,n//2-2)),n) is not None if T(n,1,n//2-2) else False
    if not ton:
        ton=any(T(n,a,b) and surface(T(n,a,b)) and iso(F,E,T(n,a,b),surface(T(n,a,b)),n)
               for a in range(1,n) for b in range(a,n))
    print("  %3d  %d  %5d %12d  %-32s %s"%(n,n%8,len(A),len(OP),st_exists,ton))

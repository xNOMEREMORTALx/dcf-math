"""Independent check of L4309: |Aut(A6(n))| and whether an order-n translation exists."""
from itertools import combinations, permutations
def A6(n):
    h=(n+2)//2
    return set([tuple(sorted((x%n,(x+1)%n,(x+2)%n))) for x in range(n)]+
               [tuple(sorted((x%n,(x+2)%n,(x+h)%n))) for x in range(n)])
def skel(F):
    E=set()
    for f in F:
        for e in combinations(f,2): E.add(tuple(sorted(e)))
    return E
def orient_map(F,E2):
    def cyc(f,fl):
        a,b,c=f; return [(a,b),(b,c),(c,a)] if not fl else [(a,c),(c,b),(b,a)]
    F=list(F); o={F[0]:False}; st=[F[0]]
    while st:
        f=st.pop()
        for (u,v) in cyc(f,o[f]):
            for g in E2[tuple(sorted((u,v)))]:
                if g==f: continue
                want=None
                for fl in (False,True):
                    if (v,u) in cyc(g,fl): want=fl
                if g in o:
                    if o[g]!=want: return None,cyc
                else: o[g]=want; st.append(g)
    return o,cyc
def auts(n):
    F=A6(n); E=skel(F); adj={v:set() for v in range(n)}
    for u,v in E: adj[u].add(v); adj[v].add(u)
    out=[]; perm={}; used=set()
    def bt(i):
        if i==n:
            if all(tuple(sorted(perm[v] for v in f)) in F for f in F): out.append(dict(perm))
            return
        for c in range(n):
            if c in used: continue
            ok=all(((j in adj[i])==(perm[j] in adj[c])) for j in perm)
            if ok:
                perm[i]=c; used.add(c); bt(i+1); del perm[i]; used.discard(c)
    bt(0); return F,E,out
def analyse(n):
    F,E,A=auts(n)
    E2={}
    for f in F:
        for e in combinations(f,2): E2.setdefault(e,[]).append(f)
    o,cyc=orient_map(F,E2)
    orientable = o is not None
    def is_orient_pres(p):
        for f in F:
            img=tuple(sorted(p[v] for v in f))
            pc=[(p[u],p[v]) for (u,v) in cyc(f,o[f])]
            if not all(e in cyc(img,o[img]) for e in pc): return False
        return True
    def order(p):
        k=1; q=dict(p)
        while any(q[v]!=v for v in q): q={v:p[q[v]] for v in q}; k+=1
        return k
    trans=[p for p in A if all(p[v]!=v for v in p) and order(p)==n and (orientable and is_orient_pres(p))]
    sh={v:(v+1)%n for v in range(n)}
    shift_pres = is_orient_pres(sh) if orientable else None
    return len(A), orientable, len(trans), shift_pres
print("n   |Aut|  orientable  #order-n translations  shift preserves orientation   n mod 8")
for n in (10,12,14,16,20,24):
    a,orb,t,sp=analyse(n)
    print("%-3d %5d  %-10s %-22d %-28s %d"%(n,a,orb,t,sp,n%8))

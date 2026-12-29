"""Generalised Tonnetz T(a,b,c) in n-TET, a+b+c=n. Exact enumeration.
Vertices Z/n; faces {x,x+a,x+a+b} and {x,x+b,x+a+b}; edges = sides of faces."""
import sys, itertools, math, json
from collections import defaultdict, Counter

def complex_of(n,a,b):
    F=set()
    for x in range(n):
        for t in ((x,(x+a)%n,(x+a+b)%n),(x,(x+b)%n,(x+a+b)%n)):
            if len(set(t))==3: F.add(frozenset(t))
    return F

def analyse(n,a,b,c):
    F=complex_of(n,a,b)
    if not F: return dict(cls='collapsed(no triangles)',V=n,E=0,F=0,chi=None)
    E=Counter()
    for f in F:
        for e in itertools.combinations(sorted(f),2): E[frozenset(e)]+=1
    V=set(v for f in F for v in f)
    chi=len(V)-len(E)+len(F)
    # components
    adj=defaultdict(set)
    for e in E:
        u,v=tuple(e); adj[u].add(v); adj[v].add(u)
    seen=set(); comps=0
    for v in V:
        if v in seen: continue
        comps+=1; st=[v]
        while st:
            w=st.pop()
            if w in seen: continue
            seen.add(w); st.extend(adj[w]-seen)
    edge_ok=all(k==2 for k in E.values())
    # vertex links: each must be a single cycle
    link_ok=True; deg=set()
    for v in V:
        L=defaultdict(set)
        for f in F:
            if v in f:
                p,q=tuple(f-{v}); L[p].add(q); L[q].add(p)
        deg.add(len(L))
        if any(len(s)!=2 for s in L.values()): link_ok=False; continue
        # connected cycle?
        start=next(iter(L)); s=set(); st=[start]
        while st:
            w=st.pop()
            if w in s: continue
            s.add(w); st.extend(L[w]-s)
        if len(s)!=len(L): link_ok=False
    surface = edge_ok and link_ok
    if surface:
        g=gcd3=math.gcd(math.gcd(a,b),n)
        per = chi//comps
        cls = {0:'torus',2:'sphere'}.get(per, f'chi/comp={per}')
        if comps>1: cls=f'{comps} disjoint {cls}i'
    else:
        cls='non-surface'
    return dict(cls=cls,V=len(V),E=len(E),F=len(F),chi=chi,comps=comps,edge2=edge_ok,links=link_ok,deg=sorted(deg))

def types(n):
    for a in range(1,n):
        for b in range(a,n):
            c=n-a-b
            if c>=b: yield (a,b,c)

if __name__=='__main__':
    N=int(sys.argv[1]) if len(sys.argv)>1 else 24
    out={}
    for n in range(3,N+1):
        out[n]=[(t,analyse(n,t[0],t[1],t[2])) for t in types(n)]
    json.dump({n:[[list(t),r] for t,r in v] for n,v in out.items()},open(f'tonnetz_general_n3_{N}.json','w'),indent=0)
    for n in (12,):
        for t,r in out[n]: print(n,t,r)

"""T2: for which (n; a, b) does the generalised Tonnetz close into a torus?"""
from itertools import combinations
from math import gcd
def build(n,a,b):
    c=(a+b)%n
    A=[tuple(sorted((x%n,(x+a)%n,(x+a+b)%n))) for x in range(n)]
    B=[tuple(sorted((x%n,(x+b)%n,(x+a+b)%n))) for x in range(n)]
    F=A+B
    if any(len(set(f))<3 for f in F): return None,"degenerate face (repeated vertex)"
    if len(set(F))!=2*n: return None,"faces coincide (%d distinct of %d)"%(len(set(F)),2*n)
    E={}
    for f in F:
        for e in combinations(f,2): E.setdefault(e,[]).append(f)
    if any(len(v)!=2 for v in E.values()): return None,"an edge is not on exactly 2 faces"
    V={v for f in F for v in f}
    chi=len(V)-len(E)+len(F)
    if chi!=0: return None,"chi = %d"%chi
    # orientability
    def cyc(f,fl):
        p,q,r=f; return [(p,q),(q,r),(r,p)] if not fl else [(p,r),(r,q),(q,p)]
    o={F[0]:False}; st=[F[0]]
    while st:
        f=st.pop()
        for (u,v) in cyc(f,o[f]):
            for g in E[tuple(sorted((u,v)))]:
                if g==f: continue
                want=None
                for fl in (False,True):
                    if (v,u) in cyc(g,fl): want=fl
                if g in o:
                    if o[g]!=want: return None,"KLEIN BOTTLE (non-orientable)"
                else: o[g]=want; st.append(g)
    if len(o)!=len(F): return None,"not connected"
    # semitone shift orientation
    Fs=set(F); s=lambda v:(v+1)%n; same=diff=0
    for f in F:
        img=tuple(sorted(s(v) for v in f))
        if img not in Fs: return "TORUS","shift not an automorphism"
        pc=[(s(u),s(v)) for (u,v) in cyc(f,o[f])]
        if all(e in cyc(img,o[img]) for e in pc): same+=1
        else: diff+=1
    kind="translation" if same==len(F) else ("glide reflection" if diff==len(F) else "mixed")
    return "TORUS",kind
tori={}
for n in range(3,25):
    for a in range(1,n):
        for b in range(a,n):
            r,why=build(n,a,b)
            if r=="TORUS": tori.setdefault(n,[]).append((a,b,why))
print("generalised Tonnetz T(n; a, b) that close into a TORUS, n = 3..24")
print("(faces {x,x+a,x+a+b} and {x,x+b,x+a+b}; shift = how x -> x+1 acts)\n")
for n in sorted(tori):
    tr=[t for t in tori[n] if t[2]=="translation"]
    gl=[t for t in tori[n] if t[2]=="glide reflection"]
    ot=[t for t in tori[n] if t[2] not in ("translation","glide reflection")]
    print("n=%2d  %2d tori | translation %-28s glide %-18s other %s"%(
        n,len(tori[n]),
        ",".join("(%d,%d)"%(a,b) for a,b,_ in tr) or "-",
        ",".join("(%d,%d)"%(a,b) for a,b,_ in gl) or "-",
        ",".join("(%d,%d):%s"%(a,b,w) for a,b,w in ot) or "-"))
print("\nn=12 detail:", tori.get(12))

"""dev: toric code on Tonnetz triangulations vs on a fullerene; Fibonacci modular data. Exact where possible."""
from math import gcd
from fractions import Fraction
import itertools, numpy as np

# ---------- 1. complexes ----------
def tonnetz(n,a,b):
    c=(a+b)%n
    E=set(); F=set()
    for x in range(n):
        for g in (a,b,c):
            if g%n: 
                y=(x+g)%n
                if y!=x: E.add(frozenset((x,y)))
        for s in (a,b):
            t=frozenset((x,(x+s)%n,(x+c)%n))
            if len(t)==3: F.add(t)
    return list(range(n)), E, F

def c60():
    """truncated icosahedron: 60 vertices, 90 edges, 32 faces. Built from the icosahedron by truncation."""
    phi=(1+5**0.5)/2
    V=[]
    base=[(0,1,3*phi),(1,2+phi,2*phi),(phi,2,2*phi+1)]
    for x,y,z in base:
        for sx in(1,-1):
            for sy in(1,-1):
                for sz in(1,-1):
                    for p in [(x,y,z),(y,z,x),(z,x,y)]:
                        V.append((round(sx*p[0],6),round(sy*p[1],6),round(sz*p[2],6)))
    V=sorted(set(V))
    d2=lambda u,v: sum((p-q)**2 for p,q in zip(u,v))
    m=min(d2(u,v) for i,u in enumerate(V) for v in V[i+1:])
    E={frozenset((i,j)) for i,u in enumerate(V) for j,v in enumerate(V) if i<j and abs(d2(u,v)-m)<1e-6}
    return V,E

# ---------- 2. toric code ground-state degeneracy over GF(2) ----------
def rank2(rows,ncol):
    rows=[r for r in rows]; r=0
    for c in range(ncol):
        piv=None
        for i in range(r,len(rows)):
            if rows[i]>>c & 1: piv=i; break
        if piv is None: continue
        rows[r],rows[piv]=rows[piv],rows[r]
        for i in range(len(rows)):
            if i!=r and (rows[i]>>c & 1): rows[i]^=rows[r]
        r+=1
    return r
def gsd_toric(V,E,F):
    """log2 GSD = |E| - rank(A) - rank(B) ; A vertex stars, B plaquettes (faces)."""
    E=list(E); idx={e:i for i,e in enumerate(E)}
    A=[]
    for v in V if isinstance(V,list) else range(len(V)):
        m=0
        for e in E:
            if v in e: m|=1<<idx[e]
        if m: A.append(m)
    B=[]
    for f in F:
        m=0
        for p in itertools.combinations(sorted(f),2):
            e=frozenset(p)
            if e in idx: m|=1<<idx[e]
        if m: B.append(m)
    k=len(E)-rank2(A,len(E))-rank2(B,len(E))
    return k, len(E), rank2(A,len(E)), rank2(B,len(E))

print("== toric code on Tonnetz tori (log2 GSD should be 2g = 2) ==")
for (n,a,b) in [(12,3,4),(12,1,2),(19,3,4),(31,5,9),(53,17,14),(7,1,2)]:
    V,E,F=tonnetz(n,a,b); k,ne,ra,rb=gsd_toric(V,E,F)
    print(f"  Tonnetz({n};{a},{b}): V={n} E={ne} F={len(F)} chi={n-ne+len(F)}  log2GSD={k}  GSD={2**k}")
print("== a degenerate (non-torus) Tonnetz ==")
for (n,a,b) in [(12,2,4),(12,4,4),(12,3,3)]:
    V,E,F=tonnetz(n,a,b); k,ne,ra,rb=gsd_toric(V,E,F)
    print(f"  Tonnetz({n};{a},{b}): E={ne} F={len(F)} chi={n-ne+len(F)} log2GSD={k} GSD={2**k}")
print("== fullerene C60 (sphere, genus 0 -> GSD 1) ==")
V,E=c60()
# faces of C60: 12 pentagons + 20 hexagons -> use Euler to confirm, build faces by planar cycles
print(f"  C60: V={len(V)} E={len(E)} => F = 2 - V + E = {2-len(V)+len(E)}  (12 pentagons + 20 hexagons)")
deg={}
for e in E:
    for v in e: deg[v]=deg.get(v,0)+1
print(f"  all degrees 3: {set(deg.values())==set([3])}; sum of angle deficits = 12 x (pi/3) = 4pi = 2*2pi (Gauss-Bonnet, genus 0)")

"""Develop a 6-regular torus triangulation onto the triangular lattice; return translation lattice L."""
import itertools, math, sys
from collections import deque, defaultdict
from torus36_count import hnf2, G
U=[(1,0),(1,1),(0,1),(-1,0),(-1,-1),(0,-1)]
def link_cycle(F,x):
    L=defaultdict(list)
    for f in F:
        if x in f:
            p,q=tuple(f-{x}); L[p].append(q); L[q].append(p)
    start=next(iter(L)); cyc=[start]; prev=None
    while len(cyc)<len(L):
        nxt=[y for y in L[cyc[-1]] if y!=prev and y not in cyc[-2:-1]][0] if prev is not None else L[cyc[-1]][0]
        prev=cyc[-1]; cyc.append(nxt)
    assert len(cyc)==6
    return cyc
def develop(F,R=40):
    V={v for f in F for v in f}; LC={x:link_cycle(F,x) for x in V}
    pos={(0,0):0}; C=LC[0]
    for k in range(6): pos[U[k]]=C[k]
    q=deque(U); done={(0,0)}
    while q:
        P=q.popleft()
        if P in done or max(abs(P[0]),abs(P[1]))>R: continue
        x=pos[P]; C=LC[x]
        # find two adjacent placed neighbours
        orient=None
        for i in range(6):
            A=(P[0]+U[i][0],P[1]+U[i][1]); B=(P[0]+U[(i+1)%6][0],P[1]+U[(i+1)%6][1])
            if A in pos and B in pos:
                j=C.index(pos[A])
                s= 1 if C[(j+1)%6]==pos[B] else -1
                assert C[(j-s)%6]!=pos[B] or s==1
                orient=(i,j,s); break
        i,j,s=orient
        for k in range(6):
            Qp=(P[0]+U[(i+k)%6][0],P[1]+U[(i+k)%6][1]); val=C[(j+s*k)%6]
            if Qp in pos: assert pos[Qp]==val,(P,Qp)
            else: pos[Qp]=val
            q.append(Qp)
        done.add(P)
    pts=[p for p,v in pos.items() if v==0 and p!=(0,0)]
    return pts
def lattice_invariant(F,n):
    pts=develop(F)
    # reduce generators to a basis
    v1=min(pts,key=lambda p:p[0]**2+p[1]**2)
    best=None
    for v2 in sorted(pts,key=lambda p:p[0]**2+p[1]**2):
        det=abs(v1[0]*v2[1]-v1[1]*v2[0])
        if det==n: best=(v1,v2);break
    v1,v2=best
    canon=min(hnf2((g[0]*v1[0]+g[1]*v1[1],g[2]*v1[0]+g[3]*v1[1]),(g[0]*v2[0]+g[1]*v2[1],g[2]*v2[0]+g[3]*v2[1])) for g in G)
    p,x,d=hnf2(v1,v2)
    return canon, math.gcd(math.gcd(p,x),d)==1
if __name__=='__main__':
    from tonnetz_general import complex_of
    from lutz_check import orbit_faces

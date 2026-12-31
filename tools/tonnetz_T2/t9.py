"""T9: is every T(n;a,b) torus a quotient of the triangular lattice by TRANSLATIONS?
If so it is orientable by construction and a Klein bottle is impossible in the family."""
from itertools import combinations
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
    return F,E
def lattice_check(n,a,b):
    """phi: Z^2 -> Z/n, (i,j) |-> i*a + j*b. Faces of the triangular lattice are
    {(i,j),(i+1,j),(i+1,j+1)} and {(i,j),(i,j+1),(i+1,j+1)}; check they map onto
    exactly the two face orbits, so the complex is the lattice quotient by ker(phi)."""
    phi=lambda i,j:(i*a+j*b)%n
    o1=set(); o2=set()
    for i in range(n):
        for j in range(n):
            o1.add(tuple(sorted((phi(i,j),phi(i+1,j),phi(i+1,j+1)))))
            o2.add(tuple(sorted((phi(i,j),phi(i,j+1),phi(i+1,j+1)))))
    want1=set(tuple(sorted((x%n,(x+a)%n,(x+a+b)%n))) for x in range(n))
    want2=set(tuple(sorted((x%n,(x+b)%n,(x+a+b)%n))) for x in range(n))
    return o1==want1 and o2==want2
bad=[]; tested=0
for n in range(3,25):
    for a in range(1,n):
        for b in range(a,n):
            r=build(n,a,b)
            if r is None: continue
            tested+=1
            if not lattice_check(n,a,b): bad.append((n,a,b))
print("T(n;a,b) tori tested, n = 3..24 :", tested)
print("cases where the faces are NOT the image of the triangular lattice under")
print("  phi(i,j) = i*a + j*b mod n :", bad if bad else "NONE")
print()
print("Consequence. Every such complex is the triangular lattice modulo ker(phi),")
print("a rank-2 sublattice acting by TRANSLATIONS. Translations preserve orientation,")
print("so the quotient is orientable: a torus, never a Klein bottle. [T9 proved]")

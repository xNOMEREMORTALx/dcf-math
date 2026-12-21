# DCF development (not graded): SU(3) irreducible representations (quark model) live on the A2 triangular lattice, the same lattice as the Tonnetz.
# Gelfand-Tsetlin patterns for sl3: dimension and number of distinct weights of the irrep (p,q).
import itertools
def gt(p,q):
    top=(p+q,q,0); states=[]
    for m12 in range(top[1],top[0]+1):
        for m22 in range(top[2],top[1]+1):
            for m11 in range(m22,m12+1):
                states.append((m11, m12+m22))
    return states
H=lambda n:3*n*(n-1)+1; T=lambda n:n*(n+1)//2
print(" (p,q)   dim  formula  distinct weights")
for p,q in [(0,0),(1,0),(0,1),(2,0),(1,1),(3,0),(2,1),(2,2),(3,3),(4,4),(5,5),(4,0),(6,0)]:
    S=gt(p,q); dim=len(S); f=(p+1)*(q+1)*(p+q+2)//2; w=len(set(S))
    tag=""
    if p==q: tag=f"= H_{p+1} = {H(p+1)}" 
    if q==0: tag=f"= T_{p+1} = {T(p+1)}"
    print(f" ({p},{q})  {dim:4d}  {f:5d}   {w:4d} {tag}")
ok=all(len(set(gt(n,n)))==H(n+1) for n in range(0,12)) and all(len(set(gt(n,0)))==T(n+1) for n in range(0,12))
print("distinct weights of (n,n) = H_{n+1} and of (n,0) = T_{n+1} for n<=11:",ok)
print("Quark model: 3 (quarks) is a triangle of 3 weights, 8 (mesons/baryon octet) a hexagon with centre: 7 weights, 10 (decuplet) a triangle of 10 weights = T_4.")
print("Tonnetz planar balls of radius 0..6 hold H_1..H_7 = 1,7,19,37,61,91,127 points: the same numbers, because both are hexagonal regions of the same triangular lattice.")

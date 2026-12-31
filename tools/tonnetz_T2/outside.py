from itertools import combinations
n=12
def skel(F):
    E=set()
    for f in F:
        for e in combinations(f,2): E.add(tuple(sorted(e)))
    return E
def classes(E): 
    from collections import Counter
    return tuple(sorted(Counter(min((a-b)%n,(b-a)%n) for a,b in E).items()))
def T(a,b):
    return [tuple(sorted((x,(x+a)%n,(x+a+b)%n))) for x in range(n)]+\
           [tuple(sorted((x,(x+b)%n,(x+a+b)%n))) for x in range(n)]
L=[tuple(sorted((x,(x+1)%n,(x+2)%n))) for x in range(n)]+\
  [tuple(sorted((x,(x+2)%n,(x+7)%n))) for x in range(n)]
Lc=classes(skel(L))
print("Lutz A6(12) edge interval classes:",Lc)
valid=[(1,2),(1,3),(1,4),(1,7),(1,8),(1,9),(2,3),(2,7),(2,9),(3,4),(3,5),(3,7),(3,8),(3,10),(3,11),
       (4,5),(4,7),(4,9),(4,11),(5,8),(5,9),(5,10),(5,11),(7,8),(7,9),(8,9),(8,11),(9,10),(9,11),(10,11)]
match=[]
seen=set()
for a,b in valid:
    c=classes(skel(T(a,b))); seen.add(c)
    if c==Lc: match.append((a,b))
print("T(12;a,b) tori whose edge classes match Lutz:", match or "NONE")
print("\ndistinct edge-class signatures among the 30 T(12;a,b) tori:")
for c in sorted(seen): print("   ",c)
# non-face graph triangles for each
def nonface(F):
    E=skel(F); a={v:set() for v in range(n)}
    for u,v in E: a[u].add(v); a[v].add(u)
    tr=[t for t in combinations(range(n),3) if t[1] in a[t[0]] and t[2] in a[t[0]] and t[2] in a[t[1]]]
    return len(tr)-len(set(F))
print("\nnon-face graph triangles:")
print("   Lutz A6(12): %d"%nonface(L))
from collections import Counter
print("   T(12;a,b) over the 30 tori: %s"%dict(Counter(nonface(T(a,b)) for a,b in valid)))

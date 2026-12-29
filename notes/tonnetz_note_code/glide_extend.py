import math, sys
from torus36_count import G, hnf2, minnorm_ok
from cyclic_census import analyse
res=[]
for n in range(7,int(sys.argv[1])+1):
    seen={}; 
    for d in range(1,n+1):
        if n%d: continue
        p=n//d
        for x in range(p):
            if math.gcd(math.gcd(p,x),d)==1: continue
            if not minnorm_ok(p,x,d): continue
            v1,v2=(p,0),(x,d)
            c=min(hnf2((g[0]*v1[0]+g[1]*v1[1],g[2]*v1[0]+g[3]*v1[1]),(g[0]*v2[0]+g[1]*v2[1],g[2]*v2[0]+g[3]*v2[1])) for g in G)
            seen.setdefault(c,(p,x,d))
    kinds=[(analyse(*v),c) for c,v in seen.items()]
    gl=[c for k,c in kinds if k=='glide']; ro=[c for k,c in kinds if k=='rotation']
    if gl or ro or n%8==4: print(n,n%8,'glide',len(gl),gl,'rot',len(ro),flush=True)

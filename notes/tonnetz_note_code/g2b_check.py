import math, itertools
from torus36_count import G, hnf2, Q
def cyc_classes(k, minnorm):
    S=set()
    if k==1: return 1 if minnorm<=1 else 0   # L=Z^2 has norm-1 vectors
    for d in range(1,k+1):
        if k%d: continue
        p=k//d
        for x in range(p):
            if math.gcd(math.gcd(p,x),d)!=1: continue
            ok=all(Q(a*p+b*x,b*d)>=minnorm for a in range(-6,7) for b in range(-6,7) if (a,b)!=(0,0))
            if not ok: continue
            v1,v2=(p,0),(x,d)
            S.add(min(hnf2((g[0]*v1[0]+g[1]*v1[1],g[2]*v1[0]+g[3]*v1[1]),(g[0]*v2[0]+g[1]*v2[1],g[2]*v2[0]+g[3]*v2[1])) for g in G))
    return len(S)
rows={int(l.split()[0]):list(map(int,l.split())) for l in open('cyclic_census_100.txt')}
bad=[]
for n in range(7,101):
    pred_noncyc=0
    for e in range(2,int(n**0.5)+1):
        if n%(e*e): continue
        k=n//(e*e); need=math.ceil(7/(e*e))  # L=eL': norm(L)=e^2 norm(L') >= 7
        pred_noncyc+=cyc_classes(k,need)
    actual_noncyc=rows[n][1]-rows[n][2]
    if pred_noncyc!=actual_noncyc: bad.append((n,pred_noncyc,actual_noncyc))
print('n<=100 mismatches in non-cyclic decomposition:',bad)

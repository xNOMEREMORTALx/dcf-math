# DCF development (not graded): C60 vibrational structure from a simple Ih-symmetric force-constant model.
# Gary NOMEREMORTAL Mason. Checks the symmetry-forced degeneracy pattern (174 modes, 46 distinct), not the absolute frequencies.
import numpy as np, itertools, math
phi=(1+5**.5)/2
def cyc(t): return [t,(t[2],t[0],t[1]),(t[1],t[2],t[0])]
V=set()
for base in [(0,1,3*phi),(1,2+phi,2*phi),(phi,2,2*phi+1)]:
    for c in cyc(base):
        for s in itertools.product((1,-1),repeat=3):
            V.add(tuple(round(c[i]*s[i],9) for i in range(3)))
P=np.array(sorted(V)); print("vertices",len(P))
D=np.linalg.norm(P[:,None]-P[None],axis=2)
vals=np.unique(np.round(D[np.triu_indices(60,1)],6)); 
edge=vals[0]; print("edge length",edge,"; shell counts:",[int((np.abs(D-v)<1e-5).sum()//2) for v in vals[:5]])
E=int((np.abs(D-edge)<1e-5).sum()//2); F=2-60+E; p5=6*F-2*E; print("V,E,F",60,E,F,"; p5+p6=F and 5p5+6p6=2E give p5 =",p5,", p6 =",F-p5)
def hessian(ks):
    H=np.zeros((180,180))
    for s,k in enumerate(ks):
        for i,j in zip(*np.where(np.triu(np.abs(D-vals[s])<1e-5,1))):
            u=(P[j]-P[i])/D[i,j]; B=k*np.outer(u,u)
            H[3*i:3*i+3,3*i:3*i+3]+=B; H[3*j:3*j+3,3*j:3*j+3]+=B
            H[3*i:3*i+3,3*j:3*j+3]-=B; H[3*j:3*j+3,3*i:3*i+3]-=B
    return H
def spectrum(ks,tol=1e-6):
    w=np.sort(np.linalg.eigvalsh(hessian(ks))); zero=int((np.abs(w)<1e-8).sum()); w=w[np.abs(w)>1e-8]
    f=np.sqrt(w); groups=[]; 
    for x in f:
        if groups and abs(x-groups[-1][0])<tol*x: groups[-1][1]+=1
        else: groups.append([x,1])
    from collections import Counter
    return zero,len(f),len(groups),dict(sorted(Counter(g[1] for g in groups).items()))
print("expected from group theory: 6 zero modes, 174 vibrational, 46 distinct, multiplicities {1:3, 3:16, 4:12, 5:15}")
rng=np.random.default_rng(1)
for ks in ([1,0.2,0.05],[1,0.3,0.1,0.02],list(rng.uniform(0.02,1,4)),list(rng.uniform(0.02,1,4))):
    print([round(k,3) for k in ks],spectrum(ks))

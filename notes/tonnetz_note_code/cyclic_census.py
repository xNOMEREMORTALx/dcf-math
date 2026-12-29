"""G4: census of degree-6 torus triangulations with n vertices admitting a cyclic group Z/n acting regularly
(Lutz 'cyclic triangulations', genus 1), split into translation-cyclic (= generalised Tonnetze) and
glide/other-cyclic. Lattice model A2/L."""
import math, sys, itertools
from torus36_count import G, hnf2, minnorm_ok, Q
def classes(n):
    out={}
    for d in range(1,n+1):
        if n%d: continue
        p=n//d
        for x in range(p):
            if not minnorm_ok(p,x,d): continue
            v1,v2=(p,0),(x,d)
            c=min(hnf2((g[0]*v1[0]+g[1]*v1[1],g[2]*v1[0]+g[3]*v1[1]),(g[0]*v2[0]+g[1]*v2[1],g[2]*v2[0]+g[3]*v2[1])) for g in G)
            out.setdefault(c,(p,x,d))
    return out
def red(v,p,x,d):
    i,j=v; j0=j%d; k=(j-j0)//d; return ((i-k*x)%p, j0)
def inL(v,p,x,d): return red(v,p,x,d)==(0,0)
def det(g): return g[0]*g[3]-g[1]*g[2]
def analyse(p,x,d):
    n=p*d
    cyc_tr = math.gcd(math.gcd(p,x),d)==1
    if cyc_tr: return 'translation'
    stab=[g for g in G if g!=(1,0,0,1) and all(inL((g[0]*a+g[1]*b,g[2]*a+g[3]*b),p,x,d) for a,b in ((p,0),(x,d)))]
    verts=[(i,j) for i in range(p) for j in range(d)]
    for g in stab:
        for t in verts:
            f=lambda v:red((g[0]*v[0]+g[1]*v[1]+t[0],g[2]*v[0]+g[3]*v[1]+t[1]),p,x,d)
            v=(0,0); seen={v}
            for _ in range(n-1):
                v=f(v)
                if v in seen: break
                seen.add(v)
            if len(seen)==n and f(v)==(0,0):
                # check g^n = id on two more vertices
                ok=True
                for w0 in ((1,0),(0,1)):
                    w=red(w0,p,x,d)
                    for _ in range(n): w=f(w)
                    if w!=red(w0,p,x,d): ok=False
                if ok: return 'glide' if det(g)==-1 else 'rotation'
    return 'none'
if __name__=='__main__':
    N=int(sys.argv[1])
    for n in range(7,N+1):
        c=classes(n); kinds=[analyse(*v) for v in c.values()]
        tr=kinds.count('translation'); gl=kinds.count('glide'); ro=kinds.count('rotation'); no=kinds.count('none')
        print(n,len(c),tr,gl,ro,no,flush=True)

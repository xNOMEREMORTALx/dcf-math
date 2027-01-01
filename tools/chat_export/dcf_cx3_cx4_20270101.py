import numpy as np, itertools, collections, sympy, sys
sys.set_int_max_str_digits(0)
# CX4: all linear 11x11 magic squares
n=11; I,J=np.meshgrid(range(n),range(n),indexing='ij')
orbs=[];seen=set()
for i in range(n):
  for j in range(n):
    o=frozenset((a,b) for x,y in((i,j),(j,i)) for a in(x,n-1-x) for b in(y,n-1-y))
    if o not in seen: seen.add(o);orbs.append((np.array([p[0] for p in o]),np.array([p[1] for p in o])))
big=[o for o in orbs if len(o[0])==8]
C=collections.Counter(); tot=0; assoc=0; Ca=collections.Counter()
for a,b,d,e in itertools.product(range(1,11),repeat=4):
  if (a*e-b*d)%n==0: continue
  for c in range(n):
    H=(a*I+b*J+c)%n
    for f in range(n):
      A=n*H+(d*I+e*J+f)%n+1
      if not(np.all(A.sum(0)==671) and np.all(A.sum(1)==671) and np.trace(A)==671 and np.trace(A[:,::-1])==671): continue
      R=(A-1)%9+1; k=sum(int(R[o].sum()==47) for o in big); tot+=1; C[k]+=1
      if np.all(A+A[::-1,::-1]==122): assoc+=1; Ca[k]+=1
print('CX4 linear magic squares',tot,'47-orbit counts',sorted(C.items()),'associative',assoc,sorted(Ca.items()))
# CX3: coset criterion
def block(m):
  T=int(sympy.n_order(10,m)); return T,str(10**T//m).zfill(T)
agree=dis=0; midy=other=0; ex=[]
for m in range(3,3001):
  if m%2==0 or m%5==0: continue
  T,p=block(m)
  for w in sympy.divisors(T)[:-1]:
    if w==1: continue
    const=len({sum(int(p[i+j]) for i in range(0,T,w)) for j in range(w)})==1
    S=[sum(pow(10,j+k*w,m) for k in range(T//w)) for j in range(w)]
    crit=len(set(S))==1
    agree+=const==crit; dis+=const!=crit
    if const: 
      if T%(2*w)==0 and pow(10,T//2,m)==m-1: midy+=1
      else:
        other+=1
        if len(ex)<8: ex.append((m,T,w,sympy.factorint(m)))
print('CX3 criterion agrees',agree,'disagrees',dis,'| constant grids: Midy',midy,'other',other,ex)

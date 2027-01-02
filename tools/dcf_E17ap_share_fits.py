# E17ap: compare functional forms for the vanishing share among n | (q^c-1)/(q+1) vs n.
# Data: note 30 bins (n=500..4999, 500 per bin; mid-points) and graded rounds L4325 (mid 6000) and L4369 (mid 8000).
import numpy as np
from scipy.optimize import curve_fit
d=[(750,6189,2640),(1250,6541,2492),(1750,6501,2407),(2250,6891,2331),(2750,6790,2339),(3250,7068,2421),(3750,6939,2163),(4250,7248,2287),(4750,7074,2194),(6000,28676,8472),(8000,29461,8424)]
n=np.array([x[0] for x in d],float); N=np.array([x[1] for x in d],float); Z=np.array([x[2] for x in d],float); s=Z/N; sd=np.sqrt(s*(1-s)/N)
models={'a+b/ln n':(lambda x,a,b:a+b/np.log(x),(0,3)),'A/ln n':(lambda x,A:A/np.log(x),(2.6,)),'A n^-k':(lambda x,A,k:A*x**(-k),(1,0.1)),
 'A/(ln n - c)':(lambda x,A,c:A/(np.log(x)-c),(2,0)),'a+b/sqrt(ln n)':(lambda x,a,b:a+b/np.sqrt(np.log(x)),(0,1)),'A/ln(n)^k':(lambda x,A,k:A/np.log(x)**k,(2.6,1))}
for name,(f,p0) in models.items():
    p,_=curve_fit(f,n,s,p0=p0,sigma=sd,absolute_sigma=True,maxfev=20000)
    print(name,np.round(p,4),"chi2",round((((s-f(n,*p))/sd)**2).sum(),1),"pred10000",round(f(10000.,*p),4))

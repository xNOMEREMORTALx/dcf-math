from math import gcd
def plen(n,b):
    r,k=1,0
    while True:
        r=r*b%n; k+=1
        if r==1: return k
res={}
for b in range(2,13):
    for n in range(400,1001):
        if gcd(n,b)!=1: continue
        L=plen(n,b)
        for a in range(1,7):
            if L%a: continue
            c=L//a; q=b**a
            r=[1]*c
            for k in range(1,c): r[k]=r[k-1]*q%n
            for m in range(2,9):
                if c%m: continue
                for name,w in (('A',[1,-1]+[0]*(m-2)),('B',[1]*(m-1)+[-(m-1)])):
                    T=sum(w[k%m]*r[k] for k in range(c))
                    P=sum(w[i]*q**i for i in range(m))
                    cond=(P*(q**c-1)//(q**m-1))%n==0
                    assert T%n==(P*(q**c-1)//(q**m-1))%n
                    R=res.setdefault((m,name),[0,0,0,0,0])
                    R[0]+=1; R[1]+=(T==0)
                    if cond: R[2]+=1; R[3]+=(T==0)
                    else: R[4]+=(T==0)
print("m,w  cases zeroShare | cond-holds frac, share-when-holds | zeros-when-cond-fails")
for k in sorted(res):
    R=res[k]; print(k,R[0],round(R[1]/R[0],3),"|",round(R[2]/R[0],3),round(R[3]/max(R[2],1),3),"|",R[4])

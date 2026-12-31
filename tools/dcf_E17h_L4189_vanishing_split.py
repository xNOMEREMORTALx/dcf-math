import collections
def gcd(x,y):
    while y: x,y=y,x%y
    return x
def per(n,b):
    r,ds,seen=1,[],{}
    while r and r not in seen:
        seen[r]=len(ds); r*=b; ds.append(r//n); r%=n
    return None if not r else len(ds)-seen[r]
cnt=collections.Counter(); tot=collections.Counter()
for b in range(2,17):
    for n in range(400,1501):
        if gcd(n,b)!=1: continue
        L=per(n,b)
        if not L: continue
        for a in range(1,7):
            if L%a: continue
            c=L//a
            if c%2: continue
            q=b**a
            T=sum((-1)**k*pow(q,k,n) for k in range(c))
            comp=(pow(q,c//2,n)+1)%n==0
            key=("c%4=0" if c%4==0 else "c%4=2", "comp" if comp else "nocomp")
            tot[key]+=1
            if T==0: cnt[key]+=1
print("total even-c cases",sum(tot.values()),"zero",sum(cnt.values()))
for k in sorted(tot): print(k,"cases",tot[k],"zero",cnt[k],"share",round(cnt[k]/tot[k],4))

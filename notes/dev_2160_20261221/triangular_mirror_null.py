# DCF development (not graded): do four-digit triangular numbers share mirror sums n+rev(n) more often than ordinary numbers?
import random, math
from collections import defaultdict
rev=lambda n:int(str(n)[::-1]); T=lambda n:n*(n+1)//2
def isp(n):
    if n<2: return False
    i=2
    while i*i<=n:
        if n%i==0: return False
        i+=1
    return True
tri=[(n,T(n)) for n in range(45,141) if 1000<=T(n)<=9999]
def collisions(vals):
    g=defaultdict(list)
    for v in vals: g[v+rev(v)].append(v)
    return sum(len(x)*(len(x)-1)//2 for x in g.values()), g
obs,g=collisions([t for _,t in tri])
print("four-digit triangular numbers:",len(tri),"; pairs sharing n+rev(n):",obs)
idx={t:n for n,t in tri}
for s,l in sorted(g.items()):
    if len(l)>1: print("  sum",s,":",[(x,"T%d"%idx[x],"index prime" if isp(idx[x]) else "index composite") for x in l])
random.seed(7); k=len(tri); nulls=[]
for _ in range(20000):
    nulls.append(collisions(random.sample(range(1000,10000),k))[0])
import statistics
print("null (random four-digit numbers, same count): mean %.2f, P(null >= observed) = %.3f"%(statistics.mean(nulls),sum(1 for x in nulls if x>=obs)/len(nulls)))
p73=[(n,t) for n,t in tri if isp(n)]
print("triangular numbers with prime index:",len(p73))
o2,g2=collisions([t for _,t in p73]); print("pairs among prime-index ones sharing a mirror sum:",o2)
nl=[collisions(random.sample(range(1000,10000),len(p73)))[0] for _ in range(20000)]
print("null mean %.2f, P(null >= observed) = %.3f"%(statistics.mean(nl),sum(1 for x in nl if x>=o2)/len(nl)))
print("2701 and 3160 both in family of 3773:", 2701+rev(2701), 3160+rev(3160), "(rev(3160)=0613=613, prime:",isp(613),")")

print("\n== matched nulls (the first null above ignored that triangular numbers can only end in 0,1,3,5,6,8)")
tl=[t for _,t in tri]
def draw(mode):
    out=[]
    for _ in range(len(tl)):
        src=random.choice(tl)
        if mode=="last1": out.append(random.randint(10,99)*100+random.randint(0,99)-((random.randint(0,0))) if False else (random.randint(100,999)*10+src%10))
        elif mode=="last2": out.append(random.randint(10,99)*100+src%100)
    return out
for mode in ("last1","last2"):
    nl=[collisions(draw(mode))[0] for _ in range(20000)]
    print("null matched on",{"last1":"last digit","last2":"last two digits"}[mode],": mean %.2f, 95th pct %d, P(null >= %d) = %.4f"%(statistics.mean(nl),sorted(nl)[int(.95*len(nl))],obs,sum(1 for x in nl if x>=obs)/len(nl)))
from collections import Counter
print("last digits of the 96 triangular numbers:",dict(sorted(Counter(t%10 for t in tl).items())))

print("\n== null matched on BOTH ends (leading two digits and last two digits resampled independently from the triangular numbers)")
def draw_both():
    return [random.choice(tl)//100*100+random.choice(tl)%100 for _ in range(len(tl))]
nl=[collisions(draw_both())[0] for _ in range(20000)]
print("mean %.2f, 95th pct %d, 99th pct %d, P(null >= %d) = %.4f"%(statistics.mean(nl),sorted(nl)[int(.95*len(nl))],sorted(nl)[int(.99*len(nl))],obs,sum(1 for x in nl if x>=obs)/len(nl)))
# also a different matched control: other 96-term quadratic-density sequences, e.g. squares-of-n halves shifted: floor(n^2/2)+c for c in 0..9
for c in (0,1,2,3,5,7):
    seq=[ (n*n)//2 + c for n in range(45,142) if 1000<=(n*n)//2+c<=9999]
    print("control sequence floor(n^2/2)+%d: %d terms, collisions %d"%(c,len(seq),collisions(seq)[0]))

print("\n== explanation: triangular numbers are 0,1,3,6 mod 9, and n+rev(n) = 2n (mod 9), so mirror sums use only 4 of 9 residue classes")
print("triangular residues mod 9:",sorted(set(t%9 for t in tl)),"; mirror-sum residues mod 9 seen:",sorted(set((t+rev(t))%9 for t in tl)),"; every four-digit mirror sum is divisible by 11:",all((n+rev(n))%11==0 for n in range(1000,10000)))
pool={r:[x for x in range(1000,10000) if x%9==r] for r in range(9)}
cnt9=Counter(t%9 for t in tl)
def draw9(): return [random.choice(pool[random.choices(list(cnt9),list(cnt9.values()))[0]]) for _ in range(len(tl))]
nl=[collisions(draw9())[0] for _ in range(20000)]
print("null matched on residue mod 9 (same frequencies): mean %.2f, 95th pct %d, 99th pct %d, P(null >= %d) = %.4f"%(statistics.mean(nl),sorted(nl)[int(.95*len(nl))],sorted(nl)[int(.99*len(nl))],obs,sum(1 for x in nl if x>=obs)/len(nl)))
print("3773 mod 9 =",3773%9,"(in the allowed set {0,2,3,6}:",3773%9 in {0,2,3,6},") and 3773 = 11 * 343 = 11 * 7^3 is forced by the mod-11 rule: 3773/11 =",3773//11)

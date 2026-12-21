# DEVELOPMENT ONLY, NOT GRADED. Which of R1-R5 actually bind, and the torus count per n.
import sys; from math import gcd
rows=[]
for ln in open('L4157_tool_output.txt'):
    if ln.startswith('#'): continue
    f=ln.split(); rows.append(tuple(int(x) for x in f))
# n a b c V E F chi deg6 conn e2 torus regular gtri
from collections import Counter
def conds(n,a,b):
    c=(a+b)%n
    return dict(R1=len({a%n,b%n,c})==3 and 0 not in (a%n,b%n,c),
                R2=all((2*g)%n!=0 for g in (a%n,b%n,c)),
                R3=gcd(gcd(a,b),n)==1)
fail=Counter(); only=Counter()
for r in rows:
    n,a,b=r[0],r[1],r[2]
    if r[11]: continue
    cd=conds(n,a,b); bad=[k for k,v in cd.items() if not v]
    # R4/R5 captured by regular flag minus R1-3
    if not bad and not r[12]: bad=['R4/R5']
    fail[tuple(sorted(bad))]+=1
    if len(bad)==1: only[bad[0]]+=1
print('non-torus pairs by which condition(s) fail:')
for k,v in fail.most_common(): print('  ',k,v)
print('sole-cause counts:',dict(only))
# does R1&R2&R3 alone imply torus? i.e. any pair with R1,R2,R3 true but not torus
viol=[r for r in rows if all(conds(r[0],r[1],r[2]).values()) and not r[11]]
print('R1&R2&R3 true but NOT torus:',len(viol), viol[:5])
# torus count per n vs formula
import math
per={}
for r in rows: per.setdefault(r[0],[0,0]); per[r[0]][0]+=r[11]; per[r[0]][1]+=1
def pred(n):
    k=0
    for a in range(1,n):
        for b in range(a,n):
            c=(a+b)%n
            if len({a%n,b%n,c})==3 and 0 not in (a%n,b%n,c) and all((2*g)%n!=0 for g in (a%n,b%n,c)) and gcd(gcd(a,b),n)==1: k+=1
    return k
bad=[(n,per[n][0],pred(n)) for n in sorted(per) if per[n][0]!=pred(n)]
print('n where torus count != R1R2R3 count:',bad[:10],'total',len(bad))
print('torus counts n=3..20:',[(n,per[n][0]) for n in range(3,21)])
print('chi values seen:',Counter(r[7] for r in rows).most_common())

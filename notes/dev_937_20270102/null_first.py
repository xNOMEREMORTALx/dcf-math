# DCF development (not graded). Gary NOMEREMORTAL Mason.
# How often do three random 3-digit strings all first occur (cyclic) in the same reciprocal 1/n, n coprime to 10, n<=1000?
import math, random
def order10(n):
    r=10%n;k=1
    while r!=1: r=r*10%n;k+=1
    return k
def rep(n):
    L=order10(n);r=1;o=[]
    for _ in range(L): r*=10;o.append(r//n);r%=n
    return ''.join(map(str,o))
first={}
for n in range(3,1001):
    if math.gcd(n,10)!=1: continue
    r=rep(n);w=r+r[:2]
    for i in range(len(r)):
        s=w[i:i+3]
        if s not in first: first[s]=n
keys=list(first)
print("3-digit strings that have appeared by n=1000:",len(keys),"of 1000; first denominator 127 holds",sum(1 for k in keys if first[k]==127),"strings")
random.seed(2);N=200000;hit=0
for _ in range(N):
    a,b,c=random.sample(keys,3)
    hit+= first[a]==first[b]==first[c]
print("P(three random strings share the same first denominator) = %.5f"%(hit/N))
# probability that the specific shared denominator is 127-like: for a given denominator d, count of strings with first==d
from collections import Counter
cnt=Counter(first.values());print("denominators holding the most first-occurrences:",cnt.most_common(8))

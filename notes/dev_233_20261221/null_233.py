# DCF development (not graded). Gary NOMEREMORTAL Mason.
import math, random
def order10(n):
    r=10%n;k=1
    while r!=1: r=r*10%n;k+=1
    return k
def length(n):
    if math.gcd(n,10)==1: return order10(n)
    m=n
    while m%2==0: m//=2
    while m%5==0: m//=5
    pre=0; t=n
    while t%2==0 or t%5==0:
        pre+=1; t//= 2 if t%2==0 else 5
    return pre+(order10(m) if m>1 else 0)
cum=sum(length(n) for n in range(2,234) if n!=1)
print("total digits examined in one period of 1/n for n=2..233:",cum,"; expected 1072 hits if random: %.2f ; P(at least one) ~ %.2f"%(cum/1e4,1-math.exp(-cum/1e4)))
print("so a first hit near n=233 is typical, not special.")
pi=open('/dev/stdin').read().strip() if False else None

# DCF development (not graded). Gary NOMEREMORTAL Mason.
# 1/(b^2-b-1) = sum F_k / b^(k+1)  (Fibonacci stacking); 1/(b^2+b-1) = sum (-1)^k F_k-type alternating stacking.
# Which Fibonacci numbers are the stacking denominator in some base b?  And is 233 one?
from math import isqrt
F=[0,1]
while len(F)<90: F.append(F[-1]+F[-2])
def sq(n): r=isqrt(n); return r*r==n
print("Check the stacking identity in base 10 (1/89) with exact fractions:")
from fractions import Fraction
s=sum(Fraction(F[k],10**(k+1)) for k in range(1,60)); print(" error vs 1/89: %.3e"%float(Fraction(1,89)-s))
print("b^2-b-1 = F_m  (b>=2), solutions for F up to F89:")
for m in range(1,90):
    d=1+4*(F[m]+1)
    if sq(d) and (1+isqrt(d))%2==0:
        b=(1+isqrt(d))//2
        if b>=2: print("  F_%d = %d  at base b=%d"%(m,F[m],b))
print("b^2+b-1 = F_m:")
for m in range(1,90):
    d=1+4*(F[m]+1)
    if sq(d) and (isqrt(d)-1)%2==0:
        b=(isqrt(d)-1)//2
        if b>=2: print("  F_%d = %d  at base b=%d"%(m,F[m],b))
print("233=F13: 1+4*234 = %d, square? %s  -> no base gives 1/233 as a Fibonacci stacking denominator"%(1+4*234,sq(1+4*234)))
print("F_m of form b^2-b-1 or b^2+b-1 means 4F_m+5 is a perfect square: 4*233+5 =",4*233+5,"square?",sq(4*233+5))

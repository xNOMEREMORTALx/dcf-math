# DCF development (not graded): 1/233, the string 1072, and 5665 in pi. Gary NOMEREMORTAL Mason.
import mpmath, math, sympy
from collections import Counter
mpmath.mp.dps=12000
def expansion(n,k):  # k digits of 1/n by long division
    r=1; out=[]
    for _ in range(k):
        r*=10; out.append(r//n); r%=n
    return ''.join(map(str,out))
def order10(n):
    r=10%n;k=1
    while r!=1: r=r*10%n;k+=1
    return k
print("== 1. 1/233")
L=order10(233); rep=expansion(233,L); print("233 prime:",sympy.isprime(233),"= Fibonacci F13:",233==sympy.fibonacci(13),"; period",L,"(full reptend, 232 = 233-1):",L==232)
print("digit sum of one period:",sum(map(int,rep)),"; Midy value 9*L/2 =",9*L//2,"-> forced for a full-reptend prime, not special to 233")
half=L//2; print("Midy check (digit i + digit i+116 = 9 for all i):",all(int(rep[i])+int(rep[i+half])==9 for i in range(half)))
print("first 40 digits:",rep[:40])
two=rep*2
for s in ("1072","2701","3773","2160","2161","1612","8927"):
    p=two.find(s); occ=[i+1 for i in range(L) if (two[i:i+4]==s)]
    print("  %s: positions (1-based, cyclic) %s"%(s,occ))
p=rep.find("1072")+1; print("first 1072 starts at digit",p,"; its 9-complement 8927 should sit 116 digits later at",(p-1+half)%L+1,":",two[(p-1+half)%L:(p-1+half)%L+4])
print("digit sum of digits 1..p+3:",sum(map(int,rep[:p+3])),"; digit sum from p to end:",sum(map(int,rep[p-1:])))
print("== 2. is 233 the first denominator whose reciprocal contains 1072?")
first=None
for n in range(2,3000):
    s=expansion(n,4*max(order10(n//(2**(0)) ) if math.gcd(n,10)==1 else 50,50)+60) if math.gcd(n,10)==1 else expansion(n,400)
    if "1072" in s: first=n; break
print("smallest n with 1072 in the decimal expansion of 1/n:",first)
print("== 3. prime reciprocals containing 1072 vs expectation")
obs=0; exp=0.0; hits=[]
for p in sympy.primerange(7,3000):
    Lp=order10(p); r=expansion(p,Lp); w=r+r[:3]
    c=sum(1 for i in range(Lp) if w[i:i+4]=="1072"); obs+=c; exp+=Lp/1e4
    if c: hits.append((p,Lp,c))
print("occurrences of 1072 over all primes 7..3000: observed",obs,"expected %.1f"%exp,"; primes with at least one:",[h[0] for h in hits][:12])
print("== 4. pi")
pi=mpmath.nstr(mpmath.pi,10000,strip_zeros=False).split('.')[1]
pos=lambda s: pi.find(s)+1
print("5665 first at decimal positions",pos("5665"),"to",pos("5665")+3,"; digits 210-213 =",pi[209:213])
pal4=[(i+1,pi[i:i+4]) for i in range(len(pi)-3) if pi[i:i+4]==pi[i:i+4][::-1]]
print("first palindromic four-digit strings in pi's decimals:",pal4[:8])
for n in (3,5,6):
    pl=[(i+1,pi[i:i+n]) for i in range(len(pi)-n+1) if pi[i:i+n]==pi[i:i+n][::-1]]; print("first palindromic length",n,":",pl[:3])
for s in ("1072","2701","3773","2160","2161","1612","401","1201"): print("  %s first at %d"%(s,pos(s)),end=";")
print()
print("palindromic 4-digit windows in first 10000 decimals: %d; expected %d (each window is a palindrome with probability 1/100)"%(len(pal4),(len(pi)-3)//100))
import random; random.seed(3); firsts=[]
for _ in range(20000):
    seq=''.join(random.choice('0123456789') for _ in range(2000)); 
    f=next((i+1 for i in range(len(seq)-3) if seq[i:i+4]==seq[i:i+4][::-1]),None); firsts.append(f)
fs=sorted(firsts); print("random digit string: first 4-digit palindrome at position median %d, 90th pct %d; P(first <= 210) = %.3f; P(first == 210) = %.4f"%(fs[len(fs)//2],fs[int(.9*len(fs))],sum(1 for x in firsts if x<=210)/len(firsts),sum(1 for x in firsts if x==210)/len(firsts)))
print("5665 = ",sympy.factorint(5665),"; 5665 mod 9 =",5665%9,"; 1044 =",sympy.factorint(1044),"; 5665+... ; 5665-2701 =",5665-2701,"; 5665/1044 = %.4f"%(5665/1044))

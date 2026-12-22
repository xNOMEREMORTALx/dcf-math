# DCF development (not graded): the 2160 / 2161 / 2701 / 3773 observations. Gary NOMEREMORTAL Mason.
import math, itertools
from collections import Counter
try:
    import sympy; isp=sympy.isprime; fac=lambda n: sympy.factorint(n); prime=lambda k: sympy.prime(k)
except Exception:
    def isp(n):
        if n<2: return False
        i=2
        while i*i<=n:
            if n%i==0: return False
            i+=1
        return True
    def fac(n):
        f={};d=2
        while d*d<=n:
            while n%d==0: f[d]=f.get(d,0)+1; n//=d
            d+=1
        if n>1: f[n]=f.get(n,0)+1
        return f
    def prime(k):
        c=0;n=1
        while c<k:
            n+=1
            if isp(n): c+=1
        return n
rev=lambda n:int(str(n)[::-1]); T=lambda n:n*(n+1)//2
def istri(n): m=int(math.isqrt(8*n+1)); return m*m==8*n+1
def D(n):
    t=0;d=1;lo=1
    while lo<=n:
        hi=min(n,10**d-1); t+=(hi-lo+1)*d; lo=10**d; d+=1
    return t
def Dinv(x):
    # n with D(n)=x if it exists
    t=0;d=1;lo=1
    while True:
        hi=10**d-1; blk=(hi-lo+1)*d
        if x<=t+blk:
            r=x-t
            return lo-1+r//d if r%d==0 else None
        t+=blk; lo=10**d; d+=1
print("== 1. the arithmetic")
print("2701-541 =",2701-541,"; 541 is prime number #100:",prime(100)==541,"; 2701 = 37*73:",37*73==2701,"; 2701 = T73:",T(73)==2701,"; 3*T36+T37 =",3*T(36)+T(37))
print("2161 prime:",isp(2161),"; rev(2161) =",rev(2161),"; sum =",2161+rev(2161),"; rev(2701) =",rev(2701),"; sum =",2701+rev(2701))
print("factorisations: 2160",fac(2160),"; 2161",fac(2161),"; 1612",fac(1612),"; 1072",fac(1072),"; 3773",fac(3773),"; 541",fac(541),"; 540",fac(540))
print("2160^2 =",2160**2,fac(2160**2),"= 6^6 * 100:",2160**2==6**6*100)
print("== 2. why the two mirror sums agree")
print("for abcd (no carry): n + rev(n) = 1001(a+d) + 110(b+c). 3773 = 1001*3 + 110*7:",1001*3+110*7==3773,"; 3773 is itself a palindrome (3,7,7,3), as any carry-free n+rev(n) must be")
print("2161 -> 2701 moves 6 from the tens digit to the hundreds digit (b: 1->7, c: 6->0): n changes by +540 = 90*6, rev(n) by -540, so the sum cannot change")
fam=[n for n in range(1000,10000) if n+rev(n)==3773]
print("four-digit n with n+rev(n)=3773:",len(fam),"numbers; includes 2161 and 2701:",2161 in fam and 2701 in fam)
print("  of these: prime:",[n for n in fam if isp(n)],"; triangular:",[n for n in fam if istri(n)])
cnt=Counter(n+rev(n) for n in range(1000,10000)); tot=sum(cnt.values())
print("chance that two random four-digit numbers share the same n+rev(n): %.4f"%sum((v/tot)**2 for v in cnt.values()), "; number of distinct sums:",len(cnt),"; 3773 is shared by",cnt[3773],"numbers (the sum with most sharers has %d)"%max(cnt.values()))
print("== 3. the framework digit count D(n) (digit positions used by 1..n)")
for n in (541,756,1220,1612,2160,2161,2701,3773):
    print("  D(%d) = %d  %s"%(n,D(n),fac(D(n))))
print("exact preimages: D(756) =",D(756),"; D(1220) =",D(1220),"; Dinv(2160) =",Dinv(2160),"; Dinv(2701) =",Dinv(2701),"; Dinv(3773) =",Dinv(3773))
print("  chance that a number in the 3-digit block is an exact D value: 1/3; in the 4-digit block: 1/4 (so 2160 and 3773 are NOT unusual in being exact D values)")
print("== 4. 2160 in E8")
def sigma3(n): return sum(d**3 for d in range(1,n+1) if n%d==0)
sh=[1]+[240*sigma3(n) for n in range(1,13)]
print("E8 lattice points by norm 0,2,4,6,...:",sh[:6]," -> norm-4 shell =",sh[2],"= 240*9; 135 classes of 16 in E8/2E8:",135*16==2160)
cum=list(itertools.accumulate(sh)); print("cumulative counts:",cum[:8])
def ispow(n):
    for k in range(2,40):
        r=round(n**(1/k))
        for c in (r-1,r,r+1):
            if c>1 and c**k==n: return (c,k)
print("perfect powers among cumulative counts (n>1):",[(c,ispow(c)) for c in cum[1:] if ispow(c)])
# crude chance that a random integer near x is a perfect power ~ (squares+cubes..)/x ~ 1/(2 sqrt x)
p=1-math.prod(1-1/(2*math.sqrt(c)) for c in cum[1:10]); print("rough chance that at least one of the 9 cumulative counts (norm<=2 .. norm<=18) is a perfect power by luck: %.3f"%p)
print("1+240 =",241,"prime:",isp(241),"; 2160+1 = 2161 prime:",isp(2161),"; 6720+1 =",6721,"prime:",isp(6721),fac(6721))
print("== 5. 2701 and 2160 together")
print("2701 = 2160 + 541; also 2701-2161 =",2701-2161,"; 2160/4 =",2160//4,"; 2701 mod 2160 =",2701%2160)
print("25920/12 =",25920//12,"(precession-year convention, general knowledge, not checked)")

import mpmath
from fractions import Fraction
mpmath.mp.dps=250100
s=mpmath.nstr(mpmath.pi,250000,strip_zeros=False).split('.')[1]
for S in ["1396","1369","4975","496","522","226","109"]:
    print(S,"first position (after decimal point, 1-based) in 250k digits:",(s.find(S)+1) or None)
# also 'position' counting the leading 3 as digit 1
print("with leading 3 as digit1: 1396 at",s.find("1396")+2,"4975 at",s.find("4975")+2)
print("digit sums: 1396",sum(map(int,"1396")),"1369",sum(map(int,"1369")))
print("T(31)=",31*32//2, " 1396 mod 900 =",1396%900,"1369 mod 873",1369-873)
def period(n,b=10):
    r,ds,seen=1,[],{}
    while r and r not in seen:
        seen[r]=len(ds); r*=b; ds.append(r//n); r%=n
    return ds[seen[r]:] if r else []
for n in (1396,1369,225,89):
    p=period(n); print(n,"period len",len(p),"digit sum",sum(p))
print("1396=",1396, "factor 1396=4*349; 1369=37^2")
print("125666/9 =",125666/9, "sum of 4 positions 31415..31418",sum(range(31415,31419)))
x=Fraction(125666,9); print(str(float(x)))
print("sum 314159265..268",sum(range(314159265,314159269)), "/3",sum(range(314159265,314159269))/3,"/6",sum(range(314159265,314159269))/6,"/9",sum(range(314159265,314159269))/9)
print("5535..5538 sum",sum(range(5535,5539)),"/6",sum(range(5535,5539))/6)
print("1/225 =",1/225, " 225 digit sum of period:",sum(period(225)))

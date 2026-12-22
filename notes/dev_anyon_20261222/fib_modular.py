"""dev: Fibonacci anyon modular data (exact in Q(sqrt5)), braid group B4, and the SL(2,Z) action on Tonnetz generators."""
import sympy as sp
from math import gcd
phi=(1+sp.sqrt(5))/2
# --- Fibonacci modular data ---
D=sp.sqrt(1+phi**2)
S=sp.Matrix([[1,phi],[phi,-1]])/D
T=sp.diag(sp.exp(-2*sp.pi*sp.I*sp.Rational(1,60)), sp.exp(2*sp.pi*sp.I*sp.Rational(11,60)))
print("S unitary:", sp.simplify(S*S.H-sp.eye(2))==sp.zeros(2,2))
print("S^2 = C (charge conj):", sp.simplify(S*S)==sp.eye(2))
print("quantum dims S0a/S00:", [sp.nsimplify(sp.simplify(S[0,j]/S[0,0])) for j in range(2)])
print("total dim 1/S00 =", sp.simplify(1/S[0,0]), "=", sp.N(1/S[0,0],10))
# Verlinde
def N(i,j,k):
    return sp.simplify(sum(S[i,m]*S[j,m]*sp.conjugate(S[k,m])/S[0,m] for m in range(2)))
print("fusion tau x tau =", {k:sp.nsimplify(N(1,1,k)) for k in range(2)}, " (expect 1 + tau)")
print("(ST)^3 = S^2 up to phase:", sp.simplify(sp.nsimplify(((S*T)**3*(S*S).inv())[0,0])))
# monodromy of the Fibonacci braid generator in the 2-dim space
th=sp.exp(4*sp.pi*sp.I/5); mon=sp.simplify(sp.exp(sp.I*4*sp.pi/5)) # R^tau_tautau squared handled numerically below
R=sp.diag(sp.exp(-4*sp.pi*sp.I/5), sp.exp(3*sp.pi*sp.I/5))
print("monodromy R^2 on the identity channel:", sp.N(sp.exp(-8*sp.pi*sp.I/5),8), " -1/phi^2 =", sp.N(-1/phi**2,8))
print("  measured (Xu et al. 2024): -0.39 +- 0.04 ; -1/phi^2 =", round(float(-1/((1+5**0.5)/2)**2),4))
# --- SL(2,Z) action on Tonnetz generator pairs ---
def torus(n,a,b):
    c=(a+b)%n; Sr=[a%n,(-a)%n,b%n,(-b)%n,c,(-c)%n]
    return gcd(gcd(a,b),n)==1 and 0 not in Sr and len(set(Sr))==6
def dirs(n,a,b):
    c=(a+b)%n; return frozenset([a%n,(-a)%n,b%n,(-b)%n,c,(-c)%n])
bad=[]
for n in range(7,41):
    for a in range(1,n):
        for b in range(1,n):
            if not torus(n,a,b): continue
            # order-3 element of SL(2,Z): (a,b) -> (b, -(a+b)) ; order-2: (a,b)->(b,a) is in GL(2,Z)
            p3=(b%n,(-(a+b))%n); p2=(b%n,a%n)
            for q in (p3,p2):
                if not torus(n,*q) or dirs(n,*q)!=dirs(n,a,b): bad.append((n,a,b,q))
print("SL(2,Z) order-3 and the swap preserve the Tonnetz (n<=40):", "0 exceptions" if not bad else bad[:5])

import sympy as sp
phi=(1+sp.sqrt(5))/2; ip=1/phi
F=sp.Matrix([[ip, sp.sqrt(ip)],[sp.sqrt(ip), -ip]])          # golden F-matrix (self-inverse)
s1=sp.diag(sp.exp(-4*sp.pi*sp.I/5), sp.exp(3*sp.pi*sp.I/5))  # R-matrix in the (1, tau) basis
s2=sp.simplify(F*s1*F)
print("F^2 = I:", sp.simplify(F*F)==sp.eye(2))
print("Yang-Baxter s1 s2 s1 = s2 s1 s2:", sp.simplify(s1*s2*s1-s2*s1*s2).norm()==0)
print("s1, s2 unitary:", sp.simplify(s1*s1.H)==sp.eye(2), sp.simplify(sp.nsimplify(sp.simplify(s2*s2.H)))==sp.eye(2))
m=sp.simplify((s2*s2)[0,0]); print("monodromy (s2^2)_{11} =", sp.nsimplify(sp.simplify(sp.re(m)),[sp.sqrt(5)]), "+", sp.simplify(sp.im(m)),"i")
print("  numeric:", sp.N(m,8), "   -1/phi^2 =", sp.N(-1/phi**2,8), "   measured -0.39 +- 0.04 (Xu et al. 2024)")
print("quantum dimension d_tau =", sp.N(phi,10), "; measured 1.60 (Xu et al. 2024)")

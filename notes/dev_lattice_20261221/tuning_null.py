# DCF development (not graded): do C60 mode frequencies or quark-mass ratios sit on musical grids more than chance?
# Gary NOMEREMORTAL Mason. Matched null throughout. Any set of frequencies lands within 50 cents of a 12-TET grid, so only the comparison with a null means anything.
import numpy as np, math
rng=np.random.default_rng(20261221)
def rms_best_anchor(F, grid=720):
    s=12*np.log2(np.asarray(F)); best=9
    a=np.linspace(0,1,grid,endpoint=False)
    d=(s[:,None]-a[None])%1.0; d=np.minimum(d,1-d)           # semitone units, circular
    r=np.sqrt((d**2).mean(0)); return r.min()*100             # cents
JI=[16/15,9/8,6/5,5/4,4/3,45/32,3/2,8/5,5/3,9/5,15/8]
JIc=np.array([1200*math.log2(x) for x in JI])
def ji_pairs(F,tol=10):
    F=np.sort(np.asarray(F)); c=1200*np.log2(F[None]/F[:,None])[np.triu_indices(len(F),1)]; c=c%1200
    return int((np.abs(c[:,None]-JIc[None])<tol).any(1).sum()), len(c)
def study(name,F,nnull=4000):
    F=np.asarray(F,float); n=len(F); lo,hi=np.log(F.min()),np.log(F.max())
    obs=rms_best_anchor(F); oj,npair=ji_pairs(F)
    r=[];j=[]
    for _ in range(nnull):
        G=np.exp(rng.uniform(lo,hi,n)); r.append(rms_best_anchor(G)); j.append(ji_pairs(G)[0])
    r=np.array(r); j=np.array(j)
    print(f"{name}: n={n}, range {F.min():g}..{F.max():g}")
    print(f"  12-TET best-anchor RMS = {obs:.1f} cents; null median {np.median(r):.1f}, 5th pct {np.percentile(r,5):.1f}; P(null <= obs) = {(r<=obs).mean():.3f}")
    print(f"  pairs within 10 cents of a 5-limit just interval (octave-reduced): {oj} of {npair}; null mean {j.mean():.1f}; P(null >= obs) = {(j>=oj).mean():.3f}")
# A: the 46 calculated C60 frequencies of arXiv:1105.0775 Table I (a model, not measurements)
A=[162.1,223.2,225.5,278.2,282.8,323.1,358.6,364.3,398.5,413.1,418.6,442.3,497.4,497.8,501.8,503.6,534.7,535.0,542.5,557.1,579.3,603.1,673.7,675.7,776.0,847.7,890.2,1020.0,1039.8,1121.8,1181.2,1267.6,1270.3,1272.0,1376.2,1399.8,1437.5,1454.9,1503.2,1511.7,1512.9,1518.2,1540.6,1553.8,1575.0,1579.3]
assert len(A)==46
study("C60 calculated 46 modes (model)",A)
# B: the 14 first-order experimental lines (Raman: Bethune 1990 as tabulated by Latham 1992; IR: Meijer/Kratschmer et al.)
B=[273,437,496,710,774,1099,1250,1428,1470,1575,527,577,1183,1428]
study("C60 14 first-order experimental lines",B)
# Two specific ratios people notice
print("Ag(2)/Ag(1) = 1470/496 = %.4f -> %.1f cents; 3:1 = 1901.96 cents, so off by %.1f cents"%(1470/496,1200*math.log2(1470/496),1200*math.log2(1470/496)-1901.955))
# Quarks (PDG 2024 summary; scheme differs by quark - see report)
Q={'u':2.16,'d':4.70,'s':93.5,'c':1273.0,'b':4183.0,'t':172570.0}
names=list(Q); m=np.array([Q[k] for k in names])
def dev_cents(m):
    c=[1200*np.log2(m[j]/m[i]) for i in range(len(m)) for j in range(i+1,len(m))]
    c=np.array(c); d=(c+50)%100-50; return d
obs=np.sqrt((dev_cents(m)**2).mean())
lo,hi=np.log(m.min()),np.log(m.max()); null=[]
for _ in range(100000):
    g=np.exp(np.sort(rng.uniform(lo,hi,4))); G=np.concatenate([[m.min()],g,[m.max()]]); null.append(np.sqrt((dev_cents(G)**2).mean()))
null=np.array(null)
print("\nQUARKS: 15 pair ratios vs 12-TET intervals (no anchor needed): RMS deviation %.1f cents; null (6 log-uniform masses, same min and max) median %.1f, P(null<=obs)=%.3f"%(obs,np.median(null),(null<=obs).mean()))
for i in range(5): print("  %s/%s = %.4g -> %.1f cents, nearest semitone off by %+.1f"%(names[i+1],names[i],m[i+1]/m[i],1200*np.log2(m[i+1]/m[i]),dev_cents(m[[i,i+1]])[0]))
# stability under realistic mass ambiguity: 5% log-normal scatter on each mass (scheme, scale, pole-vs-MSbar differences are at least this large)
st=[]
for _ in range(20000):
    mm=m*np.exp(rng.normal(0,0.05,6)); st.append(np.sqrt((dev_cents(mm)**2).mean()))
st=np.array(st); print("  with 5%% scatter per mass the RMS ranges %.1f to %.1f cents (5th-95th pct), median %.1f: the observed value is not a stable property"%(np.percentile(st,5),np.percentile(st,95),np.median(st)))
print("  PDG uncertainties alone are small (u +-3%, d +-1.5%, s +-0.9%) but each quark is quoted in a different scheme/scale: u,d,s MSbar 2 GeV; c,b MSbar at own mass; t direct measurement.")

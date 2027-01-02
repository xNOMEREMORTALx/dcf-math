"""dcf_fig_hydrogen_tonnetz.py - Tonnetz figure of the 24 primitive 7-limit hydrogen transitions (catalogue, 2 Jan 2027).
Gary NOMEREMORTAL Mason. MIT. Usage: python3 -I tools/dcf_fig_hydrogen_tonnetz.py OUT.png"""
import sys
from fractions import Fraction as Fr
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
P7 = [(1,2),(1,3),(2,3),(1,4),(3,4),(1,5),(2,5),(3,5),(4,5),(1,6),(1,7),(2,7),(3,7),(5,7),(1,8),(7,8),(1,9),(5,9),(7,9),(1,15),(9,16),(7,25),(24,25),(1,49)]
def vp(f, p):
    e = 0; n, d = f.numerator, f.denominator
    while n % p == 0: n //= p; e += 1
    while d % p == 0: d //= p; e -= 1
    return e
SER = {'Lyman (n\u2081 = 1)': ('#257de0', 'o'), 'Balmer (n\u2081 = 2)': ('#f47230', 's'), 'n\u2081 \u2265 3': ('#00b894', '^')}
def ser(a): return list(SER)[0 if a == 1 else 1 if a == 2 else 2]
panels = [0, 1, 2, -2, -4]
titles = {0: '7\u2070  (5-limit plane)', 1: '7\u00b9', 2: '7\u00b2', -2: '7\u207b\u00b2', -4: '7\u207b\u2074'}
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 9})
fig, axs = plt.subplots(1, 5, figsize=(15, 3.9), sharex=True, sharey=True)
for ax, e7 in zip(axs, panels):
    ax.set_facecolor('#ffffff'); ax.grid(True, color='#e6e6e6', lw=0.6); ax.set_axisbelow(True)
    for s in ax.spines.values(): s.set_color('#cccccc')
    for a, b in P7:
        nu = Fr(1, a*a) - Fr(1, b*b)
        if vp(nu, 7) != e7: continue
        x, y = vp(nu, 3), vp(nu, 5); c, m = SER[ser(a)]
        ax.scatter([x], [y], s=70, color=c, marker=m, edgecolor='#ffffff', linewidth=2, zorder=3)
        ax.annotate(f'{a}\u2192{b}', (x, y), xytext=((-30, 5) if (a, b) == (7, 8) else (6, 5)), textcoords='offset points', color='#191919', fontsize=8.5)
    ax.set_title(titles[e7], color='#191919', fontsize=10)
    ax.set_xlim(-4.8, 3.2); ax.set_ylim(-4.8, 3.2); ax.set_xticks(range(-4, 3)); ax.set_yticks(range(-4, 3))
    ax.tick_params(colors='#666666', length=0); ax.set_xlabel('exponent of 3', color='#666666')
axs[0].set_ylabel('exponent of 5', color='#666666')
h = [plt.Line2D([], [], marker=m, color=c, ls='', markersize=8, label=k) for k, (c, m) in SER.items()]
fig.legend(handles=h, loc='upper right', frameon=False, ncol=3, fontsize=9)
fig.suptitle('Primitive 7-limit hydrogen transitions on the Tonnetz: exponents of 3, 5, 7 in \u03bd/R = 1/n\u2081\u00b2 \u2212 1/n\u2082\u00b2', x=0.01, ha='left', fontsize=11, color='#191919')
fig.text(0.01, 0.01, 'All 24 coprime pairs with n\u2081, n\u2082, n\u2082\u00b1n\u2081 7-smooth (exhaustive to n\u2082 = 200,000). Negative exponents are always even (theorem). Exact arithmetic; not a statistical claim.', fontsize=8, color='#666666')
fig.tight_layout(rect=(0, 0.04, 1, 0.94)); fig.savefig(sys.argv[1], dpi=200, facecolor='#ffffff')

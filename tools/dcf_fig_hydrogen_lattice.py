"""dcf_fig_hydrogen_lattice.py - lead L4381-T (development). Gary NOMEREMORTAL Mason. MIT.
Plots the 24 primitive 7-limit hydrogen pairs on the (3, 5, 7) just-intonation lattice, using the exponents of
1/w = (n1 n2)^2 / (n2^2 - n1^2). 5-limit pairs (no 7) are filled; septimal ones hollow; Lyman lines labelled.
Usage: python3 -I dcf_fig_hydrogen_lattice.py OUT.png"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from dcf_wavenumber_intervals import rows

pts = [(a, b, tuple(-c for c in xyz)) for a, b, w, o, cents, xyz, nm, r, nr in rows()]
fig = plt.figure(figsize=(8, 7)); ax = fig.add_subplot(projection='3d')
for a, b, (x, y, z) in pts:
    five = z == 0
    ax.scatter([x], [y], [z], s=60, c='#1f5f8b' if five else 'white', edgecolors='#1f5f8b', linewidths=1.5, depthshade=False)
    ax.text(x, y, z + 0.25, '%d→%d' % (a, b), fontsize=7, color='#1f5f8b' if a == 1 else '#555555')
ax.scatter([0], [0], [0], s=30, c='black', marker='x')
ax.set_xlabel('power of 3'); ax.set_ylabel('power of 5'); ax.set_zlabel('power of 7')
ax.set_title('Primitive 7-limit hydrogen transitions on the (3, 5, 7) lattice\n'
             'interval = (n1·n2)² / (n2² − n1²), octave ignored; filled = 5-limit (z = 0)', fontsize=10)
ax.view_init(elev=22, azim=-58)
plt.tight_layout(); plt.savefig(sys.argv[1], dpi=160)

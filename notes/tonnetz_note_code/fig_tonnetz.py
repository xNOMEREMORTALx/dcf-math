import math, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from develop import develop, U
import develop as D
names='C C# D D# E F F# G G# A A# B'.split()
def xy(i,j): return (i - 0.5*j, j*math.sqrt(3)/2)   # 120-degree basis u=(1,0), v at 120 deg
def faces_of(F): return {frozenset(f) for f in F}
def orbit(n,gens): return {frozenset((x+v)%n for v in g) for g in gens for x in range(n)}
# label maps on lattice points
R=4
def tonnetz_label(i,j): return (3*i+4*j)%12            # u = minor third, v = major third, u+v = fifth
F6=orbit(12,[(0,1,2),(0,2,7)])
# develop A6(12) with explicit position map
import collections
LC={x:D.link_cycle(F6,x) for x in range(12)}
pos={(0,0):0}; C=LC[0]
for k in range(6): pos[U[k]]=C[k]
from collections import deque
q=deque(U); done={(0,0)}
while q:
    P=q.popleft()
    if P in done or max(abs(P[0]),abs(P[1]))>R+2: continue
    x=pos[P]; C=LC[x]
    for i in range(6):
        A=(P[0]+U[i][0],P[1]+U[i][1]); B=(P[0]+U[(i+1)%6][0],P[1]+U[(i+1)%6][1])
        if A in pos and B in pos:
            j=C.index(pos[A]); s=1 if C[(j+1)%6]==pos[B] else -1; break
    for k in range(6):
        Qp=(P[0]+U[(i+k)%6][0],P[1]+U[(i+k)%6][1]); pos.setdefault(Qp,C[(j+s*k)%6]); q.append(Qp)
    done.add(P)
def a6_label(i,j): return pos[(i,j)]
def chordtype_t(tri):
    s=sorted(tri)
    for r in s:
        if {(x-r)%12 for x in tri}=={0,4,7}: return 'major'
        if {(x-r)%12 for x in tri}=={0,3,7}: return 'minor'
def chordtype_a(tri):
    for r in tri:
        if {(x-r)%12 for x in tri}=={0,1,2}: return 'cluster'
        if {(x-r)%12 for x in tri}=={0,2,7}: return 'sus'
fig,axs=plt.subplots(1,2,figsize=(13,6.2))
cols={'major':'#f2c879','minor':'#9cc3e6','cluster':'#e8a0a0','sus':'#a8d5a2'}
for ax,lab,ct,title in ((axs[0],tonnetz_label,chordtype_t,'Neo-Riemannian Tonnetz T(3,4,5)\nsemitone shift = a translation'),
                        (axs[1],a6_label,chordtype_a,"Lutz's A$_6$(12): clusters + sus chords\nsemitone shift = a glide reflection")):
    pts=[(i,j) for i in range(-R,R+1) for j in range(-R,R+1) if abs(i-j)<=R]
    for (i,j) in pts:
        for tri in (((i,j),(i+1,j),(i+1,j+1)),((i,j),(i,j+1),(i+1,j+1))):
            if all(p in pos and abs(p[0]-p[1])<=R and max(abs(p[0]),abs(p[1]))<=R for p in tri):
                L=[lab(*p) for p in tri]; t=ct(L)
                ax.add_patch(Polygon([xy(*p) for p in tri],closed=True,fc=cols.get(t,'#ddd'),ec='#555',lw=0.6))
    for (i,j) in pts:
        if max(abs(i),abs(j))<=R:
            x,y=xy(i,j); ax.text(x,y,names[lab(i,j)],ha='center',va='center',fontsize=8,bbox=dict(boxstyle='circle,pad=0.15',fc='white',ec='#333',lw=0.5))
    ax.set_xlim(-R-0.8,R+0.8); ax.set_ylim(-R*0.87-0.6,R*0.87+0.6)
    ax.set_title(title,fontsize=11); ax.set_aspect('equal'); ax.axis('off')
from matplotlib.patches import Patch
axs[0].legend(handles=[Patch(fc=cols['major'],label='major triad'),Patch(fc=cols['minor'],label='minor triad')],loc='lower center',bbox_to_anchor=(0.5,-0.08),ncol=2,frameon=False)
axs[1].legend(handles=[Patch(fc=cols['cluster'],label='cluster {x,x+1,x+2}'),Patch(fc=cols['sus'],label='sus {x,x+2,x+7}')],loc='lower center',bbox_to_anchor=(0.5,-0.08),ncol=2,frameon=False)
fig.suptitle('Two 12-note tori with 12 vertices, 36 edges, 24 triangles (one period shown unwrapped)',fontsize=12)
plt.savefig('tonnetz_two_tori_fig.png',dpi=160)
print('ok')

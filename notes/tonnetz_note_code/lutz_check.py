import networkx as nx, itertools
from tonnetz_general import complex_of, analyse, types
def orbit_faces(n,gens):
    return {frozenset((x+v)%n for v in g) for g in gens for x in range(n)}
def inc_graph(F):
    G=nx.Graph()
    for i,f in enumerate(F):
        for v in f: G.add_edge(('f',i),('v',v))
    for nd in G: G.nodes[nd]['t']=nd[0]
    return G
def is_torus(n,F):
    from collections import Counter
    E=Counter(frozenset(e) for f in F for e in itertools.combinations(sorted(f),2))
    V={v for f in F for v in f}
    return len(V)-len(E)+len(F), all(k==2 for k in E.values()), len(V),len(E),len(F)
import sys
for n in map(int,sys.argv[1:]):
    A6=orbit_faces(n,[(0,1,2),(0,2,(n+2)//2)])
    print('A6(%d)'%n, 'chi,edge2,V,E,F =',is_torus(n,A6))
    GA=inc_graph(A6)
    tons=[t for t in types(n) if analyse(n,*t)['cls']=='torus']
    iso=[t for t in tons if nx.is_isomorphic(GA,inc_graph(complex_of(n,t[0],t[1])),node_match=lambda a,b:a['t']==b['t'])]
    print('  isomorphic to Tonnetz:',iso or 'NONE')

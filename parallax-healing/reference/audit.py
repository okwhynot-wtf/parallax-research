"""Cross-check by edge connectivity of actual unit-neighbour graphs.
No expected direction table or transition code is read from verify.py.
"""
from collections import Counter
from functools import cache
import networkx as nx
from prism import D,DIR,FRAME,P,add,sub,marker


def lattice(points):
    g=nx.Graph()
    g.add_nodes_from(points)
    g.add_edges_from((p,add(p,v)) for p in g for v in DIR[1::2] if add(p,v) in g)
    return g


def arms(B,v,extra=()):
    return tuple(sorted([DIR.index(sub(u,v)) for u in B[v]]+list(extra)))


def resolve(B):
    # Suppress paths, then split each remaining edge once so parallel
    # routes survive in the simple graph passed to NetworkX.
    nodes={v for v in B if len(B[v])==3}
    assert all(len(B[v]) in (2,3) for v in B)
    R=nx.Graph()
    seen=set()
    for v in nodes:
        for t in B[v]:
            if (v,t) in seen:
                continue
            prev,x=v,t
            while x not in nodes:
                y,=set(B[x])-{prev}
                prev,x=x,y
            assert v!=x
            seen.add((x,prev))
            spot=('route',len(seen))
            R.add_edge(v,spot)
            R.add_edge(spot,x)
    assert all(R.degree[p]==3 for p in nodes)
    classes=[set(L) for L in nx.k_edge_components(R,3) if len(L)>1]
    assert set().union(*classes)==nodes
    return classes


@cache
def around(t,b):
    # Probe the three terminals simultaneously from a single outside node.
    G=lattice(D[b])
    extra={P[b][d]:d for d in t}
    G.add_edges_from(('out',v) for v in extra)
    S,=[u for u in nx.biconnected_components(G) if 'out' in u]
    B=G.subgraph(S).copy()
    group,=[c for c in resolve(B) if 'out' in c]
    B.remove_node('out')
    return tuple(arms(B,v,[extra[v]] if v in extra else ()) for v in group-{'out'})


def direct(b):
    pts={add(tuple(39*x for x in p),q) for p in FRAME for q in D[b]}
    assert len(pts)==19*688
    g=lattice(pts)
    big,=[s for s in nx.biconnected_components(g) if len(s)>19]
    B=g.subgraph(big).copy()
    classes=resolve(B)
    main,=[c for c in classes if len(c)>2]
    print('Next bit',b,'directly built',len(pts),'cells. Inherited block',len(B),'vertices, class sizes',dict(Counter(map(len,classes))))
    return Counter(arms(B,v) for v in main)


def refine(C,b):
    R=Counter()
    for t,n in C.items():
        for k in around(t,b):
            R[k]+=n
    return R


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    seed=lattice(FRAME)
    start=Counter(arms(seed,p) for p in seed if len(seed[p])==3)
    for b in [0,1]:
        X=direct(b)
        assert refine(start,b)==X
        print('Next bit',b,'successive populations before reading another 1')
        values=[]
        for i in range(14):
            n=sum(X.values())
            assert n==(marker(i) if b==0 else 4+2**(i+2))
            Y=refine(X,0)
            assert sum(Y.values())==sum(refine(Y,1).values())==n
            values.append(n)
            X=refine(X,1)
        print(values)
    print('Direct lattice and independent edge-cut checks passed.')

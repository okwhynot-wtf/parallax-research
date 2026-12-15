"""Two sparser exchange networks and a detector using only unlabelled local incidence.

At each vertex of the infinite network the detector can use its list of
neighbours and the adjacencies within that list. No incoming orientation
or scale is used by coarser(). Run with assertions enabled.
"""
from itertools import combinations,product
from collections import Counter
from fractions import Fraction
from cooperation import M,LO,HI

def coarser(G,x):
    """Return the single coarser neighbour if present. G is an unweighted graph."""
    ns=set(G[x])
    if len(ns)!=3:
        return None
    pairs=[(u,v) for u,v in combinations(ns,2) if v in G[u]]
    assert len(pairs)==1
    parent,=ns.difference(pairs[0])
    return parent

def selected(B,C,cap):
    # B and C are two consecutive masks. This sets up the static links.
    # The later detector does not have access to B, C or the mask sequence.
    for j,v,k in B.vertical(C):
        if not (3<=len(B.near[j])<cap):
            continue
        n=C.near[k]
        if len(n)==2 and n[1] in C.near[n[0]]:
            yield j,v,k

def check(cap):
    out,branch={4:(162,133),5:(200,155)}[cap]
    tests=0
    for b,c in product((0,1),repeat=2):
        B,C=M[b],M[c]
        down=list(selected(B,C,cap))
        assert len({(v,k) for j,v,k in down})==len(down)==out
        assert len({v for j,v,k in down})==branch
        assert Counter(j for j,v,k in down)==Counter(
            j for j,row in enumerate(B.near) if 3<=len(row)<cap)
        # Possible sites of incoming cross-scale links in THIS block.
        # Each incoming edge can be present or absent. Testing all 8 subsets
        # allows even combinations that do not occur in an actual mask.
        ports={k for parent in M for _,_,k in selected(parent,B,cap)}
        assert len(ports)==3
        for r in range(4):
            for up in combinations(sorted(ports),r):
                G={i:set(n) for i,n in enumerate(B.near)}
                def link(j,k):
                    G.setdefault(j,set()).add(k)
                    G.setdefault(k,set()).add(j)
                for j,v,k in down:
                    link(j,('down',v,k))
                for j in up:
                    link(j,('up',j))
                # Complete induced one-hop lists for all 711 sites:
                # a vertical neighbour cannot also be linked to another
                # horizontal neighbour, by uniqueness on both ends.
                assert max(len(G[i]) for i in range(711))==cap
                for i in range(711):
                    assert coarser(G,i)==(('up',i) if i in up else None)
                    tests+=1
        print(f'Cap {cap}, labels {b}{c}, {out} links to {branch} distinct child blocks.')
    print(f'{tests:,} local incidence decisions correct at cap {cap}.')
    return tests

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions.')
    assert check(4)+check(5)==45504
    assert HI<127<133<Fraction(688,5)<155
    assert Fraction(127,128)/Fraction(1,128)==127
    print('lambda < 127 < 133 < 137.6 < 155. All tests passed.')

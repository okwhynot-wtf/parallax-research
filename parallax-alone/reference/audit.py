"""Independent check for 00010... using full mask copies, no core recurrence.
The only shared code is the coordinate and unit-neighbour graph reader.
"""
from collections import Counter
from compact import add,sub,DIR,mask,ports,graph,nx,letters


def groups(B):
    # Retain one dummy vertex along each path between junctions.
    # This preserves edge connectivity on the old junctions even in the
    # presence of parallel paths. Use NetworkX's edge-cut decomposition.
    branch = {p for p in B if B.degree[p]==3}
    assert all(B.degree[p] in (2,3) for p in B)
    L = nx.Graph()
    seen = set()
    for p in sorted(branch,key=str):
        for q in B[p]:
            if (p,q) in seen:
                continue
            u,v = p,q
            while v not in branch:
                t, = set(B[v])-{u}
                u,v = v,t
            seen.add((v,u))
            assert v!=p
            dummy = ('path',len(seen))
            L.add_edges_from([(p,dummy),(dummy,v)])
    assert all(L.degree[p]==3 for p in branch)
    classes = [set(c) for c in nx.k_edge_components(L,3) if len(c)>1]
    assert set().union(*classes) == branch
    return classes


def depth_two():
    # Any inherited theta must use one of the eight original rings.
    # Build every primitive copy on each, including all branches.
    S = mask(0)
    R = graph(S)
    counts = Counter()
    sizes = Counter()
    for ring in nx.cycle_basis(R):
        points = {add(tuple(39*i for i in p),q) for p in ring for q in S}
        assert len(points)==16*612
        G = graph(points)
        big, = [c for c in nx.biconnected_components(G) if len(c)>16]
        B = G.subgraph(big).copy()
        sizes[len(B)] += 1
        for pair in groups(B):
            assert len(pair)==2
            counts[tuple(sorted(letters(B,p) for p in pair))] += 1
    assert sizes == {2242:4,2274:4}
    print('Full depth-two cyclic pieces',dict(sizes))
    print('Classes by direction triples at their two ends',dict(counts))
    return counts


def split(bit,state):
    # Connect all three selected terminals to an extra trivalent vertex.
    # Its three-edge-connected class picks out precisely the centre(s).
    G = graph(mask(bit))
    P = ports(mask(bit))
    ext = {P[i]:i for i in map(int,state)}
    G.add_edges_from(('outside',p) for p in ext)
    big, = [c for c in nx.biconnected_components(G) if 'outside' in c]
    B = G.subgraph(big).copy()
    ours, = [c for c in groups(B) if 'outside' in c]
    B.remove_node('outside')
    return tuple(sorted(letters(B,p,ext.get(p)) for p in ours-{'outside'}))


def audit():
    cnt = depth_two()
    found = Counter()
    for types,n in cnt.items():
        # Existing groups of two are followed through 0, 1 and the first
        # two zeros of the constant tail. Later births can grow to at most 4.
        for b in [0,1,0,0]:
            types = tuple(x for s in types for x in split(b,s))
        assert set(types)=={'024'} and split(0,'024')==('024',)
        found[len(types)] += n
    assert found[8] == 128
    print('Direct edge cuts and outside-vertex tests recovered',found[8],'groups of eight.')


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Assertions must be enabled')
    audit()

"""Stress-test the reduced cubic graphs, independently of the tree proof."""
from itertools import combinations
from collections import Counter
import networkx as nx

def grow(G,centres,t):
    # Each entry gives the current vertex and its edge towards the last F.
    # Retain its old label as F. Neighbouring updates share a live label map.
    for _ in range(t):
        new={}
        for x,back in centres.items():
            a,b=sorted(set(G[x])-{back})
            e=max(G)+1
            G.remove_edges_from([(x,a),(x,b)])
            G.add_edges_from([(x,e),(x,e+1),(e,e+1),(a,e),(b,e+1)])
            new[e]=new[e+1]=x
        centres=new
    return G

def prism(zero,t):
    # Two expanding ends if the run starts with 0. Otherwise only one.
    return grow(nx.circular_ladder_graph(3),{0:3,3:0} if zero else {0:3},t)

def binary(double,t):
    if double:
        g=nx.circular_ladder_graph(3)
        return grow(g,{1:0,2:0,4:3,5:3},t-1)
    return grow(nx.complete_graph(4),{1:0,2:0},t-1)

def fake():
    g=prism(False,2)
    g.remove_edge(8,9)
    for x in [8,9]:
        g.add_edge(*list(g[x]))
        g.remove_node(x)
    return g

def marked(n):
    return n>=10 and (n-2)&(n-3)==0

def refine(g):
    # Cycle-space columns. Even incidence with every basis cycle recognises a
    # cut, so in a cubic 3-connected graph all 3-cuts are obtained by XOR.
    edges=[tuple(sorted(e)) for e in g.edges]
    tags=dict.fromkeys(edges,0)
    for j,cycle in enumerate(nx.cycle_basis(g)):
        for a,b in zip(cycle,cycle[1:]+cycle[:1]):
            tags[tuple(sorted((a,b)))]|=1<<j
    rev={tag:e for e,tag in tags.items()}
    assert len(rev)==len(tags) and 0 not in rev
    parts={e:[set(g)] for e in edges}
    for e,f in combinations(sorted(tags),2):
        h=rev.get(tags[e]^tags[f])
        if h is None or h<=f:continue
        cut=(e,f,h)
        if e[0] in f and e[0] in h:
            A={e[0]}
        elif e[1] in f and e[1] in h:
            A={e[1]}
        else:
            tmp=g.copy()
            tmp.remove_edges_from(cut)
            A=set(nx.node_connected_component(tmp,e[0]))
        for k in cut:
            parts[k]=[Y for X in parts[k] for Y in (X&A,X-A) if Y]
    return parts

def compressed(g,e,B):
    g=g.copy()
    g.remove_edge(*e)
    h=g.subgraph(B).copy()
    for piece in nx.connected_components(g.subgraph(set(g)-B)):
        edges=[w for x in piece for w in g[x] if w in B]
        assert len(edges)==2
        h.add_edge(*edges)
    assert all(h.degree[x]==3 for x in h)
    return h

def check():
    count=Counter()
    originals={2+2**(k+2):prism(True,k) for k in range(1,7)}
    for t in range(1,7):
        for name,g in [('ordinary single',binary(False,t)),('ordinary double',binary(True,t)),
                       ('paired prism',prism(True,t)),('single prism',prism(False,t))]:
            count['graphs']+=1
            assert all(d==3 for _,d in g.degree)
            if name=='paired prism':assert marked(len(g))
            else:assert not marked(len(g))
            for e,classes in refine(g).items():
                count['deletions']+=1
                for B in classes:
                    if marked(len(B)):
                        H=compressed(g,e,B)
                        # A mismatch in any invariant proves non-isomorphism.
                        # Avoid a large symmetry search on binary trees.
                        true=originals[len(B)]
                        def profile(F):
                            return Counter(sum(1 for v in F if t.get(v,0))
                                           for x,t in nx.all_pairs_shortest_path_length(F,cutoff=3))
                        if (sum(nx.triangles(H).values())==sum(nx.triangles(true).values())
                            and profile(H)==profile(true)):
                            def distances(F):
                                a=[x for x,t in nx.triangles(F).items() if t]
                                return Counter(d[y] for x in a for d in [nx.single_source_shortest_path_length(F,x)] for y in a)
                            assert distances(H)!=distances(true) or not nx.is_isomorphic(H,true)
                        count['false sizes']+=1
                        count[len(B)]+=1
    print('Individual-edge tests:',dict(count))
    assert count['false sizes']>0
    for title,H,want in [('genuine',originals[10],3),('damaged',fake(),2)]:
        c=sum(len(c)==4 for c in nx.simple_cycles(H,length_bound=4))
        assert c==want
        print(title,len(H),'junctions,',c,'quadrilaterals.')
    print('No false marker passed the graph test.')
if __name__=='__main__':
    if not __debug__: raise RuntimeError('Enable assertions.')
    check()

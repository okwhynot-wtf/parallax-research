"""Verify the signed linking forms using edge incidences and sparse arithmetic.
No floating-point geometry and no imports from the study archive.
"""
from collections import defaultdict, Counter
from fractions import Fraction
from itertools import pairwise
from routes import BASE, BIG, digits, mask, graph, nx, ROOT, json, ports
from compact import ANCHORS, INDEX, envelope


def fundamental(G):
    # A deterministic forest with one (oriented) fundamental cycle per chord.
    F=nx.Graph()
    F.add_nodes_from(G)
    for c in nx.connected_components(G):
        F.add_edges_from(nx.bfs_edges(G,min(c)))
    cycles = []
    for x,y in G.edges:
        if not F.has_edge(x,y):
            cycles.append(nx.shortest_path(F,x,y)+[x])
    assert len(cycles)==G.number_of_edges()-len(G)+nx.number_connected_components(G)
    return cycles


def incidences(cycles):
    edges=defaultdict(list)
    for i,c in enumerate(cycles):
        for u,v in pairwise(c):
            a,b=sorted([u,v])
            k,=[j for j in range(3) if a[j]!=b[j]]
            assert b[k]-a[k]==1
            edges[a,k].append((i,1 if a==u else -1))
    return edges


def matrix(A,B,k,sign):
    # Shift B by sign times a quarter in both screen directions.
    # For A horizontal, B vertical starts at (x,y-1) if sign is positive
    # and at (x+1,y) otherwise. Exchange x,y for a vertical A edge.
    rows=defaultdict(Counter)
    x,y=(k+1)%3,(k+2)%3
    lookup=defaultdict(list)
    for (p,a),terms in B.items():
        if a==k:
            continue
        q=list(p)
        if sign>0:
            q[a]+=1
        else:
            q[y if a==x else x]-=1
        lookup[q[x],q[y],a].append((q[k],terms))
    for (u,a),left in A.items():
        if a==k:
            continue
        b = y if a==x else x
        det = 1 if a==x else -1
        for height,right in lookup.get((u[x],u[y],b),()):
            assert height!=u[k]
            if height<u[k]:
                continue
            for i,s in left:
                for j,t in right:
                    rows[i][j]+=s*t*det
    return {i:{j:t for j,t in v.items() if t} for i,v in rows.items() if any(v.values())}


def rank(rows):
    basis={}
    for v in rows.values():
        r={j:Fraction(t) for j,t in v.items()}
        while r:
            j=min(r)
            if j not in basis:
                basis[j]={k:t/r[j] for k,t in r.items()}
                break
            c=r[j]
            for k,t in basis[j].items():
                r[k]=r.get(k,0)-t*c
                if not r[k]:
                    del r[k]
    return len(basis)


def test():
    summary={}
    for name,L in [('fixed',[digits(BASE,b) for b in (0,1)]),
                   ('compact',[mask(b) for b in (0,1)]),
                   ('envelope',[digits(BIG,b) for b in (0,1)]),
                   ('bend-fixed',[digits(set(ANCHORS)-set(INDEX),b) for b in (0,1)]),
                   ('bend-envelope',[envelope(b) for b in (0,1)])]:
        C=[fundamental(graph(M)) for M in L]
        A,B=map(incidences,C)
        v=matrix(A,B,2,1)
        for d in range(3):
            for s in [-1,1]:
                assert matrix(A,B,d,s)==v
        assert rank(v)==4
        info=dict(cycle_dimensions=list(map(len,C)),nonzeros=sum(map(len,v.values())),rank=rank(v))
        print(name,info,flush=True)
        if name=='compact':
            assert info['nonzeros']==4
            info['linked_pairs']=[(min(C[0][i]),min(C[1][j]),a) for i,row in v.items() for j,a in row.items()]
        if name=='envelope':
            assert all([len(graph(L[b])[p]) for p in ports(mask(b))]==[1,1,1,2,1,1] for b in [0,1])
        summary[name]=info
    (ROOT/'link-check.json').write_text(json.dumps(summary,indent=2)+'\n',encoding='utf-8')


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    test()

"""Finite checks for Memory Prism. No external files other than anchors.json."""
from collections import Counter
from itertools import combinations, product
from math import log
import json
import networkx as nx
from prism import (DIR,FRAME,OLD,TETRA,ANCHORS,D,P,ROOT,add,sub,copies,ports,
                   stream,example,decode_box,cylinder_box,marker,intrinsic_bits,read_stream)

PAIR=[''.join(s) for s in combinations('012345',2)]
NAMES=dict(zip('ABCDEFG',['013','015','024','135','234','245','345']))
CODE={s:name for name,s in NAMES.items()}
SEED=sorted(['034','035','124','125','024','025'])
EXTRA=['034','035','124','125','025','123']
TRI=sorted(set(CODE)|set(EXTRA))


def graph(S):
    S=set(S)
    G=nx.Graph()
    G.add_nodes_from(sorted(S))
    G.add_edges_from((p,add(p,d)) for p in sorted(S) for d in DIR[1::2] if add(p,d) in S)
    return G


def tag(H,v,stub=None):
    directions=[DIR.index(sub(x,v)) for x in H[v]]
    if stub is not None:
        directions.append(stub)
    assert len(directions)==len(set(directions))
    return ''.join(map(str,sorted(directions)))


def geometry():
    assert len(OLD)==153 and len(FRAME)==19 and len(ANCHORS)==172
    assert all(len(s)==688 for s in D)
    assert all(tuple(u%39 for u in add(x,t)) not in D[1] for x in D[0] for t in product((-1,0,1),repeat=3))
    for k in range(3):
        hist=lambda S:Counter(v[:k]+v[k+1:] for v in S)
        assert hist(D[0])==hist(D[1])
    differences=[Counter(sub(x,y) for x in S for y in S) for S in D]
    assert differences[0]==differences[1] and sum(differences[0].values())==688**2
    H=graph(FRAME)
    assert len(H)==19 and H.number_of_edges()==22
    assert sorted(tag(H,p) for p in H if H.degree[p]==3)==SEED
    assert all(H.degree[p] in (2,3) for p in H)
    h=H.copy()
    for p in H:
        if h.degree[p]==2:
            a,b=h[p]
            h.add_edge(a,b)
            h.remove_node(p)
    assert nx.is_isomorphic(h,nx.circular_ladder_graph(3)) and nx.node_connectivity(h)==3
    print('19 added anchors, triangular prism with 6 junctions. 688 cells per mask.')
    print('Equal plane histograms and all',688**2,'ordered displacement counts per colour.')
    print('Distinct displacement vectors',len(differences[0]),'component dimension',log(688,39))


def ring_pair():
    # The first ring lies in x=19. The second pierces its square once.
    A,B=[nx.cycle_basis(graph(S)) for S in D]
    def find(rings,lo,hi):
        V,=[c for c in rings if len(c)==16 and min(c)==lo and max(c)==hi]
        return V
    C=find(A,(19,19,12),(19,23,16))
    R=find(B,(17,21,10),(21,21,14))
    assert all(x==19 and (y in (19,23) or z in (12,16)) for x,y,z in C)
    assert all(y==21 and (x in (17,21) or z in (10,14)) for x,y,z in R)
    assert all(max(abs(a-b) for a,b in zip(p,q))>1 for p,q in product(C,R))
    print('Fixed link. x=19 square pierced at (19,21,14), opposite crossing outside.')
    return C,R


class Model:
    def __init__(self,b):
        self.b=b
        self.G=g=graph(D[b])
        assert nx.is_connected(g) and g.number_of_edges()==711
        assert all(0<=min(v) and max(v)<=38 and sum(c in (0,38) for c in v)<=1 for v in g)
        assert P[b]==ports(copies(OLD,b)) and len(set(P[b]))==6
        assert [g.degree[p] for p in P[b]]==[1,1,1,2,1,1]
        assert max(dict(g.degree).values())==4
        leaf=[(2,16,4),(2,16,19)][b]
        assert set(g[leaf])=={add(leaf,DIR[0])} and leaf not in P[b]
        for t in TETRA[b]:
            Q={add(p,t) for p in FRAME}
            assert [(p,q) for p in Q for q in g[p] if q not in Q]==[(add((5,17,7),t),add((5,16,7),t))]
        self.T=nx.Graph()
        self.blocks=list(nx.biconnected_components(g))
        cyclic=[]
        self.prisms=[]
        for j,B in enumerate(self.blocks):
            self.T.add_edges_from((p,j) for p in B)
            if len(B)>2:
                assert not any(B&c for c in cyclic)
                cyclic.append(B)
                if len(B)==19:
                    assert B in [{add(p,t) for p in FRAME} for t in TETRA[b]]
                    self.prisms.append(B)
                    continue
                H=g.subgraph(B)
                assert len(H)==16 and H.number_of_edges()==16
                for p in B:
                    if g.degree[p]==4:
                        assert tag(H,p)=='34' and tag(g,p)=='2345'
        assert len(cyclic)==12 and len(self.prisms)==4 and nx.is_tree(self.T)
        self.core_sets={}
        self.rows={s:self.inspect(s) for s in PAIR+TRI}
        assert tag(g,P[b][3])=='24'
        if b==0:
            assert P[b][3] not in self.core_sets['24']
        assert not self.core_sets['34']&self.core_sets['25']
        assert set().union(*(set(x['born']) for x in self.rows.values()))=={'AD','EF','EG','FG'}
        assert {s for s in TRI if self.rows[s]['centre']=='split'}==[{'013','034','035'},{'034','234','345'}][b]
        print('Mask',b,'711 contacts, rank 24. 8 rings, 4 prisms and 28 port cores checked.')

    def inspect(self,s):
        selected={P[self.b][i]:i for i in map(int,s)}
        path=set().union(*(set(nx.shortest_path(self.T,u,v)) for u,v in combinations(selected,2)))
        tree=self.T.subgraph(path)
        H=nx.Graph()
        rings=[]
        for k in path:
            if isinstance(k,int):
                B=self.blocks[k]
                assert len(B) in (2,16)
                H.add_edges_from(self.G.subgraph(B).edges)
                if len(B)==16:
                    rings.append(k)
        assert set(H).isdisjoint(set().union(*self.prisms))
        self.core_sets[s]=set(H)
        labels={v:tag(H,v,selected.get(v)) for v in H}
        assert set(labels.values())<=set(PAIR+TRI)
        three={v for v,t in labels.items() if len(t)==3}
        used=set()
        born=[]
        centres=[]
        for k in rings:
            att=set(tree[k])
            assert att==three&self.blocks[k] and not att&used
            used.update(att)
            mark=''.join(sorted(CODE[labels[p]] for p in att))
            if len(att)==2:
                assert mark in ('AD','EF','EG','FG')
                born.append(mark)
            else:
                assert mark=='EFG'
                # Check the leg positions used to draw the two trees.
                at={CODE[labels[p]]:p for p in att}
                if s!='013':
                    v=P[self.b][5 if s=='035' else 4]
                    assert nx.shortest_path(self.T,k,v)[1]==at['F']
                ring=self.G.subgraph(self.blocks[k])
                for name in 'EG':
                    prev=at[name]
                    p=add(prev,DIR[4])
                    assert p in ring[prev]
                    while p not in att:
                        next_p,=set(ring[p])-{prev}
                        prev,p=p,next_p
                    assert p==at['F']
                centres.append('split')
        for v in three-used:
            assert all(0<x<38 for x in v) and labels[v] in ['015','024','123']
            centres.append(labels[v])
        assert len(centres)==len(s)-2
        assert H.number_of_edges()-len(H)+1==len(rings)
        return dict(centre=centres[0] if centres else None,born=sorted(born),directions=dict(Counter(labels.values())))


def evolve(types,bits,models):
    row=Counter(types)
    for b in bits:
        out=Counter()
        for s,n in row.items():
            c=models[int(b)].rows[s]['centre']
            if c=='split':
                for t in ('234','245','345'):
                    out[t]+=n
            else:
                out[c]+=n
        row=out
    return row


def read_sizes(w,M):
    # w is a finite code prefix ending with a delimiter. Only fully
    # terminated runs are queried. Ignore unfinished groups on the right.
    sizes=set()
    for d in range(1,len(w)-1):
        if w[d]!=0:
            continue
        stop=w.index(0,d+1)
        counts=evolve(SEED,w[d:stop+1],M)
        assert set(counts)<={'015','024','123'}
        sizes.add(sum(counts.values()))
    return sizes


def arithmetic(M):
    for s in ['015','024','123']:
        assert all(m.rows[s]['centre'] in ['015','024','123'] for m in M)
    for n in range(101):
        assert sum(evolve(SEED,'0'+'1'*n+'0',M).values())==marker(n)
        if n:
            assert sum(evolve(SEED,'1'*n+'0',M).values())==4+2**(n+1)
        for seed in ['AD','EF','FG','EG']:
            a=[NAMES[t] for t in seed]
            count=sum(evolve(a,'1'*n+'0' if n else '00',M).values())
            assert count==({'AD':2 if n else 4,'EF':2**(n+1),'FG':2**(n+1),'EG':2**(n+2)-2}[seed])
            assert sum(evolve(a,'0'+'1'*n+'0',M).values())==(2**(n+2) if seed=='AD' else 2)
    print('All ordinary seed families and prism formulae checked through 100 consecutive ones.')


def messages(M):
    n=0
    for size in range(1,8):
        for s in map(''.join,product('01',repeat=size)):
            w=list(stream(s))+[0]
            assert read_stream(w)==s
            assert intrinsic_bits(read_sizes(w,M),size)==s
            n+=1
    print('Read all',n,'nonempty messages through 7 bits from the computed prism sizes.')
    sample='10110100'
    assert example(sample)==sample
    print('Coordinate decoder read',sample,'from rational bounds spanning',len(list(stream(sample)))+1,'levels.')
    # A common contact on every edge, with a genuine continuation of a
    # coded word on each side. Use closed rational boxes enclosing it.
    total=0
    for b,m in enumerate(M):
        w=list(stream(str(b)+'101001'))[:17]
        for p,q in m.G.edges:
            i=DIR.index(sub(q,p))
            sides=[cylinder_box([a]+[P[c][d] for c in w[1:]]) for a,d in [(p,i),(q,i^1)]]
            bounds=[(max(x[0],y[0]),min(x[1],y[1])) for x,y in zip(*sides)]
            assert sum(lo==hi for lo,hi in bounds)==1
            assert decode_box(bounds,16)==w[:16]
            total+=1
    print('All',total,'two-address contacts passed a 16-digit interval decode.')
    return sample


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    geometry()
    M=[Model(i) for i in [0,1]]
    loops=ring_pair()
    arithmetic(M)
    msg=messages(M)
    record=dict(base=39,positions=[sorted(v) for v in D],directions=DIR,ports=P,frame=sorted(FRAME),
                loops=loops,models=[m.rows for m in M],message=msg,prefix=list(stream(msg)),
                matching_sizes=sorted(read_sizes(list(stream(msg))+[0],M)))
    (ROOT/'certificate.json').write_text(json.dumps(record,indent=1)+'\n',encoding='utf8')
    print('PASS. See Memory-Prism.pdf for the separate argument at infinite depth.')

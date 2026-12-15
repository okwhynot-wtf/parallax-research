"""Build the complete one-step replacements, including split four-way cells."""
from pathlib import Path
import sys
from itertools import product, permutations, combinations, pairwise
from collections import Counter,defaultdict
import json
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'reference'))
from compact import graph,mask,ports,letters,DIR,sub,add,nx

# Digits name outward directions. The extra port 's' runs to a sibling half.
PAIRS=[''.join(p) for p in combinations('012345',2)]
TRIPLES=['013','015','024','123','135','234','245','345']
HALVES=['03s','12s','25s','34s']
THREE=TRIPLES+HALVES
SPLIT={'0123':['03','12'],'2345':['25','34']}
def cut_edges(b):
    return {'0123':((19+15*b,26,28),(19+15*b,25,28)),
            '2345':((25,19+15*b,24),(25,19+15*b,23))}


def direction(p,q):
    return str(DIR.index(sub(q,p)))


def patch(b,s):
    S=mask(b)
    g=graph(S)
    P=ports(S)
    stubs={d:(P[int(d)],d) for d in s if d!='s'}
    if s in HALVES:
        full,=[a for a,L in SPLIT.items() if s[:2] in L]
        u,v=cut_edges(b)[full]
        if s[:2]==SPLIT[full][1]:
            u,v=v,u
        assert g.has_edge(u,v) and g.degree[u]==g.degree[v]==2
        g.remove_edge(u,v)
        side=nx.node_connected_component(g,u)
        assert v not in side and all((P[int(i)] in side)==(i in s) for i in full)
        g=g.subgraph(side).copy()
        stubs['s']=(u,direction(u,v))
    # Give external terminals temporary vertex names, then split each four.
    H=nx.Graph()
    local={p:{} for p in g}
    for p,q in g.edges:
        local[p][q]=direction(p,q)
        local[q][p]=direction(q,p)
    for name,(p,d) in stubs.items():
        local[p][name]=d
    which={}
    types={}
    legs={}
    for p,nb in local.items():
        key=''.join(sorted(nb.values()))
        assert len(set(key))==len(nb)
        if len(nb)==4:
            left,right=SPLIT[key]
            for part in [left,right]:
                types[p,part]=part+'s'
                for q,d in nb.items():
                    if d in part:
                        which[p,q]=(p,part)
            A,B=(p,left),(p,right)
            H.add_edge(A,B)
            legs[A,B]=legs[B,A]='s'
        else:
            types[p]=key
            for q in nb:
                which[p,q]=p
    for p,nb in local.items():
        for q,d in nb.items():
            a=which[p,q]
            y=q if isinstance(q,str) else which[q,p]
            H.add_edge(a,y)
            legs[a,y]=d
    assert nx.is_connected(H) and max(dict(H.degree).values())<=3
    assert all((len(t)<3 or t in THREE) and H.degree[x]==len(t) for x,t in types.items())
    assert set(H)==set(types)|set(s)
    assert all(H.degree[d]==1 for d in s)
    # Contract every disjoint ring, retaining original ends of all bridges.
    T=nx.Graph()
    node={p:p for p in H}
    rings={}
    for B in nx.biconnected_components(H):
        if len(B)==2:
            continue
        assert len(B)==16 and H.subgraph(B).number_of_edges()==len(B)
        k=len(rings)
        rings[k]=B
        for p in B:
            assert node[p]==p
            node[p]=k
    port={}
    for u,v in H.edges:
        a,c=node[u],node[v]
        if a==c:
            continue
        assert not T.has_edge(a,c)
        T.add_edge(a,c)
        port[a,c]=(u,v)
        port[c,a]=(v,u)
    assert nx.is_tree(T)
    assert all(2<=T.degree[r]<=3 for r in rings)
    return H,types,legs,T,rings,port


class Piece:
    def __init__(self,b,s):
        self.bit=b
        self.s=s
        self.H,self.ty,self.leg,self.T,self.r,self.port=patch(b,s)
        self.labels={k:tuple(sorted(self.name(k,u) for u in self.T[k])) for k in self.r}
        self.meet=None
        if len(s)==3:
            paths=[set(nx.shortest_path(self.T,x,y)) for x,y in combinations(s,2)]
            self.meet,=set.intersection(*paths)

    def name(self,k,u):
        return self.ty[self.port[k,u][0]]

    def path(self,x,y):
        return nx.shortest_path(self.T,x,y)

    def line(self,x,y):
        L=self.path(x,y)
        events=[]
        pairs=[]
        threes=[]
        for a,k,c in zip(L,L[1:],L[2:]):
            if k in self.r:
                events.append((self.name(k,a),self.name(k,c)))
            elif self.T.degree[k]==3:
                threes.append(self.ty[k])
            else:
                assert self.T.degree[k]==2
                pairs.append(self.leg[k,self.port[k,a][1]]+self.leg[k,self.port[k,c][1]])
        return pairs,threes,events

    def center(self):
        k=self.meet
        if k in self.r:
            outgoing={}
            for d in self.s:
                p=self.path(k,d)[1]
                outgoing[d]=self.name(k,p)
            return outgoing
        return self.ty[k]


def models():
    return [{s:Piece(b,s) for s in PAIRS+THREE} for b in [0,1]]


if __name__=='__main__':
    M=models()
    for b in [0,1]:
        for s in THREE:
            p=M[b][s]
            print(b,s,p.center(),{d:len(p.path(d,p.meet))-2 for d in s})
        print({tag for p in M[b].values() for tag in p.labels.values()})
        print({t for s,p in M[b].items() if len(s)==2 for t in p.line(*s)[2]})

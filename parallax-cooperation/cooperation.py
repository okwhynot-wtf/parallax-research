"""One-bit exchange on the Memory Prism. Generate and verify finite geometry and rates."""
from pathlib import Path
from itertools import product,combinations,cycle,islice
from collections import Counter
from fractions import Fraction as F
from math import log,log10,exp
import numpy as np
import networkx as nx
import csv,json
from reference.prism import D,P,DIR,add,sub,stream
ROOT=Path(__file__).resolve().parent
MASKS=tuple(tuple(sorted(d)) for d in D)
A=F(688,5)
Z=F(1,24)
LO=F(11734861507114,10**11)
HI=F(11734861507115,10**11)
LAM=float((LO+HI)/2)
raw=json.loads((ROOT/'reference'/'cuts.json').read_text())
T,V=zip(*[(np.asarray(v['T'],dtype=object),np.asarray(v['v'],dtype=object)) for v in raw])

class Mask:
    def __init__(self,b):
        self.points=p=MASKS[b]
        index={v:i for i,v in enumerate(p)}
        self.edges=e=[(i,index[add(v,d)]) for i,v in enumerate(p) for d in DIR[1::2] if add(v,d) in index]
        self.ports=[index[v] for v in P[b]]
        self.direction=[DIR.index(sub(p[j],p[i])) for i,j in e]
        self.inc=inc=[[] for v in p]
        for k,(i,j) in enumerate(e):
            inc[i].append(k)
            inc[j].append(k)
        self.sides=sorted(pair for row in inc for pair in combinations(row,2))
        self.near=near=[[] for _ in e]
        for u,v in self.sides:
            near[u].append(v)
            near[v].append(u)
        self.portsides=[inc[i] for i in self.ports]
        self.graph=nx.Graph(e)
        assert len(p)==688 and len(e)==711 and len(self.sides)==826
        assert nx.is_connected(self.graph) and nx.is_connected(nx.Graph(self.sides))
        assert list(map(len,self.portsides))==[1,1,1,2,1,1]
        assert len(set(sum(self.portsides,[])))==7
        self.opening=self.edge((19+15*b,19+15*b,16+15*b),(19+15*b,19+15*b,17+15*b))
        self.donor=self.edge((19+15*b,19+15*b,16+15*b),(19+15*b,20+15*b,16+15*b))

    def edge(self,x,y):
        return self.edges.index(tuple(sorted([self.points.index(x),self.points.index(y)])))

    def vertical(self,child):
        for k,(i,j) in enumerate(self.edges):
            r=self.direction[k]
            for v,d in [(i,r),(j,r^1)]:
                for m in child.portsides[d]:
                    yield k,v,m

    def clusters(self,missing):
        G=self.graph.copy()
        G.remove_edges_from(self.edges[i] for i in missing)
        return sorted(nx.connected_components(G),key=len,reverse=True)

M=Mask(0),Mask(1)

def check_neighbours():
    for parent,child in product((0,1),repeat=2):
        B,C=M[parent],M[child]
        down=Counter()
        targets=set()
        for j,v,k in B.vertical(C):
            down[j]+=1
            assert (v,k) not in targets
            targets.add((v,k))
            # In the fine address, the matched child is an endpoint of k.
            x,y=B.edges[j]
            d=B.direction[j]^(v==y)
            assert v in (x,y) and C.ports[d] in C.edges[k]
        assert set(down.values())=={2,3}
        hist=Counter()
        for j,(x,y) in enumerate(B.edges):
            up=int(x in B.ports)+int(y in B.ports)
            assert up<=1
            hist[len(B.near[j])+up+down[j]]+=1
        assert max(hist)==7
        print(f'Labels {parent}{child}: {len(targets)} vertical links, degree upper counts {dict(sorted(hist.items()))}.')
    for b,B in enumerate(M):
        bridges={tuple(sorted(e)) for e in nx.bridges(B.graph)}
        choices={}
        for j,e in enumerate(B.edges):
            if e not in bridges:continue
            for k in B.near[j]:
                if B.edges[k] not in bridges:choices[j,k]=min(map(len,B.clusters([j])))
        assert len(bridges)==495 and len(choices)==48
        u,v=B.opening,B.donor
        assert choices[u,v]==max(choices.values())==236
        assert list(map(len,B.clusters([u])))==[452,236]
        assert list(map(len,B.clusters([v])))==[688]
        print('Mask',b,'has 495 bridges, 48 directed repairs of a lone bridge loss.')
        print('Selected join',u,'takes the working state of join',v,'to reconnect 452 and 236.')

def rate(i,j,a):
    # Rate for moving a vacancy from depth i to depth j.
    if j==i:return F(1,14)
    assert abs(j-i)==1
    return (a if i>j else 1)/(7*(1+a))

def check_balance():
    # Exhaust all binary states on a connected patch of two incident levels.
    # Site 0 is the bridge. Keep the complete first neighbour set, then
    # expand by one site in a finer cell. Use the actual induced graph.
    B,C=M[1],M[0]
    graph=nx.Graph()
    graph.add_edges_from(((-1,i),(-1,j)) for i,j in B.sides)
    for j,v,k in B.vertical(C):graph.add_edge((-1,j),(v,k))
    for v in B.edges[B.opening]:
        graph.add_edges_from(((v,j),(v,k)) for j,k in C.sides)
    origin=(-1,B.opening)
    nodes=[origin]+sorted(graph[origin])
    for x in nodes[1:]:
        if x[0]!=-1:nodes.extend(sorted(set(graph[x])-set(nodes))[:2])
        if len(nodes)>=10:break
    nodes=nodes[:10]
    edges=[(nodes.index(x),nodes.index(y)) for x,y in graph.subgraph(nodes).edges]
    levels=[1+int(i>=0) for i,_ in nodes]
    assert len(nodes)>=7 and nx.is_connected(graph.subgraph(nodes))
    print('Induced graph',len(nodes),'sites',len(edges),'exchange links.')
    total=0
    for a in (F(1),F(688,6),A,F(688)):
        for i in range(1,21):
            assert rate(i,i+1,a)*Z/a**(i-1)==rate(i+1,i,a)*Z/a**i
        weights={s:Z**sum(s)/a**sum((j-1)*x for x,j in zip(s,levels)) for s in product([0,1],repeat=len(nodes))}
        for s,w in weights.items():
            for x,y in edges:
                if s[x]==s[y]:continue
                if not s[x]:x,y=y,x
                v=list(s)
                v[x],v[y]=0,1
                t=tuple(v)
                assert sum(t)==sum(s)
                assert w*rate(levels[x],levels[y],a)==weights[t]*rate(levels[y],levels[x],a)
                total+=1
    print(total,'directed transitions tested with exact rational detailed balance.')

def scale_test():
    # Two distinct port points in a cell are in their matched 1/39 cubes.
    # Independent tail choices can move an index difference by at most 1.
    rows=[]
    for Q in P:
        for x,y in combinations(Q,2):
            dif=[abs(a-b) for a,b in zip(x,y)]
            rows.append((sum(max(0,d-1)**2 for d in dif),sum((d+1)**2 for d in dif)))
    lower=min(a for a,b in rows)
    upper=max(b for a,b in rows)
    assert (lower,upper)==(481,1593)
    # At a site the smallest true distance is to a finer neighbour.
    # Distort each distance by any factor between 5/9 and 9/5.
    # Ratios can change by a further factor (9/5)^2 either way.
    for gap,lo,hi in [(0,0,6),(1,6,240),(2,240,None)]:
        ratio_squared=F(39**(2*gap))
        r_min=ratio_squared*F(lower,upper)*F(5,9)**4
        r_max=ratio_squared*F(upper,lower)*F(9,5)**4
        assert lo**2<r_min and (hi is None or r_max<hi**2)
        print('Separation band',gap,'ratio range',max(1,float(r_min)**.5),float(r_max)**.5)
    print('All 30 port distances and three noisy ratio bands certified.')

def pressure():
    u=np.ones(31,dtype=object)@np.linalg.matrix_power(T[1],15)
    assert all(LO*x<y<HI*x for x,y in zip(u,u@T[1]))
    assert 5*HI<688<6*LO
    print('lambda in',float(LO),float(HI),'  critical growth',688/LAM)
    print('Critical finer-to-coarser assignment probability',LAM/(1+LAM))
    print('a =',float(A),'  odds prefactor z =',float(Z))
    print('7-neighbour incident attempt limit per join = 1.')
    with (ROOT/'levels.csv').open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['level','mask','x_essential','log10_expected_down_a_688_over_5','log10_expected_down_a_688_over_6','log10_expected_down_total_a_688_over_5','log10_expected_down_total_a_688_over_6'])
        x=np.asarray([int(bool(i&1)!=bool(i&2)) for i in range(1,32)],dtype=object)
        for n,b in enumerate(islice(stream(cycle('10110100')),1_200),1):
            count=x@V[b]
            row=[n,b,count]
            for pop in (count,711*688**(n-1)):
                for g in [5,6]:
                    p=Z/(Z+F(688,g)**(n-1))
                    row.append(log10(pop*p.numerator)-log10(p.denominator))
            w.writerow(row)
            if n in (1,2,20,100,400,1200):print(n,'log10 expected newly broken x-pivotal joins:',*(round(v,5) for v in row[3:5]))
            x=x@T[b]

if __name__=='__main__':
    if not __debug__: raise RuntimeError('Run with assertions enabled.')
    check_neighbours()
    scale_test()
    check_balance()
    pressure()

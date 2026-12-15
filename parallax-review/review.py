"""Independent checks from the supplied archives. Python 3.10+ and NetworkX.
Read-only on both archives. No code from the archives is loaded or executed.
Run python review.py [directory containing the two original zip files].
"""
from collections import Counter
from pathlib import Path
from zipfile import ZipFile
from itertools import combinations,product
from fractions import Fraction
from math import prod
import sys,json,hashlib
import networkx as nx

folder=Path(sys.argv[1]) if len(sys.argv)>1 else Path.home()/'Downloads'
with ZipFile(folder/'Parallax-Codex-Handover-v2.zip') as z:
    def get(name):return z.read('Parallax-Codex-Handover-v2/'+name)
    raw=get('visual/parallax-data.json')
    reference=json.loads(get('reference/homeomorphism_2/root_flow_screen.json'))
    pruned=json.loads(get('reference/package/certificate_pruned.json'))
    portproof=json.loads(get('reference/topology/invariants_port_certificate.json'))
with ZipFile(folder/'Stochastic-Parallax-Study.zip') as z:
    assert z.read('stochastic/canonical.json')==raw
    cert=json.loads(z.read('stochastic/certificate.json'))
assert hashlib.sha256(raw).hexdigest()==cert['canonicalSHA256']
data=json.loads(raw)
masks=[set(map(tuple,M)) for M in data['masks']]
assert masks==[set(map(tuple,M)) for M in pruned['masks']]
dirs=[tuple(s*int(i==a) for i in range(3)) for a in range(3) for s in (-1,1)]
def add(p,q):return tuple(x+y for x,y in zip(p,q))
def sub(p,q):return tuple(x-y for x,y in zip(p,q))
def inner(p):return all(0<x<38 for x in p)
def graph(S):
    g=nx.Graph()
    g.add_nodes_from(sorted(S))
    g.add_edges_from((v,add(v,e)) for v in sorted(S) for e in dirs[1::2] if add(v,e) in S)
    return g
def ports(S):
    ans=[]
    for axis in range(3):
        e=tuple(38*int(j==axis) for j in range(3))
        low,=[p for p in S if p[axis]==0 and add(p,e) in S]
        ans.extend((low,add(low,e)))
    return ans
def sep(A,B):
    return not any(tuple((x+y)%39 for x,y in zip(v,t)) in B
                   for v in A for t in product((-1,0,1),repeat=3))

moves=[{tuple(m['parent']):(tuple(m['old']),list(map(tuple,m['options']))) for m in L} for L in cert['moves']]
core=[M-{a for a,O in T.values()} for M,T in zip(masks,moves)]
env=[C.union(*(O for a,O in T.values())) for C,T in zip(core,moves)]
graphs=[graph(M) for M in masks]
P=[ports(M) for M in masks]
loops=[list(map(tuple,L)) for L in data['linkingGuides']['loops']]
def check():
    assert sep(*env)
    for i in [0,1]:
        M,T,C,E,g=masks[i],moves[i],core[i],env[i],graphs[i]
        assert len(M)==612 and len(C)==587 and len(T)==len(cert['moves'][i])==25
        assert g.number_of_edges()==619 and nx.is_connected(graph(C))
        assert set(loops[i])<=C and all(g.has_edge(u,v) for u,v in zip(loops[i],loops[i][1:]+loops[i][:1]))
        assert len(loops[i])==len(set(loops[i]))==g.subgraph(loops[i]).number_of_edges()==16
        assert all(sum(v in (0,38) for v in p)<2 for p in E)
        assert all(all(0<=v<=38 for v in p) for p in E)
        assert ports(E)==P[i]==ports(C)
        assert len(E)==len(C)+sum(len(O) for a,O in T.values())
        full=graph(E)
        for v,(a,O) in T.items():
            assert a in O and a in M and v in C
            assert all(inner(p) and set(full[p])=={v} for p in O)
        assert max(dict(g.degree()).values())<=4
        assert [g.degree(p) for p in P[i]]==[1,1,1,2,1,1]
        assert set(P[i]).isdisjoint(T)
        assert {sub(v,P[i][3]) for v in g[P[i][3]]}=={dirs[2],dirs[4]}
        assert prod(len(O) for a,O in T.values())==cert['configurations'][i]
        assert sum(inner(v) and g.degree(v)==1 for v in g)==28
        print('Mask',i,'envelope',len(E),'local choices',cert['configurations'][i])
    assert Counter(sub(p,q) for p,q in product(masks[0],repeat=2))==Counter(sub(p,q) for p,q in product(masks[1],repeat=2))
    for j in range(3):
        assert Counter(p[:j]+p[j+1:] for p in masks[0])==Counter(p[:j]+p[j+1:] for p in masks[1])
    m=moves[0][(1,16,4)]
    assert m[0]==(2,16,4) and (1,15,4) in m[1]
    assert sum(v[1:]==(15,4) for v in masks[0])==0

states=[(c,tuple(i for i in d if i not in c))
        for k in (3,4) for d in combinations(range(6),k)
        for j in range(2,k) for c in combinations(d,j)]
sid={s:i for i,s in enumerate(states)}
def transitions(i):
    """Only the direction towards a leaf of the *selected parent* can vary.
    Keep a leaf's old name in the graph even after moving it. The annular
    components and capacities for each old graph vertex are unchanged.
    """
    g=graphs[i];ports_i=P[i];fixed=set();extended=set();before=0
    for v in g:
        if g.degree(v)+int(v in ports_i)<3:continue
        G=g.copy();G.remove_node(v)
        groups=list(nx.connected_components(G))
        group={u:k for k,A in enumerate(groups) for u in A}
        old,opt=moves[i].get(v,(None,[None]))
        assert old==opt[0]
        changes=[{u:dirs.index(sub(t if u==old else u,v)) for u in g[v]} for t in opt]
        for index,(c,t) in enumerate(states):
            if len(g[v])+int(any(ports_i[r]==v for r in c+t))<3:continue
            inheritC=set(r for r in c if ports_i[r]==v)
            inheritT=set(r for r in t if ports_i[r]==v)
            C={group[ports_i[r]] for r in c if r not in inheritC}
            T={group[ports_i[r]] for r in t if r not in inheritT}
            if C&T:continue
            free=sorted(set(range(len(groups)))-C-T)
            for bits in product((False,True),repeat=len(free)):
                blue=C|{k for bit,k in zip(bits,free) if bit}
                exits=[u for u in g[v] if group[u] in blue]
                other=[u for u in g[v] if group[u] not in blue]
                if len(exits)+len(inheritC)<2 or not(other or inheritT):continue
                before+=1
                # Compute a unit-edge maximum flow, including inherited contacts.
                source='out';sink='in'
                H=nx.Graph(G.edges)
                H.add_nodes_from([source,sink])
                H.add_edges_from((source,ports_i[r]) for r in c if r not in inheritC)
                H.add_edges_from((u,sink) for u in exits)
                if inheritC:H.add_edge(source,sink)
                nx.set_edge_attributes(H,1,'capacity')
                good=nx.maximum_flow_value(H,source,sink,flow_func=nx.algorithms.flow.edmonds_karp)>=2
                # Independent edge version of Menger's test, by bridge blocks.
                blocks=nx.Graph(H)
                blocks.remove_edges_from(list(nx.bridges(H)))
                assert nx.has_path(blocks,source,sink)==good
                if not good:continue
                renewal=len(set(group[u] for u in exits))<len(exits)
                for k,orient in enumerate(changes):
                    state=tuple(sorted(inheritC|{orient[u] for u in exits})),tuple(sorted(inheritT|{orient[u] for u in other}))
                    e=(index,sid[state],v,renewal)
                    if not k:fixed.add(e)
                    extended.add(e)
    supplied={(e['source'],e['target'],tuple(e['digit']),e['renewal']) for e in reference[i]['transitions']}
    assert fixed==supplied and len(fixed)==190
    print('Transitions',i,'pre-flow',before,'canonical',len(fixed),'all options',len(extended))
    return fixed,extended
def inspect(screens):
    edges=[(i,*e) for i,q in enumerate(screens) for e in q]
    U=nx.DiGraph()
    U.add_nodes_from(range(len(states)))
    U.add_edges_from((s,t) for i,s,t,v,r in edges)
    found=[]
    for block in nx.strongly_connected_components(U):
        inside=sorted(e for e in edges if e[1] in block and e[2] in block)
        if any(e[-1] for e in inside):
            print('Renewal SCC',sorted(block),len(inside),'internal transitions',inside[:12])
            found.extend(inside)
    return sorted(found)

def geometry_checks():
    # Port criteria are stable under every leaf move.
    g=graphs[0].copy()
    u,v=(19,33,28),(19,34,28)
    assert {u,v}<=core[0]
    g.remove_edge(u,v)
    branch=nx.node_connected_component(g,P[0][3])
    assert len(branch)==106 and branch.isdisjoint([P[0][2],P[0][4]])
    q=P[1][3]
    assert q==(19,38,16)
    a,b=add(q,dirs[2]),add(q,dirs[4])
    paths=[list(map(tuple,portproof['one'][k])) for k in ('left_path','right_path','outside_cycle_path')]
    full=graph(env[1])
    for route,ends in zip(paths,[(P[1][2],a),(P[1][4],b),(a,b)]):
        assert len(route)==len(set(route)) and set(route)<=core[1] and q not in route
        assert (route[0],route[-1])==ends and nx.is_path(full,route)
    L,R,O=map(set,paths)
    assert not L&R and all(not set(full[p])&R for p in L)
    assert set(full[q])&L=={a} and set(full[q])&R=={b}
    assert len(O)==15 and set(full[q])=={a,b}
    leaf=(4,17,16);parent=(4,16,16)
    assert leaf in core[1] and inner(leaf) and set(full[leaf])=={parent}
    port=tuple(Fraction(j,38) for j in q)
    x=tuple(t/39 for t in add(parent,port))
    assert x==(Fraction(3,26),Fraction(17,39),Fraction(8,19))
    print('Fixed attachment',tuple(map(str,x)), 'port routes',list(map(len,paths)))
    assert set(loops[0])=={(19,y,z) for y in range(19,24) for z in range(12,17) if y in (19,23) or z in (12,16)}
    assert set(loops[1])=={(x,21,z) for x in range(17,22) for z in range(10,15) if x in (17,21) or z in (10,14)}
    assert {v for v in loops[1] if v[0]==19}=={(19,21,10),(19,21,14)}
    assert all(sub(x,y) in dirs for loop in loops for x,y in zip(loop,loop[1:]+loop[:1]))

def evaluate():
    check();geometry_checks()
    screens=list(zip(*map(transitions,[0,1])))
    base,mobile=map(inspect,screens)
    first=[(1,49,49,(19,38,16),True)]
    assert base==first+[(1,203,203,(19,34,16),True)]
    assert mobile==first+[(1,a,b,(19,34,16),True) for a,b in product([153,193,203],repeat=2)]
    assert list(map(len,screens[1]))==[350,350]
    print('PASS. Every recurrent renewal component uses only 1.')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Run with assertions enabled')
    evaluate()

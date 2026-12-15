"""A different base-39 prototype. These are corner changes, outside the leaf menus."""
from review import (masks,dirs,graphs,sub,add,P,inner,graph,loops,ports,sep,product,
                    nx,geometry_checks,portproof,Fraction)
from itertools import combinations
from shadows import images,same_differences
import json
from pathlib import Path

B=[{p for p in product((0,15),repeat=3) if sum(p)//15%2==i} for i in [0,1]]
G=set.intersection(*({sub(p,t) for p in masks[i]} for i in [0,1] for t in B[i]))
def summed(S,bit):return {add(g,b) for g in S for b in B[bit]}
def bend_list():
    corners=[]
    for a in sorted(G):
        legs=sorted(add(a,d) for d in dirs if add(a,d) in G)
        if len(legs)!=2:continue
        b=sub(add(*legs),a)
        if a==b or b in G or not all(0<x<23 for x in b):continue
        if not all(all(graphs[i].degree[add(p,t)]==2 and add(p,t) not in P[i]
                       for p in [a]+legs) and add(a,t) not in loops[i]
                   for i in [0,1] for t in B[i]):continue
        if not all({add(add(b,t),d) for d in dirs}&masks[i]=={add(u,t) for u in legs}
                   for i in [0,1] for t in B[i]):continue
        if not sep(*(summed(G|{b},i) for i in (0,1))):continue
        corners.append((a,b,legs))
    return corners

def edge_map_check(S,records,bit):
    # All potential new digits together, tested as one envelope.
    E=graph(S)
    originals=masks[bit];g=graphs[bit]
    assert len(S)==672 and ports(S)==P[bit]
    assert all(0<=min(p) and max(p)<=38 and sum(v in (0,38) for v in p)<=1 for p in S)
    assert nx.is_connected(g)
    old={};altered=set()
    for a,b,legs in records:
        for t in B[bit]:
            u,v=add(a,t),add(b,t)
            feet={add(p,t) for p in legs}
            assert u in originals and v not in originals and inner(u) and inner(v)
            assert set(E[u])==set(E[v])==feet
            assert all(g.degree[x]==2 for x in {u}|feet)
            assert not altered&({u,v}|feet)
            altered.update({u,v}|feet)
            old[u]=v
    assert len(old)==len(set(old.values()))==60
    assert not altered&set(P[bit])
    assert not set(old)&set(loops[bit])
    assert all(inner(q) for q in altered)
    assert {v for v in originals if not inner(v)}=={v for v in S if not inner(v)}
    assert set(P[bit]).isdisjoint(old)
    assert not set(old)&{(19,33,28),(19,34,28),(4,16,16),(4,17,16)}
    assert all(set(g[p])==set(E[p]) for p in originals-altered)
    assert set(loops[bit])<=originals and E.subgraph(loops[bit]).number_of_edges()==16
    # Extreme case with every switch on.
    H=graph(S-set(old))
    assert set(H)=={old.get(v,v) for v in g}
    assert all(set(H[old.get(v,v)])=={old.get(u,u) for u in g[v]} for v in g)
    if bit==1:
        assert set(E[(4,17,16)])=={(4,16,16)}
        for name in ['left_path','right_path','outside_cycle_path']:
            assert nx.is_path(H,[old.get(p,p) for p in map(tuple,portproof['one'][name])])
    return old

def verify():
    assert len(G)==153 and all(summed(G,k)==masks[k] for k in (0,1))
    assert B[1]=={sub((15,15,15),t) for t in B[0]}
    assert images(B[0])==images(B[1]) and same_differences(*B)
    geometry_checks()
    corners=bend_list()
    print('Candidate bends',len(corners))
    assert len(corners)==15
    envelope=G|{b for a,b,_ in corners}
    assert len(envelope)==168
    full=[summed(envelope,i) for i in (0,1)]
    assert sep(*full)
    f=[edge_map_check(full[i],corners,i) for i in (0,1)]
    moved=[e-set(table) for e,table in zip(full,f)]
    assert images(moved[0])==images(moved[1]) and same_differences(*moved)
    assert images(masks[0])!=images(moved[0])
    print('PASS. 15 independent switches, 32768 local patterns per shared anchor, 612 positions per label.')
    print('Envelopes',list(map(len,full)), 'all-on projection and displacement tests passed.')
    d=dict(base=39,anchors=sorted(G),tetrahedra=list(map(sorted,B)),bends=[
        dict(old=a,new=b,neighbours=legs) for a,b,legs in corners])
    (Path(__file__).with_name('bends.json')).write_text(json.dumps(d,indent=2)+'\n',encoding='utf-8')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Run with assertions enabled')
    verify()

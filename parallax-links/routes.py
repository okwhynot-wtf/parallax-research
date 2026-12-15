"""Independent reconstruction of the two corridors and a zero-extra-edge census.
All inputs are static coordinates. No code is loaded from the supplied archive.
"""
from pathlib import Path
import sys
from collections import Counter, defaultdict
from itertools import product, pairwise, combinations
from math import prod
import json
ROOT = Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'reference'))
from compact import ANCHORS, CORNERS, DIR, OFFSETS, add, sub, graph, ports, mask, nx

RAW = json.loads((ROOT/'routes.json').read_text(encoding='utf8'))
OLD = [list(map(tuple,path)) for path in RAW['paths']]
ACTIVE = set().union(*(set(p[1:-1]) for p in OLD))
BASE = set(ANCHORS) - ACTIVE


def digits(q,b):
    return {add(p,v) for p,v in product(q,CORNERS[b])}


def neighbors(p,S):
    return {q for d in DIR if (q:=add(p,d)) in S}


def corridors():
    # All forbidden offsets, including toroidal proximity of unlike colours.
    bad = set()
    for a,b,d in product(*CORNERS,OFFSETS):
        bad.add(add(sub(a,b),d))
    for tetra in CORNERS:
        bad.update(sub(a,b) for a,b in combinations(tetra,2))
    bad = {tuple((sign*x)%39 for x in p) for p in bad for sign in [-1,1]}
    taken = set(ANCHORS)
    def block(p):
        return {tuple((x+y)%39 for x,y in zip(p,d)) for d in bad}
    excluded = set().union(*(block(p) for p in taken))
    zones = list(map(set,OLD))
    order = []
    for k,path in enumerate(OLD):
        for p in product(*(range(a,b+1) for a,b in zip(path[0],path[-1]))):
            if p in taken or p in excluded:
                continue
            delta = min(sum(map(abs,sub(q,p))) for q in path)
            order.append((delta,k,p))
    for _,k,p in sorted(order):
        if p not in taken and p not in excluded:
            zones[k].add(p)
            taken.add(p)
            excluded.update(block(p))
    for z,path in zip(zones,OLD):
        H = nx.DiGraph()
        H.add_nodes_from(sorted(z))
        H.add_edges_from((p,add(p,d)) for p in z for d in DIR[1::2] if add(p,d) in z)
        start,end = path[0],path[-1]
        support = (nx.descendants(H,start) & nx.ancestors(H,end)) | {start,end}
        yield H.subgraph(support).copy()


Z = list(corridors())
BIG = BASE | set(Z[0]) | set(Z[1])


def suffix_counts(H):
    d = {}
    for p in reversed(list(nx.topological_sort(H))):
        d[p] = sum(d[v] for v in H[p]) if H[p] else 1
    return d


def unrank(i,n):
    H = Z[i]
    ways = suffix_counts(H)
    route = [OLD[i][0]]
    assert 0<=n<ways[route[0]]
    while H[route[-1]]:
        for v in sorted(H[route[-1]]):
            if n<ways[v]:
                route.append(v)
                break
            n -= ways[v]
    return route


def recipe(ids):
    return BASE.union(*(unrank(i,n) for i,n in enumerate(ids)))


def check():
    assert len(BASE)==89 and len(ACTIVE)==64
    assert list(map(len,Z))==[584,564] and set(Z[0]).isdisjoint(Z[1])
    paths = [suffix_counts(h)[p[0]] for h,p in zip(Z,OLD)]
    assert paths==[196190806422,87359641609]
    assert all(unrank(i,n)==OLD[i] for i,n in enumerate(RAW['indices']))
    assert recipe(RAW['indices']) == set(ANCHORS)
    print('Corridor sizes',list(map(len,Z)),'path counts',paths,'pairs',prod(paths))
    U = [digits(BIG,b) for b in [0,1]]
    assert all(tuple(x%39 for x in add(p,d)) not in U[1] for p in U[0] for d in OFFSETS)
    for b in [0,1]:
        S = mask(b)
        F = digits(BASE,b)
        assert len(U[b])==4932==4*len(BIG)
        assert all(0<=min(p) and max(p)<=38 and sum(v in (0,38) for v in p)<=1 for p in U[b])
        boundary = lambda M: {p for p in M if 0 in p or 38 in p}
        assert boundary(U[b])==boundary(F)==boundary(S)
        assert ports(U[b])==ports(F)==ports(S)
        assert nx.is_connected(graph(S))
        for t,path in product(CORNERS[b],OLD):
            for i,p in enumerate(path[1:-1],1):
                assert neighbors(add(p,t),S)=={add(t,path[j]) for j in [i-1,i+1]}
        for sites,r in [(set(ANCHORS),8),(recipe(RAW['top']),67)]:
            g=graph(digits(sites,b))
            assert len(g)==612 and nx.is_connected(g) and g.number_of_edges()-len(g)+1==r
    print('Boundary, port, separation and spanning paths checked. Both 8 and 67 cycles reproduced.')


def restrictions():
    # At the minimum cycle count the only permitted contacts are fixed
    # edges and the consecutive steps of the eight translated paths.
    # Use colour zero. Reflection of the corners makes both edge totals equal.
    F = digits(BASE,0)
    owner = {add(p,t):(p,i,t) for i,h in enumerate(Z) for p in set(h)-BASE for t in CORNERS[0]}
    invalid = set()
    conflicts = set()
    for v,(p,i,t) in owner.items():
        path = OLD[i]
        allowed = {add(u,t) for u in [path[0],path[-1]]}
        if neighbors(v,F)-allowed:
            invalid.add(p)
        for w in neighbors(v,owner):
            q,j,u = owner[w]
            if i==j:
                if t==u:
                    continue
                if not (all(x<=y for x,y in zip(p,q)) or all(x>=y for x,y in zip(p,q))):
                    continue
            conflicts.add(tuple(sorted([p,q])))
    return invalid,[(p,q) for p,q in sorted(conflicts) if p not in invalid and q not in invalid]


def nine_cycle_check():
    ids = [0,6609636754]
    for b in [0,1]:
        maps = {add(a,t):add(c,t) for i,n in enumerate(ids)
                for a,c in zip(OLD[i],unrank(i,n)) for t in CORNERS[b]}
        base = nx.relabel_nodes(graph(mask(b)),maps)
        actual = graph(digits(recipe(ids),b))
        assert not nx.difference(base,actual).number_of_edges()
        extra, = nx.difference(actual,base).edges
        assert set(extra)=={(20,16,18+15*b),(20,16,19+15*b)}
        blocks = list(nx.biconnected_components(actual))
        ring, = [r for r in blocks if len(r)==14]
        assert set(extra)<=ring and actual.subgraph(ring).number_of_edges()==14
        old = [r for r in blocks if len(r)==16]
        common = set.union(*old) & ring
        assert len(old)==8 and common=={(19,19,16+15*b)}
        print('Nine-cycle side',b,'extra edge',extra,'new ring length 14, meets old loop at',common)


def census(fixed_last=None):
    invalid,pairs = restrictions()
    bits = {p:1<<i for i,p in enumerate(sorted({p for pair in pairs for p in pair}))}
    forbidden = defaultdict(int)
    for p,q in pairs:
        forbidden[p] |= bits[q]
        forbidden[q] |= bits[p]
    totals = []
    for i,h in enumerate(Z):
        start,end = OLD[i][0],OLD[i][-1]
        dp = defaultdict(Counter)
        dp[start][0] = 1
        for u in nx.topological_sort(h):
            if u==end:
                break
            states = dp.pop(u, {})
            for v in h[u]:
                if v in invalid:
                    continue
                if i==fixed_last and v==end and u!=OLD[i][-2]:
                    continue
                for key,n in states.items():
                    if not key & forbidden[v]:
                        dp[v][key | bits.get(v,0)] += n
        totals.append(dp[end])
    A,B = totals
    # Collapse first-route masks that exclude the same second-route choices.
    rightbits = sum(bits.get(p,0) for p in Z[1])
    blocked = Counter()
    for w,n in A.items():
        banned = 0
        for p,k in bits.items():
            if k&w:
                banned |= forbidden[p]
        blocked[banned&rightbits] += n
    total = sum(n*m for k,n in blocked.items() for j,m in B.items() if not k&j)
    return total


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    check()
    n=census()
    assert n==827709793791258711012
    print('No extra contacts',n)
    print('No extra contacts and original final step of first path',census(0))
    limited = census(1)
    assert limited==704718614097882075243
    print('No extra contacts and original final step of second path',limited)
    nine_cycle_check()

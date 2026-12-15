"""Run python verify.py. Optional argument is a path to stochastic/canonical.json
or the original Stochastic-Parallax-Study.zip. Only JSON is read.
"""
from collections import Counter
from itertools import combinations, product
from hashlib import sha256
from zipfile import ZipFile
import sys
from compact import (HERE, DATA, ANCHORS, MOVES, DIR, CORNERS, OFFSETS, graph,
                     mask, ports, envelope, letters, add, sub, interior, nx, json, Path)

PAIRS = [''.join(p) for p in combinations('012345', 2)]
NAMES = dict(zip('ABCDEFG', ['013','015','024','135','234','245','345']))
CODE = {v:k for k,v in NAMES.items()}
STATES = PAIRS + list(CODE)
RULE = [dict(zip(NAMES, r)) for r in [('EFG','C','C','C','C','B','C'),
                                      ('C','B','C','C','EFG','C','EFG')]]
SEEDS = {'AD','EF','EG','FG'}
HASH = 'ccb51ae6f5a0f13310edc54a5a34099f75ed2665d4feb14764735aa4a7437a34'


def crosscheck(path):
    if path.suffix.lower() == '.zip':
        with ZipFile(path) as z:
            raw = z.read('stochastic/canonical.json')
    else:
        raw = path.read_bytes()
    assert sha256(raw).hexdigest() == HASH
    obj = json.loads(raw)
    for b in (0,1):
        assert mask(b) == set(map(tuple, obj['masks'][b]))
        assert ports(mask(b)) == list(map(tuple, obj['portDigits'][b]))
    assert DIR == list(map(tuple, obj['directions']))
    print('Both masks, ports and directions match the canonical archive.')


def geometry():
    assert DATA['base'] == 39 and len(set(ANCHORS)) == 153
    assert len(MOVES) == len(set(a for a,b in MOVES)) == 15
    assert set(a for a,b in MOVES) <= set(ANCHORS)
    for b in (0,1):
        assert set(CORNERS[b]) == {p for p in product((0,15),repeat=3) if sum(p)//15%2 == b}
    assert {sub((15,15,15),p) for p in CORNERS[0]} == set(CORNERS[1])
    for k in range(3):
        assert all(len({p[:k]+p[k+1:] for p in B}) == 4 for B in CORNERS)
    E,F = envelope(0),envelope(1)
    assert all(tuple(x%39 for x in add(p,t)) not in F for p in E for t in OFFSETS)
    print('Opposite-label envelopes are separated, including all base-39 carries.')


def local_geometry(b):
    S,U = mask(b),envelope(b)
    assert len(S) == 612 and len(U) == 672
    assert all(min(p)>=0 and max(p)<=38 and sum(x in (0,38) for x in p)<=1 for p in U)
    g,h = graph(S),graph(U)
    assert nx.is_connected(g) and g.number_of_edges() == 619
    assert max(dict(g.degree).values()) == 4
    P = ports(S)
    assert P == ports(U) and len(set(P)) == 6
    assert [g.degree[p] for p in P] == [1,1,1,2,1,1]
    affected = set()
    for (a,c),t in product(MOVES, CORNERS[b]):
        u,v = add(a,t),add(c,t)
        assert u in g and v not in g and set(h[u]) == set(h[v]) == set(g[u])
        legs = set(g[u])
        assert len(legs) == 2 and all(g.degree[x] == 2 for x in legs)
        region = {u,v} | legs
        assert not region & affected and all(interior(x) for x in region)
        affected |= region
    assert not affected & set(P)
    assert all(set(g[v]) == set(h[v]) for v in S - affected)
    return g,P,affected


class Cores:
    def __init__(self, b, pattern=0):
        self.bit = b
        self.g,self.P,affected = local_geometry(b)
        if pattern:
            self.g = graph(mask(b,pattern))
            assert len(self.g)==612 and self.g.number_of_edges()==619
            assert nx.is_connected(self.g) and ports(set(self.g))==self.P
        self.blocks = list(nx.biconnected_components(self.g))
        self.T = nx.Graph()
        self.rings = []
        straight = []
        for j,B in enumerate(self.blocks):
            self.T.add_edges_from((j,p) for p in B)
            if len(B) == 2:
                continue
            R = self.g.subgraph(B)
            assert len(B) == 16 and all(R.degree[v] == 2 for v in B)
            assert all(B.isdisjoint(S) for S in self.rings)
            assert not B & affected
            self.rings.append(B)
            for v in B:
                if self.g.degree[v] == 4:
                    assert letters(R,v) == '34' and letters(self.g,v) == '2345'
                if letters(R,v) == '01' and self.g.degree[v] == 2 and v not in self.P:
                    straight.append(v)
        assert nx.is_tree(self.T) and len(self.rings) == 8 and len(straight) == 20
        self.initial = Counter(letters(self.g.subgraph(B),v) for B in self.rings for v in B)
        assert set(self.initial) <= set(PAIRS)
        self.intersections = {}
        self.rows = {s:self.core(s) for s in STATES}
        assert self.intersections['25'].isdisjoint(self.intersections['34'])
        assert self.rows['01']['births'] == ['AD','FG']
        assert set().union(*(set(R['births']) for R in self.rows.values())) == SEEDS
        initial_births = set().union(*(set(self.rows[s]['births']) for s in self.initial))
        assert initial_births == (SEEDS if b else SEEDS - {'EG'})
        if not pattern:
            print('Mask',b,'has 8 disjoint rings, 20 protected straight vertices,',
                  '22 core checks, initial seeds',','.join(sorted(initial_births)))

    def core(self, state):
        selected = {self.P[i]:i for i in map(int,state)}
        tree = set()
        for p,q in combinations(selected,2):
            tree.update(nx.shortest_path(self.T,p,q))
        J = self.T.subgraph(tree)
        active = [k for k in tree if isinstance(k,int)]
        H = nx.Graph()
        for k in active:
            H.add_edges_from(self.g.subgraph(self.blocks[k]).edges)
        self.intersections[state] = set(H)
        labels = {p:letters(H,p,selected.get(p)) for p in H}
        assert set(labels.values()) <= set(STATES)
        branch = {p:CODE[s] for p,s in labels.items() if len(s)==3}
        used = set()
        births = []
        centers = []
        for k in active:
            B = self.blocks[k]
            if len(B)==2:
                continue
            att = set(J[k])
            assert att == B & set(branch) and not (att & used)
            used.update(att)
            mark = ''.join(sorted(branch[p] for p in att))
            if len(att)==2:
                assert mark in SEEDS
                births.append((mark,sorted(att)))
            else:
                assert len(att)==3 and mark=='EFG'
                centers.append((mark,sorted(att)))
                # On every split the new E and G both see the new F along
                # direction 4. In either active type the old leg 4 leads to F.
                by_name = {branch[v]:v for v in att}
                R = self.g.subgraph(B)
                for name in 'EG':
                    p = by_name[name]
                    q = add(p,DIR[4])
                    assert q in R[p]
                    while q not in att:
                        u, = set(R[q])-{p}
                        p,q = q,u
                    assert q == by_name['F']
                if state in ('234','345'):
                    legs = H.copy()
                    legs.remove_edges_from(R.edges)
                    assert nx.has_path(legs,self.P[4],by_name['F'])
        for p in branch.keys()-used:
            assert interior(p)
            centers.append((branch[p],[p]))
        assert len(centers) == len(state)-2
        if centers:
            assert centers[0][0] == RULE[self.bit][CODE[state]]
        assert nx.is_connected(H) and H.number_of_edges()-len(H)+1 == len(births)+int(bool(centers) and len(centers[0][0])==3)
        return dict(next_states=dict(sorted(Counter(labels.values()).items())),
                    births=sorted(t for t,V in births), attachments=sorted(births),
                    center=centers[0] if centers else None)


def count_groups(word, models, cycle=None):
    """Exact finite recurrence for a common pattern per depth. Count a shared vertex
    once per incident cyclic block. Group birth step uses 1-based depth.
    """
    states = Counter()
    groups = Counter()
    nr = blocks = 0
    for d,c in enumerate(word,1):
        m = (cycle[(d-1)%len(cycle)] if cycle else models)[int(c)]
        future = Counter()
        next_groups = Counter()
        used_rings = 0
        for (birth,seed,label),n in groups.items():
            nxt = ''.join(sorted(''.join(RULE[int(c)][x] for x in label)))
            next_groups[birth,seed,nxt] += n
        for s,n in states.items():
            row = m.rows[s]
            for v,k in row['next_states'].items():
                future[v] += n*k
            for seed in row['births']:
                next_groups[d,seed,seed] += n
                used_rings += n
            if row['center'] and len(row['center'][0]) == 3:
                used_rings += n
        # Subtract each traversed ring individually by type, using its coordinates.
        fresh = Counter({s:n * 612**(d-1) for s,n in m.initial.items()})
        ring_use = Counter()
        for s,n in states.items():
            row = m.rows[s]
            A = list(row['attachments'])
            if row['center'] and len(row['center'][0]) == 3:
                A.append(row['center'])
            for _,V in A:
                j, = [i for i,B in enumerate(m.rings) if set(V)<=B]
                ring_use[j] += n
        assert sum(ring_use.values()) == used_rings
        for j,n in ring_use.items():
            assert n <= 612**(d-1)
            B = m.rings[j]
            R = m.g.subgraph(B)
            for v in B:
                fresh[letters(R,v)] -= n
        assert all(n>=0 for n in fresh.values())
        nr += 8 * 612**(d-1)
        states,groups = future + fresh,next_groups
        assert sum(n for s,n in states.items() if len(s)==3) == sum(n*len(key[2]) for key,n in groups.items())
        assert sum(2*n for n in groups.values()) <= sum(n for s,n in states.items() if len(s)==3)
        if d>=2:
            assert 20 * 612**(d-2) <= groups[d,'AD','AD'] <= 8*612**(d-1)
        # Cycle rank = one per cyclic block plus half the cubic vertices.
        blocks += 8*612**(d-1) - used_rings
        assert blocks > 0 and blocks + sum(n*(len(key[2])//2) for key,n in groups.items()) == nr
        if d==2:
            assert blocks == 8 + (4640 if c=='0' else 4612)
    tally = Counter()
    for (_,_,s),n in groups.items():
        tally[len(s)] += n
    return tally


def formula(w):
    # Finite prefix version. Zero indicates that no seed has split yet.
    if len(w)<3:
        return 0
    initial = len(w[2:])-len(w[2:].lstrip('1'))
    high = 0
    if initial:
        high = 2**(initial+1) if w[1]=='0' else 2**(initial+2)-2
    for i in range(2,len(w)):
        if w[i]=='0':
            suffix = w[i+1:]
            r = len(suffix)-len(suffix.lstrip('1'))
            high = max(high, 2**(r+2))
    return high


def test(models):
    # All 2^1 + ... + 2^8 short prefixes. New seeds from step two
    # onward are read from all cyclic incidences, including fresh rings.
    total = 0
    for size in range(1,9):
        for w in map(''.join,product('01',repeat=size)):
            hist = count_groups(w,models)
            assert max((k for k in hist if k>=4),default=0)==formula(w)
            total += 1
    print(total,'prefixes match the closed formula through length 8.')
    counts = {}
    for m in range(3,12):
        w = '0'*m+'100'
        hist = count_groups(w,models)
        counts[m] = hist[8]
        assert 20*612**(m-3) <= hist[8] <= 8*612**(m-2)
        print('zeros before a single 1',m,'  eight-point groups',hist[8])
    return counts


def switch_test(models):
    cycle = [models]
    for pattern in [0x7fff,0x5555,0x2aaa,0x017b]:
        pair = [Cores(b,pattern) for b in [0,1]]
        for i,m in enumerate(pair):
            assert m.initial == models[i].initial
            for s,row in m.rows.items():
                original = models[i].rows[s]
                assert row['center']==original['center']
                assert row['attachments']==original['attachments']
        cycle.append(pair)
    for word in ['00010','000010','00001111011100110','01010101','01101101']:
        for k in range(len(cycle)):
            hist = count_groups(word,models,cycle[k:]+cycle[:k])
            assert max(n for n in hist if n>=4)==formula(word)
    print('Verified 4 nonzero patterns and 25 tests with bends varying by level.')


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Assertions must be enabled')
    if len(sys.argv)>1:
        crosscheck(Path(sys.argv[1]))
    geometry()
    models = [Cores(b) for b in range(2)]
    assert models[0].initial == models[1].initial
    counts = test(models)
    switch_test(models)
    report = dict(source_sha256=HASH, states=NAMES, transitions=RULE,
                  masks=[dict(ports=m.P,initial=dict(sorted(m.initial.items())),rows=m.rows) for m in models],
                  pulse_counts=counts)
    (HERE/'certificate.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
    print('Finite checks passed. Infinite claims require the proof in Research.md.')

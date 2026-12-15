"""Parallax Compact, data and graph operations. No handover code required."""
import json
from itertools import product
from pathlib import Path
import networkx as nx

HERE = Path(__file__).resolve().parent
DATA = json.loads((HERE / 'bends.json').read_text(encoding='utf-8'))
ANCHORS = list(map(tuple, DATA['anchors']))
CORNERS = [sorted(map(tuple, t)) for t in DATA['tetrahedra']]
MOVES = [(tuple(m['old']), tuple(m['new'])) for m in DATA['bends']]
INDEX = {a: i for i, (a, _) in enumerate(MOVES)}
DIR = [tuple(s * int(k == j) for j in range(3)) for k in range(3) for s in (-1, 1)]
OFFSETS = list(product((-1, 0, 1), repeat=3))


def add(p, q):
    return tuple(x+y for x, y in zip(p, q))


def sub(p, q):
    return tuple(x-y for x, y in zip(p, q))


def position(slot, pattern):
    a = ANCHORS[slot]
    i = INDEX.get(a)
    return MOVES[i][1] if i is not None and pattern >> i & 1 else a


def digit(slot, pattern, bit, corner):
    return add(position(slot, pattern), CORNERS[bit][corner])


def mask(bit, pattern=0):
    return {digit(i, pattern, bit, j) for i in range(153) for j in range(4)}


def envelope(bit):
    return {add(a, b) for a in ANCHORS + [v for u, v in MOVES] for b in CORNERS[bit]}


def ports(S):
    P = []
    for e in DIR[1::2]:
        delta = tuple(38*x for x in e)
        low, = [p for p in S if add(p, delta) in S]
        P.extend([low, add(low, delta)])
    return P


def graph(S):
    G = nx.Graph()
    G.add_nodes_from(sorted(S))
    G.add_edges_from((p, add(p, e)) for p in sorted(S) for e in DIR[1::2] if add(p, e) in S)
    return G


def interior(p):
    return all(0 < v < 38 for v in p)


def letters(G, p, stub=None):
    L = [DIR.index(sub(q, p)) for q in G[p]]
    if stub is not None:
        L.append(stub)
    assert len(L) == len(set(L))
    return ''.join(map(str, sorted(L)))

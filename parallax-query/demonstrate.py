"""Supply a lazily generated, anonymously numbered test graph to the reader."""
import argparse
from itertools import cycle, islice, product
from random import Random

from query import M, OVERLAP, TABLES, MEANING, ask, find_bit, inspect_level
from incidence import selected
from reference.prism import stream
import networkx as nx


def connections(b, c):
    edges = list(selected(M[b], M[c], 4))
    down = {j: (v, k) for j, v, k in edges}
    up = {(v, k): j for j, v, k in edges}
    assert len(edges) == len(down) == len(up) == 162
    return down, up


LINKS = {pair: connections(*pair) for pair in product(range(2), repeat=2)}


class Network:
    """Opaque vertex keys with a neighbour-list interface. The fixture alone
    uses a construction stream. Generate only those sites the reader visits.
    """
    def __init__(self, source, seed):
        self.digits = iter(stream(cycle(source)))
        self.word = []
        self.rng = Random(seed)
        self.names = {}
        self.sites = {}
        self.rows = {}

    def digit(self, index):
        while len(self.word) <= index:
            self.word.append(next(self.digits))
        return self.word[index]

    def name(self, address, j):
        point = address, j
        if point not in self.names:
            token = self.rng.getrandbits(96)
            while token in self.sites:
                token = self.rng.getrandbits(96)
            self.names[point] = token
            self.sites[token] = point
        return self.names[point]

    def __getitem__(self, x):
        if x not in self.rows:
            path, j = self.sites[x]
            depth = len(path)
            b = self.digit(depth)
            ns = [self.name(path, k) for k in M[b].near[j]]
            down, _ = LINKS[b, self.digit(depth + 1)]
            if j in down:
                v, k = down[j]
                ns.append(self.name(path + (v,), k))
            if path:
                _, up = LINKS[self.digit(depth - 1), b]
                key = path[-1], j
                if key in up:
                    ns.append(self.name(path[:-1], up[key]))
            self.rng.shuffle(ns)
            self.rows[x] = tuple(ns)
        return self.rows[x]


def demo(source, bit, offset, budget, seed):
    net = Network(source, seed)
    address = tuple(net.rng.randrange(688) for _ in range(offset))
    site = net.name(address, net.rng.randrange(711))
    # The reader receives only the graph's adjacency interface and one token.
    answer, used = ask(net, site, bit, budget)
    expected = int(source[(bit - 1) % len(source)])
    check = find_bit(islice(stream(cycle(source)), offset, offset + budget), bit)
    assert answer == check
    assert answer is None or answer == expected
    print(f'Starting level {offset+1}, bit {bit}, budget {budget}:',
          'undetermined' if answer is None else answer, f'({used} levels read)')
    return answer, used


def checks():
    if not __debug__:
        raise RuntimeError('Enable assertions.')
    assert len(TABLES) == 46 and OVERLAP[-2:] == [1, 0]
    print('Common signatures after 45 and 46 rounds:', OVERLAP[-2:])
    print('Distinct final signatures per mask:',
          [list(MEANING.values()).count(b) for b in (0, 1)])
    for b, B in enumerate(M):
        graph = nx.Graph(B.sides)
        exits = {j for j in graph if graph.degree(j) == 3}
        assert exits == set(LINKS[b, 0][0]) == set(LINKS[b, 1][0])
        distances = nx.multi_source_dijkstra_path_length(graph, exits)
        assert len(distances) == 711 and max(distances.values()) == 17
        print(f'Mask {b}: all 711 roots covered, farthest exit 17 horizontal steps.')
        net = Network(str(b), 2026 + b)
        for root in (max(distances, key=distances.get), min(exits)):
            label, child, hops = inspect_level(net, net.name((), root))
            assert label == b and hops == distances[root] and len(net.sites[child][0]) == 1

    # Test every requested position and phase in all seven-bit source prefixes.
    # Completing stage eight provides all records for these positions after stage seven.
    total = 0
    for bits in product('01', repeat=7):
        word = list(stream(bits + ('0',))) + [0]
        for offset in range(len(list(stream(bits)))):
            for j, digit in enumerate(bits, 1):
                assert find_bit(iter(word[offset:]), j) == int(digit)
                total += 1
    assert find_bit([0, 0, 1], 1) is None  # first zero is special
    assert find_bit([0, 0, 0], 1) == 0  # two consecutive true delimiters
    print(f'{total:,} parser checks on valid suffixes, plus two delimiter tests.')
    assert demo('10110100', 3, 0, 8, 1)[0] is None
    assert demo('10110100', 3, 0, 80, 2)[0] == 1
    assert demo('10010100', 3, 0, 80, 3)[0] == 0
    assert demo('10110100', 3, 15, 80, 4)[0] == 1
    assert demo('10110100', 2, 34, 80, 5)[0] == 0


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    parser.add_argument('--source', default='10110100', help='repeated by the test fixture')
    parser.add_argument('--bit', type=int, default=3, help='one-based message position')
    parser.add_argument('--offset', type=int, default=0, help='number of construction levels skipped')
    parser.add_argument('--budget', type=int, default=80, help='maximum number of labels to read')
    parser.add_argument('--seed', type=int, default=42)
    args = parser.parse_args()
    if not args.source or set(args.source) - set('01') or args.offset < 0 or args.bit < 1 or args.budget < 0:
        parser.error('Use a nonempty binary source, a positive bit position and nonnegative offset and budget.')
    if args.check:
        checks()
    else:
        demo(args.source, args.bit, args.offset, args.budget, args.seed)

"""Read a selected basic Memory Prism bit from an intact four-neighbour network.

The reader takes a mapping from opaque site names to their neighbour lists.
No coordinates, depth, cell IDs, gap states or message are inputs to the reader.
The two reference masks and the basic code are public parts of the method.
"""
from collections import deque
from functools import lru_cache
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "parallax-cooperation"))
from incidence import M, coarser


def signature(colours, x, adjacent):
    return colours[x], tuple(sorted(colours[y] for y in adjacent))


def calibrate():
    """Canonical joint refinement. Store exact tuples, never approximate hashes."""
    old = [[0] * len(B.near) for B in M]
    tables, overlap = [], []
    for _ in range(sum(map(len, old))):
        table = {}
        nxt = []
        for B, colours in zip(M, old):
            row = []
            for x, adjacent in enumerate(B.near):
                key = signature(colours, x, adjacent)
                row.append(table.setdefault(key, len(table)))
            nxt.append(row)
        tables.append(table)
        old = nxt
        common = set(old[0]).intersection(old[1])
        overlap.append(len(common))
        if not common:
            decoder = {value: bit for bit, row in enumerate(old) for value in row}
            return tables, decoder, overlap
    raise ValueError("The templates did not separate.")


TABLES, MEANING, OVERLAP = calibrate()


def inspect_level(graph, start):
    """Return (construction label, entry to the next level, horizontal distance).

    Flood the horizontal ball needed for the signature, and keep the first
    exit towards finer sites in breadth-first order. All exits are equivalent
    for this question. Triangle tests can inspect links just outside the ball.
    """
    @lru_cache(maxsize=None)
    def up(x):
        return coarser(graph, x)

    radius = len(TABLES)
    distances = {start: 0}
    queue = deque([start])
    horizontal = {}
    exit_site = None
    while queue:
        x = queue.popleft()
        if distances[x] == radius:
            continue
        horizontal[x] = []
        for y in graph[x]:
            if up(x) == y:
                continue
            if up(y) == x:
                if exit_site is None:
                    exit_site, hops = y, distances[x]
                continue
            horizontal[x].append(y)
            if y not in distances:
                distances[y] = distances[x] + 1
                queue.append(y)
    if exit_site is None:
        raise ValueError("No finer neighbour found. Check the network.")
    colours = dict.fromkeys(distances, 0)
    try:
        for r, table in enumerate(TABLES, 1):
            colours = {x: table[signature(colours, x, ns)]
                       for x, ns in horizontal.items() if distances[x] <= radius - r}
        return MEANING[colours[start]], exit_site, hops
    except KeyError as exc:
        raise ValueError("Unrecognised wiring.") from exc


def find_bit(labels, position):
    """Read one bit beginning at any phase. None means the observation ran out."""
    if position < 1:
        raise ValueError("The first position is 1.")
    labels = iter(labels)
    next(labels, None)  # The very first construction digit can be a special zero.
    low = 2 * (position - 1)
    run = None
    for digit in labels:
        if digit == 0:
            if run in (low, low + 1):
                return run - low
            run = 0
        elif digit == 1:
            if run is not None:
                run = min(low + 2, run + 1)
        else:
            raise ValueError("Unknown digit.")
    return None


def ask(graph, site, position, limit):
    """Read at most limit levels. Return (answer or None, number of levels read)."""
    if limit < 0:
        raise ValueError("Negative budget.")
    used = 0

    def labels():
        nonlocal used, site
        for _ in range(limit):
            digit, site, _ = inspect_level(graph, site)
            used += 1
            yield digit

    value = find_bit(labels(), position)
    return value, used

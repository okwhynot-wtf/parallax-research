"""Parallax 2 / Memory Prism. Integer geometry and two finite-prefix decoders.
Core construction uses only the standard library. Directions: -x,+x,-y,+y,-z,+z.
"""
from fractions import Fraction
from itertools import product, islice
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent
BASE = 39
OLD = set(map(tuple,json.loads((ROOT/'anchors.json').read_text(encoding='utf8'))))
DIR = [tuple(s*int(i==j) for j in range(3)) for i in range(3) for s in (-1,1)]


def add(p,q):
    return tuple(a+b for a,b in zip(p,q))


def sub(p,q):
    return tuple(a-b for a,b in zip(p,q))


def prism(origin=(3,17,6)):
    frame = {(x,y,z) for x,y in product(range(3),repeat=2)
             for z in (0,2) if (x,y)!=(1,1)}
    frame.update({(0,2,1),(2,2,1),(2,0,1)})
    return {add(p,origin) for p in frame}


FRAME = prism()
ANCHORS = OLD | FRAME
TETRA = [{p for p in product((0,15),repeat=3) if sum(p)//15%2==b} for b in (0,1)]


def copies(A,b):
    return {add(p,t) for p in A for t in TETRA[b]}


D = [copies(ANCHORS,b) for b in (0,1)]


def ports(S):
    result=[]
    for d in DIR[1::2]:
        shift=tuple(38*u for u in d)
        a,=[p for p in S if add(p,shift) in S]
        result.extend([a,add(a,shift)])
    return result


P = list(map(ports,D))


def stream(bits):
    """An infinite message yields an infinite label stream. For a finite
    message yield the corresponding complete triangular stages only."""
    seen=[]
    for bit in bits:
        b=int(bit)
        if b not in (0,1):
            raise ValueError('Use binary digits')
        if not seen:
            yield b
        seen.append(b)
        for j,c in enumerate(seen):
            yield 0
            yield from (1 for _ in range(2*j+c))


def read_stream(labels):
    """Read all finished runs from a prefix. At the end an unfinished
    run is not guessed. Return the distinct message digits in order."""
    w=list(map(int,labels))
    if not w:
        return ''
    if len(w)>1 and w[1]!=0:
        raise ValueError('Expected the first delimiter')
    message=[w[0]]
    i,k=0,1
    run=0
    for b in w[2:]:
        if b==1:
            run+=1
            continue
        v=run-2*i
        if b or v not in (0,1) or (i<len(message) and v!=message[i]):
            raise ValueError('Inconsistent code')
        if i==len(message):
            message.append(v)
        run=0
        i+=1
        if i==k:
            k+=1
            i=0
    return ''.join(map(str,message))


def marker(r):
    if r<0:
        raise ValueError('Negative run')
    return 2+(1<<(r+3))


def intrinsic_bits(sizes,n):
    """Look up the message from supplied class sizes. This routine assumes
    YES/NO answers for the 2*n queried sizes, not a sampled point cloud."""
    digits=[]
    for i in range(n):
        hits=[b for b in (0,1) if marker(2*i+b) in sizes]
        if len(hits)!=1:
            raise ValueError('Missing or conflicting class data at bit '+str(i+1))
        digits.append(str(hits[0]))
    return ''.join(digits)


def floor_fraction(a):
    return a.numerator//a.denominator


def decode_box(bounds,n):
    """bounds = 3 closed intervals with rational endpoints; must contain
    a point of the family. The width condition is sufficient for uniqueness."""
    out=[]
    if len(bounds)!=3 or any(l>h or l<0 or h>1 or (h-l)*BASE**n>=1 for l,h in bounds):
        raise ValueError('Use three intervals in [0,1] narrower than 39**(-n)')
    for j in range(1,n+1):
        scale=BASE**j
        opts=[]
        for lo,hi in bounds:
            low=-floor_fraction(-lo*scale)-1
            high=floor_fraction(hi*scale)
            opts.append({k%BASE for k in range(low,high+1)})
        hits={b for p in product(*opts) for b in (0,1) if p in D[b]}
        if len(hits)!=1:
            raise ValueError('No unique digit at '+str(j))
        out.append(hits.pop())
    return out


def cylinder_box(prefix):
    q=1
    v=(0,0,0)
    for p in prefix:
        v=tuple(BASE*x+y for x,y in zip(v,p))
        q*=BASE
    return [(Fraction(x,q),Fraction(x+1,q)) for x in v]


def example(bits):
    w=list(stream(bits))
    # One actual next label is always 0 at the start of the next stage.
    w.append(0)
    v=[sorted(D[b])[(137*j+259)%688] for j,b in enumerate(w+[int(bits[0])])]
    return read_stream(decode_box(cylinder_box(v),len(w)))


if __name__=='__main__':
    msg='10110100'
    print('Messages of eight bits are used here only as a finite example.')
    print('Message',msg)
    print('Label prefix',''.join(map(str,stream(msg))))
    print('From a tiny guaranteed box',example(msg))
    print('Class sizes',[marker(2*i+int(v)) for i,v in enumerate(msg)])

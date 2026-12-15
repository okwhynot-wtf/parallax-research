"""Integer and rational certificates for Parallax II. Python 3.10+, no packages.
This checks finite inputs, not the complex-analytic proof of completeness.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import gcd
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent
SEEDS = '011 021 112 122 135 142 152 222 225 235'
def rot(p, i):
    return p[i:] + p[:i]

def point(s):
    return tuple(map(int, s))

def code(p):
    return ''.join(map(str,p))

def minus(a,b):
    return tuple(x-y for x,y in zip(a,b))

def plus(a,b):
    return tuple(x+y for x,y in zip(a,b))

def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

def cross(a,b):
    return tuple(a[j-2]*b[j-1]-a[j-1]*b[j-2] for j in range(3))

def invert(S, width):
    return {minus((width,)*3,p) for p in S}

A = {rot(point(s),i) for s in SEEDS.split() for i in range(3)}
B = set(map(point, '000 022 202 220'.split()))
E = {plus(a,b) for a in A for b in B}
O = {plus(a,b) for a in A for b in invert(B,2)}
MASKS = {2:E,3:invert(O,7),4:O,5:invert(E,7)}
HEIGHT = {2:-75,3:411,4:-411,5:75}

def matrix_rank(rows):
    m=[list(map(Q,row)) for row in rows]
    i=0
    for j in range(len(m[0])):
        piv=next((k for k in range(i,len(m)) if m[k][j]),None)
        if piv is None:
            continue
        m[i],m[piv]=m[piv],m[i]
        for k in range(i+1,len(m)):
            f=m[k][j]/m[i][j]
            if f:
                m[k]=[a-f*b for a,b in zip(m[k],m[i])]
        i+=1
    return i

def hull_certificate():
    # A plane through a noncollinear triple supports the hull iff the remaining
    # points lie to one side. Use primitive integer outward normals throughout.
    faces={}
    for p,q,r in combinations(sorted(A),3):
        n=cross(minus(q,p),minus(r,p))
        g=gcd(*n)
        if not g:
            continue
        n=tuple(x//g for x in n)
        values={dot(n,minus(a,p)) for a in A}
        if min(values)<0<max(values):
            continue
        if max(values)>0:
            n=tuple(-x for x in n)
        faces[n]={a for a in A if dot(n,minus(a,p))==0}
    # In 3D a pair of different facets sharing at least two points cuts out
    # an edge. Lexicographic extrema are the two endpoints, even with midpoints.
    edges=sorted({(min(f&g),max(f&g)) for f,g in combinations(faces.values(),2)
                  if len(f&g)>=2})
    vertices=set().union(*edges)
    assert (len(vertices),len(edges),len(faces))==(15,33,20)
    incidence={n:{e for e in edges if set(e)<=f} for n,f in faces.items()}
    assert all(sum(e in F for F in incidence.values())==2 for e in edges)
    def edge_id(e):
        return '-'.join(map(code,e))
    # Independent check by exact rational rank of all oriented boundary sums.
    rows=[]
    for n,f in sorted(faces.items()):
        center=tuple(map(sum,zip(*f)))
        blocks=[]
        for u,v in edges:
            if (u,v) not in incidence[n]:
                blocks.append((0,0,0))
                continue
            edge=minus(v,u)
            off=minus(center,tuple(len(f)*x for x in u))
            sign=dot(n,cross(edge,off))
            assert sign
            blocks.append(edge if sign>0 else tuple(-x for x in edge))
        rows.extend(zip(*blocks))
    assert len(rows)==60 and all(sum(r)==0 for r in rows)
    rank=matrix_rank(rows)
    assert rank==32
    # Start from a primitive edge. On a polygon, one unknown or two
    # nonparallel unknown edge vectors are forced by boundary closure.
    initial=(point('011'),point('021'))
    assert initial in edges and gcd(*minus(*initial))==1
    known={initial}
    steps=[]
    while len(known)<len(edges):
        before=len(known)
        for n in sorted(faces,key=lambda x:(len(faces[x]),x)):
            missing=sorted(incidence[n]-known)
            if len(missing)==1 or (len(missing)==2 and any(cross(*(minus(*e) for e in missing)))):
                steps.append([list(n),list(map(edge_id,missing))])
                known.update(missing)
        assert len(known)>before
    assert len(steps)==19
    return dict(vertices=sorted(map(code,vertices)),edges=list(map(edge_id,edges)),
                facets=[dict(normal=n,offset=dot(n,next(iter(f))),points=sorted(map(code,f)))
                        for n,f in sorted(faces.items())],
                start=edge_id(initial),propagation=steps,rank=rank)

def components(S):
    pool=set(S)
    groups=[]
    while pool:
        queue=[min(pool)]
        pool.remove(queue[0])
        for p in queue:
            for i,d in product(range(3),(-1,1)):
                q=rot((d,0,0),i)
                w=plus(p,q)
                if w in pool:
                    pool.remove(w)
                    queue.append(w)
        groups.append(set(queue))
    return sorted(groups,key=len,reverse=True)

def proj(S,axis=0):
    return Counter(rot(v,axis)[1:] for v in S)

def hist(S):
    return Counter(minus(a,b) for a in S for b in S)

def joins(S):
    return sum(plus(p,rot((1,0,0),i)) in S for p in S for i in range(3))

def central3(S,axis):
    v=[dot(p,axis) for p in S]
    mu=Q(sum(v),len(v))
    return sum((x-mu)**3 for x in v)/len(v)

def masks_certificate():
    assert len(A)==28 and A!=invert(A,5) and B!=invert(B,2)
    assert {a for a in A if a[0]==0}=={(0,1,1),(0,2,1)}
    assert {rot(a,1) for a in A}==A
    assert set(plus(a,b) for a in invert(A,5) for b in B)==MASKS[3]
    assert set(plus(a,b) for a in invert(A,5) for b in invert(B,2))==MASKS[5]
    assert len(set(map(frozenset,MASKS.values())))==4
    result={}
    differences=hist(E)
    assert len(differences)==1755
    for d,S in MASKS.items():
        assert len(S)==112 and hist(S)==differences and joins(S)==150
        assert {p for p in S if len(set(p))==1}=={(d,)*3}
        assert all(sum(x in (0,7) for x in p)<=1 for p in S)
        assert {rot(p,1) for p in S}==S
        assert all({p[i] for p in S}==set(range(8)) for i in range(3))
        P=proj(S)
        assert len(P)==44 and ((1,1) in P)==(d%2==0)
        assert P==proj(E if d%2==0 else MASKS[5])
        moment=central3(S,(1,1,-2))
        assert 14*moment==HEIGHT[d]
        groups=components(S)
        terminal=d in (3,4)
        assert list(map(len,groups))==([97,5,5,5] if terminal else [112])
        leafs=set()
        for i in range(3):
            ports=[rot(p,i) for p in S if rot(p,i)[0]==0 and
                   rot((7,*rot(p,i)[1:]),-i) in S]
            assert len(ports)==2
            if terminal:
                for _,y,z in ports:
                    big=rot((0 if d==4 else 7,y,z),-i)
                    small=rot((7 if d==4 else 0,y,z),-i)
                    assert big in groups[0]
                    leaf=next(j for j,g in enumerate(groups) if small in g)
                    leafs.add((i,leaf))
        assert not terminal or (len(leafs)==3 and len({z for _,z in leafs})==3)
        result[d]=dict(cells=sorted(S),height14=HEIGHT[d],groups=list(map(len,groups)))
    assert len(set(proj(E))-set(proj(MASKS[5])))==16
    return result

def depth_checks():
    results={}
    for a,b in product(MASKS, repeat=2):
        S={plus(tuple(8*x for x in u),v) for u in MASKS[a] for v in MASKS[b]}
        assert len(S)==112**2 and joins(S)==17100
        groups=components(S)
        assert len(groups)==(298 if b in (3,4) else 4 if a in (3,4) else 1)
        assert b not in (3,4) or len(groups[0])<=112
        assert {x for x,y,z in S if x==y==z}=={8*a+b}
        assert 14*central3(S,(1,1,-2))==512*HEIGHT[a]+HEIGHT[b]
        results[str(a)+str(b)]=len(groups)
    return results

def decode(m):
    # Exact signed expansion on the Cantor set of moments.
    y=512*m
    d,=tuple(d for d,c in HEIGHT.items() if abs(y-c)<=Q(411,511))
    return d,y-HEIGHT[d]

def run():
    if not __debug__:
        raise RuntimeError("Run without -O")
    hull=hull_certificate()
    masks=masks_certificate()
    depth=depth_checks()
    for n in range(1,6):
        for v in product(MASKS,repeat=n):
            m=Q(sum(HEIGHT[d]*512**(n-1-i) for i,d in enumerate(v)),512**n-1)
            w=m
            for d in v:
                digit,w=decode(w)
                assert d==digit
            assert w==m
    exact=dict(seeds=SEEDS,hull=hull,masks=masks,depth2=depth,
               vectorBins=len(hist(E)),periodicWords=sum(4**i for i in range(1,6)))
    (ROOT/'certificate.json').write_text(json.dumps(exact,indent=1)+'\n',encoding='utf8')
    print("PASS. 15 vertices, 33 edges, 20 facets. Rank 32/33. All 19 propagation steps verified.")
    print("PASS. Four masks, 1755 identical vector bins. All 16 two-level cases.")
    print("PASS. Exact diagonal height decoder for 1,364 periodic words.")
    return exact

if __name__=='__main__':
    run()

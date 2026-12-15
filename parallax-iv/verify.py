"""Exact, independent finite certificates for Parallax IV. Python 3.10+, standard library."""
from collections import Counter,deque
from fractions import Fraction as F
from itertools import product
from math import prod,log
from pathlib import Path
import json
from geometry import A,B,DIR,add,sub,rot,edges
from weave import ANCHORS,LARGE,LOOPS,BASE,offset,core,P,Q,G,H,L

ROOT=Path(__file__).resolve().parent
def connected(S):
    g={p:set() for p in S}
    for a,b in edges(S):
        g[a].add(b);g[b].add(a)
    visited={min(S)}
    order=list(visited)
    for p in order:
        for v in g[p]:
            if v not in visited:
                visited.add(v)
                order.append(v)
    assert visited==S
    return len(edges(S))

def check_shadows():
    # Count all projected cells with their multiplicities.
    totals=[]
    for i in range(3):
        a,b=[Counter(rot(p,i)[1:] for p in S) for S in LARGE]
        assert a==b
        totals.append(len(a))
    # The group-ring factorization gives the whole 3D displacement count.
    # Test the differing factors directly. The other factor is ANCHORS on both sides.
    assert Counter(sub(u,v) for u,v in product(B[0],repeat=2))==Counter(
            sub(u,v) for u,v in product(B[1],repeat=2))
    assert {sub((5,5,5),p) for p in B[0]}==B[1]
    assert all(Counter(rot(p,i)[1:] for p in B[0])==Counter(rot(p,i)[1:] for p in B[1]) for i in range(3))
    return totals

def separation():
    # Chebyshev distances are taken on the discrete torus. This covers all carries.
    left,right=LARGE
    def witness(r):
        for p in sorted(left):
            for d in product(range(-r,r+1),repeat=3):
                v=tuple((x+y)%BASE for x,y in zip(p,d))
                if v in right:return p,v
    assert witness(1) is None
    w=witness(2)
    assert w is not None
    return w

def routes(S,cycle):
    # Every cycle edge has a unique direction. In the refined cells we want
    # simple routes between the matched face points that avoid other exterior cells.
    g={p:[] for p in S}
    for a,b in edges(S):g[a].append(b);g[b].append(a)
    for v in g.values():v.sort()
    h=73 if S==LARGE[0] else 38
    face={}
    for j in range(3):
        for k in [-1,1]:
            face[rot((k,0,0),j)]=rot((0 if k<0 else 90,h,45),j)
    result={}
    for i,p in enumerate(cycle):
        u=sub(cycle[i-1],p)
        v=sub(cycle[(i+1)%len(cycle)],p)
        a,b=face[u],face[v]
        key=str(DIR.index(u))+str(DIR.index(v))
        if key in result:continue
        prev={a:None};todo=deque([a])
        while todo:
            node=todo.popleft()
            if node==b:break
            for nxt in g[node]:
                if nxt not in prev and (nxt==b or min(nxt)>0 and max(nxt)<90):
                    prev[nxt]=node;todo.append(nxt)
        assert b in prev
        seq=[b]
        while seq[-1]!=a:seq.append(prev[seq[-1]])
        result[key]=seq[::-1]
        assert len(set(seq))==len(seq)
        assert all(sub(x,y) in DIR for x,y in zip(seq,seq[1:]))
    return result

def links():
    # Integer unit polygons. The first bounds an x-constant rectangular disk.
    a,b=LOOPS
    for s,c in zip(LARGE,LOOPS):
        assert set(c)<=s and len(c)==len(set(c))==16
        assert len(edges(set(c)))==len(c)
        assert all(sub(u,v) in DIR for u,v in zip(c,c[1:]+c[:1]))
    x,y,z=core(P)
    assert set(a)=={(x,u,v) for u in range(y+1,y+6) for v in range(z-5,z)
                      if u in (y+1,y+5) or v in (z-5,z-1)}
    # The other loop crosses at two non-corner vertices with straight neighbours.
    intersections=[]
    for j,p in enumerate(b):
        if p[0]!=x:continue
        assert {sub(b[i],p) for i in [j-1,(j+1)%16]}=={(-1,0,0),(1,0,0)}
        inside=(y+1<p[1]<y+5 and z-5<p[2]<z-1)
        intersections.append((p,inside))
    assert len(intersections)==2 and sum(t for p,t in intersections)==1
    return intersections

def invariants():
    n=len(LARGE[0])
    means=[[F(sum(p[i] for p in S),n) for i in range(3)] for S in LARGE]
    assert means[0]==means[1]
    moments=[sum(prod((p[i]-m[i]) for i in range(3)) for p in S)/n for m,S in zip(means,LARGE)]
    a,b=moments
    assert b-a==F(35**3,4)
    r=BASE**3
    intervals=[((t+a/(r-1))/r,(t+b/(r-1))/r) for t in moments]
    (u,v),(w,x)=intervals
    assert u<v<0<w<x and -u<w
    return dict(mixed=list(map(str,moments)),intervals=[list(map(str,j)) for j in intervals])

def run():
    if not __debug__:raise RuntimeError("Run without Python's -O flag.")
    assert BASE==91 and len(A)==43 and len(G)==817 and len(H)==len(L)==16
    assert len(ANCHORS)==849
    assert len(set.union(*LARGE))==6792
    counts=[]
    for i,S in enumerate(LARGE):
        assert len(S)==3396
        assert all(0<=min(p) and max(p)<=90 and sum(t in (0,90) for t in p)<2 for p in S)
        counts.append(connected(S))
        for j in range(3):
            U={rot(p,j) for p in S}
            pairs={(y,z) for x,y,z in U if x==0 and (90,y,z) in U}
            assert pairs=={(73 if not i else 38,45)}
    assert counts==[3438,3438]
    crossing=links()
    data=dict(n=BASE,anchors=sorted(ANCHORS),shifts=[sorted(map(offset,S)) for S in B],
              masks=[sorted(s) for s in LARGE],loops=LOOPS,dirs=DIR,
              paths=[routes(S,loop) for S,loop in zip(LARGE,LOOPS)],
              witnesses=crossing,edges=counts,shadowSizes=check_shadows(),minPair=separation(),
              moments=invariants(),dimensions=[log(t,BASE) for t in (2,3396,6792)])
    for bit in [0,1]:
        length=[]
        for i,p in enumerate(LOOPS[bit]):
            c=LOOPS[bit]
            key=''.join(str(DIR.index(sub(c[j],p))) for j in [i-1,(i+1)%len(c)])
            length.append(len(data['paths'][bit][key]))
        print('Component',bit,'cycle lengths',len(length),sum(length))
    print('PASS. Connected masks, 27 neighbours per cell excluded across colours, one crossing.')
    print('Transverse counts',data['shadowSizes'],'Dimensions',data['dimensions'])
    print('Best separation example',data['minPair'],'Intersections',crossing)
    (ROOT/'certificate.json').write_text(json.dumps(data,separators=(',',':'))+'\n',encoding='utf8')
    return data
if __name__=='__main__':run()

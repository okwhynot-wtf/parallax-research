"""Exact finite checks for Parallax. Python 3.10+, standard library only.

Run python verify.py. The report also supplies the geometry embedded in the viewer.
For the argument at arbitrary depth and the meaning of these checks see Proof.md.
"""
from collections import Counter, deque
from fractions import Fraction
from itertools import combinations, product
from math import log
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent
SEED = "011 021 112 122 135 142 152 222 225 235"
CYCLES = [
    "323 223 222 221 321 421 521 522 523 423",
    "212 112 122 123 124 134 234 233 232 332 322 312",
]
K33 = [
    "332 322 323 324 424", "332 432", "332 342 341 441",
    "424 423 523 522 521 421 431", "424 434 435 445 455 454 554 544 543 443 442",
    "431 441", "431 432", "432 442", "441 442"
]
DIR = [(s,0,0) for s in (-1,1)]+[(0,s,0) for s in (-1,1)]+[(0,0,s) for s in (-1,1)]


def read(s):
    return [tuple(map(int, v)) for v in s.split()]


def rot(v, i):
    return v[i:]+v[:i]


def add(a, b, k=1):
    return tuple(x+k*y for x,y in zip(a,b))


def sub(a,b):
    return add(a,b,-1)


A = {rot(v,i) for v in read(SEED) for i in range(3)}


def mask(parity):
    return {add(a,v) for a in A for v in product((0,2), repeat=3) if sum(v)//2%2 == parity}


def adj(p,S):
    for e in DIR:
        q = add(p,e)
        if q in S:
            yield q


def parts(S):
    free = set(S)
    out = []
    while free:
        u = min(free)
        free.remove(u)
        queue = [u]
        for p in queue:
            for q in adj(p,free):
                free.remove(q)
                queue.append(q)
        out.append(set(queue))
    return sorted(out,key=len,reverse=True)


def edgecount(S):
    return sum(1 for p in S for q in adj(p,S) if p < q)


def ports(S):
    return sorted((y,z) for x,y,z in S if x == 0 and (7,y,z) in S)


def projection(S,i):
    return Counter(rot(a,i)[1:] for a in S)


def differences(S):
    return Counter(sub(a,b) for a in S for b in S)


def moment(S):
    return Fraction(sum(x*y*z for x,y,z in S),len(S))


def graph_checks(P,Q):
    assert len(A)==28 and len(P)==len(Q)==112 and len(P & Q)==48
    for S in P,Q:
        assert all(0 <= min(p) and max(p) <= 7 and sum(t in (0,7) for t in p)<=1 for p in S)
        assert {rot(p,1) for p in S}==S
        assert edgecount(S)==150
    assert ports(P)==[(3,3),(4,3)] and ports(Q)==[(1,3),(2,3)]
    assert [len(c) for c in parts(P)]==[112]
    C = parts(Q)
    assert list(map(len,C))==[97,5,5,5]
    leaf = set(read("621 713 721 722 723"))
    for i in range(3):
        S = {rot(p,i) for p in leaf}
        assert S in C
        for y,z in ports(Q):
            assert rot((7,y,z),i) in S and rot((0,y,z),i) in C[0]
    v = (6,2,3)
    assert set(adj(v,P)) == {(5,2,3),(7,2,3)}
    H,L = parts(P-{v})
    assert len(H)==102 and len(L)==9
    assert (5,2,3) in H and (7,2,3) in L
    for y,z in ports(P):
        assert (0,y,z) in H and (7,y,z) in L
    assert all(projection(P,i)==projection(Q,i) for i in range(3))
    assert differences(P)==differences(Q)
    assert moment(Q)-moment(P)==2
    return dict(displacements=len(differences(P)), projection=sorted(projection(P,0).items()),
                xyz=[str(moment(s)) for s in (P,Q)], dustGroups=[sorted(s) for s in C],
                cutSide=sorted(L))


def path(S,u,v):
    prev={u:None}
    queue=deque([u])
    while queue:
        a=queue.popleft()
        if a==v:
            out=[]
            while a is not None:
                out.append(a)
                a=prev[a]
            return out[::-1]
        for b in sorted(adj(a,S)):
            if b not in prev:
                prev[b]=a
                queue.append(b)
    raise ValueError('No route')


def check_walk(w,S,loop=False):
    assert set(w)<=S and len(w)==len(set(w))
    assert all(sub(p,q) in DIR for p,q in zip(w,w[1:]+(w[:1] if loop else [])))


def routes(P):
    J=parts({p for p in P if min(p)>0 and max(p)<7})[0]
    assert len(J)==73
    arms=[ [rot(p,-i) for p in read(s)] for i in range(3) for s in ("033 043 143","733 723 623") ]
    turns={}
    for i,j in combinations(range(6),2):
        u,v=arms[i],arms[j]
        assert u[2] in J and v[2] in J
        w=u[:2]+path(J,u[2],v[2])+v[:2][::-1]
        check_walk(w,P)
        for k,p in enumerate(w):
            faces={2*a+(t==7) for a,t in enumerate(p) if t in (0,7)}
            assert faces==({i} if k<2 else {j} if k>=len(w)-2 else set())
        turns[str(i)+str(j)]=w
        turns[str(j)+str(i)]=w[::-1]
    for i in range(0,6,2):
        assert sub(arms[i+1][0],arms[i][0])==tuple(7*x for x in DIR[i+1])
    return turns


def refine(w,turns):
    out=[]
    for j,p in enumerate(w):
        i1=DIR.index(sub(w[j-1],p))
        i2=DIR.index(sub(w[(j+1)%len(w)],p))
        out.extend(add(q,p,8) for q in turns[str(i1)+str(i2)])
    return out


def lk(a,b):
    # Translate B by (1/4,1/4,1/4), then count crossings of A above B.
    # In xy, transverse crossings lie within the two unit intervals iff
    # these floor and ceiling tests pass. Parallel edges project separately.
    total=0
    for (x,y,z),(X,Y,Z) in zip(a,a[1:]+a[:1]):
        if z!=Z: continue
        for (u,v,w),(U,V,W) in zip(b,b[1:]+b[:1]):
            if w!=W or z<=w: continue
            if X!=x and V!=v and min(x,X)==u and y==max(v,V):
                total+=(X-x)*(V-v)
            if Y!=y and U!=u and min(y,Y)==v and x==max(u,U):
                total-=(Y-y)*(U-u)
    return total


def links(P,turns):
    a,b=map(read,CYCLES)
    for w in [a,b]:
        check_walk(w,P,True)
    assert set(a).isdisjoint(b)
    # Independent test using the rectangular disk at y=2.
    assert set(a)=={(x,2,z) for x in range(2,6) for z in range(1,4)
                    if x in (2,5) or z in (1,3)}
    on_disk={p for p in b if p[1]==2 and 2<=p[0]<=5 and 1<=p[2]<=3}
    assert on_disk=={(3,2,2)}
    j=b.index((3,2,2))
    assert (b[j-1],b[j+1])==((3,3,2),(3,1,2))
    levels=[]
    for depth in range(1,5):
        assert len(set(a+b))==len(a+b)
        for w in (a,b):
            assert all(sub(p,q) in DIR for p,q in zip(w,w[1:]+w[:1]))
        if depth<=3:
            for k in range(3):
                ra,rb=([rot(p,k) for p in w] for w in [a,b])
                assert abs(lk(ra,rb))==1 and lk(ra,rb)==lk(rb,ra)
        levels.append([len(a),len(b)])
        if depth<4:a,b=refine(a,turns),refine(b,turns)
    left=set(read('332 431 442'))
    right=set(read('424 432 441'))
    used=left|right
    edges=set()
    for line in K33:
        w=read(line)
        check_walk(w,P)
        assert not used.intersection(w[1:-1])
        used.update(w[1:-1])
        edges.add(frozenset((w[0],w[-1])))
    assert edges=={frozenset((p,q)) for p in left for q in right}
    return levels


def main():
    if not __debug__:
        raise SystemExit('Run without -O to enable the checks.')
    P,Q=mask(0),mask(1)
    data=graph_checks(P,Q)
    turns=routes(P)
    levels=links(P,turns)
    second={}
    for a,X in [('E',P),('O',Q)]:
        for b,Y in [('E',P),('O',Q)]:
            S={add(y,x,8) for x in X for y in Y}
            sizes=list(map(len,parts(S)))
            assert len(sizes)==(298 if b=='O' else 1 if a=='E' else 4)
            assert edgecount(S)==150*112+300
            assert len(S)==112**2 and (b=='E' or sizes[0]<=112)
            second[a+b]=dict(groups=len(sizes),largest=sizes[0])
    data.update(seed=read(SEED), even=sorted(P),odd=sorted(Q),turns=turns,
                cycles=list(map(read,CYCLES)),k33=list(map(read,K33)),directions=DIR,
                lengths=levels,depth2=second,dimension=log(112,8))
    (ROOT/'certificate.json').write_text(json.dumps(data,separators=(',',':'))+'\n',encoding='utf8')
    print(f"PASS. {len(P)} digits per mask. {data['displacements']} distinct displacement vectors.")
    print('Cycle lengths',levels,'\nLevel two',second)
    print('Digit xyz moments',data['xyz'],'\nHausdorff dimension',data['dimension'])


if __name__=='__main__':
    main()

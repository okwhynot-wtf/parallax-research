"""The two Parallax IV masks, generated with integer arithmetic."""
from itertools import product

N=13
SEED='051 052 152 225 235 236 336 346 445 446 465 466 566 567 666'
def rot(p,i=1):
    return p[i:]+p[:i]
def add(p,q):
    return tuple(x+y for x,y in zip(p,q))
def sub(p,q):
    return tuple(x-y for x,y in zip(p,q))
def vec(x):
    return tuple(map(int,x))
A={rot(vec(v),i) for v in SEED.split() for i in range(3)}
B=[{p for p in product((0,5),repeat=3) if sum(p)//5%2==b} for b in (0,1)]
D=[{add(a,t) for a,t in product(A,s)} for s in B]
DIR=[rot((k,0,0),j) for k in (-1,1) for j in range(3)]
def edges(S):
    return sorted((p,q) for p in S for d in DIR if p<(q:=add(p,d)) and q in S)

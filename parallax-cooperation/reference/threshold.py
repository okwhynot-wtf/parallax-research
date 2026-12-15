"""Exact integer bounds, an independent bridge check, and finite-depth examples."""
from itertools import product
from math import log
from fractions import Fraction
from pathlib import Path
import json
import numpy as np
import networkx as nx
from prism import P,D,ROOT,stream
from cuts import code, normalize
from verify import graph

raw=json.loads((ROOT/'cuts.json').read_text())
T,V=zip(*[(np.array(m['T'],dtype=object),np.array(m['v'],dtype=object)) for m in raw])

def check():
    for A,v in zip(T,V):
        assert A.shape==(31,31) and min(A.sum(axis=0))==33 and max(A.sum(axis=0))==221
        assert 1<=sum(v)<=711
        for i,j in [(i,j) for i in range(6) for j in range(i)]:
            masks=[s-1 for s in range(1,32) if bool(s&code(i))!=bool(s&code(j))]
            assert min(A[masks].sum(axis=0))>=1
        for B in T:
            C=A@B
            for i,row in enumerate(C):
                if i==7:
                    if max(row)<=1:continue
                assert max(row)<=8*min(row)
    # Pure integer certificate for growth under runs of ones.
    x=np.ones(31,dtype=object)@np.linalg.matrix_power(T[1],15)
    lo=Fraction(11734861507114,10**11)
    hi=Fraction(11734861507115,10**11)
    assert all(lo*a<b<hi*a for a,b in zip(x,x@T[1]))
    # Use the eight recurrent rows. Every row of this power is positive.
    ids=[0,1,3,5,15,23,29,30]
    R=np.linalg.matrix_power(T[1],5)[ids]
    assert np.all(R>0)
    assert np.all(103*R<R@T[0]) and np.all(R@T[0]<108*R)
    assert min(T[1][ids,:].sum(axis=0))>0
    # The +y singleton row is the only extra nonzero row and feeds itself.
    assert set(np.flatnonzero(T[1].sum(axis=1)))==set(ids+[7])
    assert np.all(T[1][7,ids]==0) and T[1][7,7]==1
    assert np.all(T[1][np.ix_(ids,ids)]@T[1][np.ix_(ids,ids)]>0)
    # Direct positive eigenvector bound must also account for the
    # exceptional row. Scale it against the recurrent coordinates.
    Q=np.linalg.matrix_power(T[1],6)
    assert np.all((Q@T[0])[ids]>103*Q[ids]+1)
    assert np.all((Q@T[0])[ids]<108*Q[ids]-1)
    # From the eigenvector equation in column 7 we have
    # (lambda-1)u_7 <= 221 max_{i in ids} u_i, so factor 8 suffices.
    assert max(abs((Q@T[0]-108*Q)[7]))*8 < min((108*Q-Q@T[0])[ids].flat)
    assert max(abs((Q@T[0]-103*Q)[7]))*8 < min((Q@T[0]-103*Q)[ids].flat)
    print('All 30 port-pair bounds, the product bounds and the spectral certificate passed.')
    print('lambda in',float(lo),float(hi),'  alpha =',log(float(lo),39))

def direct(b,c):
    # Assemble the actual two-level graph using boundary stubs, without
    # multiplying transfer matrices. Low-link DFS counts bridge signatures.
    g=graph(D[b])
    h=graph(D[c])
    from prism import DIR,sub
    ids={x:i for i,x in enumerate(g)}
    inner={x:i for i,x in enumerate(h)}
    nbr=[[] for _ in range(688*688)]
    def edge(i,j):
        nbr[i].append(j)
        nbr[j].append(i)
    e=[(inner[x],inner[y]) for x,y in h.edges]
    for k in range(688):
        for x,y in e: edge(688*k+x,688*k+y)
    for x,y in g.edges:
        r=DIR.index(sub(y,x))
        edge(ids[x]*688+inner[P[c][r]],ids[y]*688+inner[P[c][r^1]])
    n=len(nbr)
    sig=[0]*n
    for r in range(6): sig[688*ids[P[b][r]]+inner[P[c][r]]]=code(r)
    stamp=[0]*n
    low=[0]*n
    parent=[-1]*n
    stack=[(0,iter(nbr[0]))]
    stamp[0]=low[0]=clock=1
    found=np.zeros(32,dtype=object)
    while stack:
        x,it=stack[-1]
        y=next(it,None)
        if y is not None:
            if y==parent[x]:continue
            if stamp[y]: low[x]=min(low[x],stamp[y])
            else:
                clock+=1
                stamp[y]=low[y]=clock
                parent[y]=x
                stack.append((y,iter(nbr[y])))
            continue
        stack.pop()
        if x:
            z=parent[x]
            if low[x]>stamp[z]:found[normalize(sig[x])]+=1
            low[z]=min(low[z],low[x])
            sig[z]|=sig[x]
    assert clock==n and sig[0]==63
    assert np.all(found[1:]==V[b]+T[b]@V[c])
    print(f'{b}{c}: {n:,} vertices. {sum(found[1:]):,} all-level port bridges. 31 counts match.')

if __name__=='__main__':
    assert __debug__
    check()
    for b,c in product([0,1],repeat=2):direct(b,c)

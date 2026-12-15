"""Run the four-neighbour rule with shuffled labels on a two-level component.

The lower boundary keeps static neighbours as stubs. Their clocks are disabled.
Only the induced neighbourhoods of real sites are queried. The simulation sees
no levels or coordinates. Its event log is checked against the original links.
"""
from fractions import Fraction as F
from collections import Counter
import csv,random
from incidence import selected,coarser,M
from cooperation import ROOT

T=1000.0
SEED=128133
size=711
B,C=M[1],M[0]

def prepare():
    cross=list(selected(B,C,4))
    cells=sorted({v for j,v,k in cross})
    offset={v:(1+i)*size for i,v in enumerate(cells)}
    n=size*(1+len(cells))
    assert n==95274
    # Reproducible permutation of the real sites. The new names carry no
    # geometric information. Build an adjacency list of unmarked neighbours.
    names=list(range(n))
    random.Random(SEED).shuffle(names)
    links=[set() for _ in range(n)]
    boundary=[]
    def edge(i,j):
        links[names[i]].add(names[j])
        links[names[j]].add(names[i])
    for j,k in B.sides:
        edge(j,k)
    for v in cells:
        h=offset[v]
        for j,k in C.sides:
            edge(h+j,h+k)
        for j,row in enumerate(C.near):
            if len(row)==3:
                boundary.append(names[h+j])
    above={}
    for j,v,k in cross:
        i=offset[v]+k
        above[names[i]]=names[j]
        edge(i,j)
    # Distinct one-edge stubs suffice, since each has only one coarser neighbour.
    for u in boundary:
        links[u].add(len(links))
        links.append({u})
    detected={}
    for x in range(n):
        assert 1<=len(links[x])<=4
        y=coarser(links,x)
        if y is not None:
            detected[x]=y
    assert detected==above and len(above)==162
    assert len(boundary)==133*162
    print(f'{n:,} shuffled sites, {len(above)} detected interlevel links, {len(boundary):,} inactive boundary links.')
    rng=random.Random(SEED+1)
    initial={u for j,u in enumerate(names) if rng.randrange(25 if j<size else 3049)==0}
    print('Initial counts',len(initial.intersection(names[:size])),len(initial.intersection(names[size:])))
    return links,n,initial,names,above

def simulate(links,n,initial):
    rng=random.Random(SEED+2)
    gaps=sorted(initial)
    missing=set(gaps)
    t=0.
    # Slot proposals from each gap have rate 1/4 per occupied slot.
    while True:
        t+=rng.expovariate(len(gaps))
        if t>=T:
            return
        i=rng.randrange(len(gaps))
        x=gaps[i]
        slot=rng.randrange(4)
        if slot>=len(links[x]):
            continue
        y=sorted(links[x])[slot]
        if y>=n or y in missing:
            continue
        if y==coarser(links,x):
            num,den=127,128
        elif x==coarser(links,y):
            num,den=1,128
        else:
            num,den=1,2
        if rng.getrandbits(den.bit_length()-1)>=num:
            continue
        missing.remove(x)
        missing.add(y)
        gaps[i]=y
        yield t,x,y,num,den

def replay(names,above):
    inverse={u:i for i,u in enumerate(names)}
    missing=set(map(int,(ROOT/'four-initial.txt').read_text().split()))
    budget=len(missing)
    t=0.
    counts=Counter()
    with (ROOT/'four-exchanges.csv').open() as f:
        for s,x,y,p,q in list(csv.reader(f))[1:]:
            assert t<float(s)<T
            t=float(s)
            x,y=int(x),int(y)
            assert x in missing and y not in missing
            u,v=inverse[x],inverse[y]
            a,b=1+int(u>=size),1+int(v>=size)
            if a==b:
                assert u//size==v//size
                mask=B if a==1 else C
                assert set(mask.edges[u%size])&set(mask.edges[v%size])
                assert F(int(p),int(q))==F(1,2)
            else:
                fine,coarse=(x,y) if a==2 else (y,x)
                assert above[fine]==coarse
                assert F(int(p),int(q))==F(127 if a==2 else 1,128)
            counts[a,b]+=1
            missing.remove(x)
            missing.add(y)
            assert len(missing)==budget
    assert len(counts)==4
    print(f'Replayed {sum(counts.values()):,} swaps with {budget} gaps in {T:g} time units.',dict(sorted(counts.items())))

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions.')
    links,n,initial,names,above=prepare()
    (ROOT/'four-initial.txt').write_text(' '.join(map(str,sorted(initial)))+'\n',encoding='ascii')
    with (ROOT/'four-exchanges.csv').open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['time','join_repaired','join_opened_as_gap','accept_numerator','accept_denominator'])
        w.writerows(simulate(links,n,initial))
    replay(names,above)

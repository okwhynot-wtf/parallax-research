"""Two-level continuous-time sample. An exact simulation of the exchange law
on the finite graph with a reflecting outer boundary. Records all actual swaps.
"""
import csv,math
from collections import Counter
import numpy as np
from cooperation import A,Z,M,ROOT,rate
SEED=20261216
RUN=500.
BASE=711
TOTAL=BASE*(1+688)
N0=1
N1=0
B,C=M[N0],M[N1]

def adjacency():
    # IDs 0..710 are first-level joins. Joins in a second-level copy
    # in cell i start at 711*(1+i).
    inner=np.asarray(B.sides,dtype=np.int32)
    outer=np.asarray(C.sides,dtype=np.int32)[None,:,:]+BASE*np.arange(1,689,dtype=np.int32)[:,None,None]
    cross=np.array([(j,BASE*(v+1)+k) for j,v,k in B.vertical(C)],np.int32)
    pairs=np.concatenate([inner,outer.reshape(-1,2),cross])
    tab=np.full((TOTAL,7),-1,np.int32)
    dirs=np.concatenate([pairs,pairs[:,::-1]])
    dirs=dirs[np.argsort(dirs[:,0],kind='stable')]
    left=dirs[:,0]
    start=np.maximum.accumulate(np.where(np.r_[True,left[1:]!=left[:-1]],np.arange(len(left)),0))
    slot=np.arange(len(left))-start
    assert max(slot)==6 and min(np.bincount(left))>=1
    tab[left,slot]=dirs[:,1]
    return tab

def simulate():
    tab=adjacency()
    rng=np.random.default_rng(SEED)
    p1=float(Z/(1+Z))
    p2=float(Z/(A+Z))
    down=np.concatenate((rng.random(BASE)<p1,rng.random(TOTAL-BASE)<p2))
    bad=list(map(int,np.flatnonzero(down)))
    initial=bad.copy()
    t=0.
    count=Counter()
    history=[]
    level1=sum(k<BASE for k in bad)
    integral=0.
    while t<RUN:
        dt=rng.exponential(1/len(bad))
        integral+=level1*min(dt,RUN-t)
        t+=dt
        if t>=RUN:break
        i,slot=rng.integers(len(bad)),rng.integers(7)
        u=bad[i]
        v=int(tab[u,slot])
        if v<0 or down[v]:continue
        l,r=int(u>=BASE)+1,int(v>=BASE)+1
        accept=.5 if l==r else float((A if l>r else 1)/(1+A))
        if rng.random()>=accept:continue
        down[u],down[v]=False,True
        bad[i]=v
        count[l,r]+=1
        level1+=l-r
        history.append((t,u,v))
    assert len(bad)==len(initial)==down.sum() and level1==down[:BASE].sum()
    print(f'{TOTAL:,} join sites, {np.count_nonzero(tab>=0)//2:,} exchange pairs.')
    print('Expected missing at levels 1 and 2',BASE*p1,(TOTAL-BASE)*p2)
    print('Initial sample counts',sum(i<BASE for i in initial),sum(i>=BASE for i in initial))
    print('Fixed number of vacancies',len(bad),'time average at level one',integral/RUN)
    print('Time units',RUN,'exchanges',len(history),'by level',dict(sorted(count.items())))
    print('Final counts',level1,len(bad)-level1)
    return initial,history

def replay(initial,events):
    # Regenerate neighbour relations directly from the two masks,
    # independently of the simulation's 7-slot array.
    vertical={(j,BASE*(v+1)+k) for j,v,k in B.vertical(C)}
    bad=set(initial)
    first=sum(k<BASE for k in bad)
    sizes=[first]
    old=0
    for t,u,v in events:
        assert old<t<RUN and 0<=u<TOTAL and 0<=v<TOTAL and u in bad and v not in bad
        old=t
        i,j=sorted((u,v))
        if i<BASE<=j:
            assert (i,j) in vertical
        else:
            assert i//BASE==j//BASE
            cells=(C if i>=BASE else B).edges
            assert len(set(cells[i%BASE])&set(cells[j%BASE]))==1
        bad.remove(u)
        bad.add(v)
        first+=int(v<BASE)-int(u<BASE)
        assert len(bad)==len(initial)
        sizes.append(first)
    print('Verified every exchange, first-level missing range',min(sizes),max(sizes))

def read():
    initial=list(map(int,(ROOT/'initial.txt').read_text().split()))
    with (ROOT/'exchanges.csv').open() as f:
        events=[(float(t),int(i),int(j)) for t,i,j in list(csv.reader(f))[1:]]
    return initial,events

if __name__=='__main__':
    if not __debug__: raise RuntimeError('Enable assertions.')
    initial,events=simulate()
    (ROOT/'initial.txt').write_text(' '.join(map(str,initial))+'\n',encoding='ascii')
    with (ROOT/'exchanges.csv').open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['time','join_repaired','join_opened_as_gap'])
        w.writerows(events)
    assert read()==(initial,events)
    replay(*read())

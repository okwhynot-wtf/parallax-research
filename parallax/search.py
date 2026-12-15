"""Replay the selected annealing run with the Python standard library.
The discovery sweep used a compiled version of this score and several cube
sizes and seeds. Here the target is used only to recognise when to stop.
See README.md for the selection process and the limits of this heuristic.
"""
from itertools import product
from math import exp
from random import Random
from verify import A as TARGET


def score(n,A,unit,maps,Z,labels,Q,offset):
    cnt=len(A)*4
    total=0
    allrows=0
    # In the even mask count components and matched boundary positions.
    # In the odd mask put a copy next to each face, i.e. walk on the torus.
    # Track a lifted box offset as three signed coordinates in base 1024.
    # A conflict signals a path to a translated copy of the same vertex.
    for parity in (0,1):
        k=0
        for i in range(len(A)):
            for v in range(4):
                j=A[i]+maps[parity][v]
                Z[j]=1
                Q[cnt+k]=j
                labels[j]=0
                k+=1
        components=0
        wind=0
        rows=0
        border=0
        biggest=0
        for i in range(cnt):
            j=Q[cnt+i]
            if labels[j]: continue
            components+=1
            labels[j]=1
            offset[j]=0
            Q[0]=j
            u=0
            v=1
            while u<v:
                j=Q[u];u+=1
                for ax in range(3):
                    shift=unit[ax];pos=(j//shift)%n
                    for d in (-1,1):
                        adj=j+d*shift
                        jump=0
                        if pos+d<0 or pos+d==n:
                            adj-=d*n*shift
                            if parity==0:
                                if d==1 and Z[adj]:
                                    rows+=1
                                    border|=1<<ax
                                continue
                            jump=d*(1024**ax)
                        if not Z[adj]: continue
                        if not labels[adj]:
                            Q[v]=adj;v+=1
                            offset[adj]=offset[j]+jump
                            labels[adj]=1
                        elif parity and offset[adj]!=offset[j]+jump:
                            wind+=1
            biggest=max(biggest,v)
        for i in range(cnt):
            Z[Q[cnt+i]]=0
        if parity==0:
            total=20*(components-1)+0.3*(cnt-biggest)+50*((border&1==0)+(border&2==0)+(border&4==0))+max(0,6-rows)*2
            allrows=rows
            cc=components
        else:
            total+= (40+0.9*wind+0.1*biggest if wind else 0)
    return total,cc,components,wind,allrows,biggest

def search(n=8,t=2,seed=28,cycles=2):
    rng=Random(seed)
    unit=[n*n,n,1]
    def idx(a):
        return a[0]*n*n+a[1]*n+a[2]
    maps=[[idx(a)*t for a in product(range(2),repeat=3) if sum(a)%2==p] for p in (0,1)]
    Z=[0]*(n**3)
    labels=Z.copy();Q=Z*2;offset=Z.copy()
    # Reject anchor orbits that would produce duplicate digits.
    diff=set(a-b for a in maps[0] for b in maps[0])
    orbits=[]
    last=n-t-1
    for p in product(range(n-t),repeat=3):
        if sum(i==0 or i==last for i in p)>=2: continue
        if p>min(p[1:]+p[:1],p[2:]+p[:2]): continue
        group=sorted(set(idx(p[i:]+p[:i]) for i in range(3)))
        if any(a-b in diff for a in group for b in group if a!=b):continue
        orbits.append(group)
    forb=[{j for j,H in enumerate(orbits) if any(a-b in diff for a in G for b in H)} for G in orbits]
    best=1e9
    for cyc in range(cycles):
        cur=set()
        for i in rng.sample(range(len(orbits)),len(orbits)):
            if not forb[i]&cur: cur.add(i)
        prev=1e8
        for k in range(7000):
            j=rng.randrange(len(orbits))
            new=cur-{j} if j in cur else cur-forb[j]|{j}
            if not new:continue
            A=[i for h in new for i in orbits[h]]
            metrics=score(n,A,unit,maps,Z,labels,Q,offset)
            cost=metrics[0]+len(A)*0.19+metrics[-1]*0.10+5*metrics[-1]/len(A)
            temp=10*(1-k/7000)**2+0.25
            if cost<prev or rng.random()<exp((prev-cost)/temp):
                cur=new;prev=cost
                if cost<best:
                    best=cost
                    if metrics[0]==0:
                        found={(i//(n*n),i//n%n,i%n) for i in A}
                        print(f'Step {cyc*7000+k+1}, {len(A)} anchors, score {cost:.3f}')
                        if found==TARGET:
                            print('Reproduced all 28 Parallax anchors.')
                            return found
    raise RuntimeError('Target not encountered in this replay. Use verify.py to check the fixed recipe.')


if __name__=='__main__':
    search()

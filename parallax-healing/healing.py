"""Dynamic Memory Prism. Reproduce the finite calculations from the contact matrices."""
from pathlib import Path
from fractions import Fraction
from itertools import islice, cycle
import csv,json,math
import numpy as np
from reference.prism import stream,D,DIR,add,P

ROOT=Path(__file__).resolve().parent
data=json.loads((ROOT/'reference'/'cuts.json').read_text())
T,V=zip(*[(np.asarray(x['T'],dtype=object),np.asarray(x['v'],dtype=object)) for x in data])
LO=Fraction(11734861507114,10**11)
HI=Fraction(11734861507115,10**11)
LAMBDA=float((LO+HI)/2)
MESSAGE='10110100'
def down(t,initial=1,death=1,repair=1):
    if t<0 or death<=0 or repair<=0 or not 0<=initial<=1: raise ValueError('invalid rate or time')
    q=death/(death+repair)
    return q+(initial-q)*math.exp(-(death+repair)*t)

def crossing(k,initial=1,death=1,repair=1,lam=LAMBDA):
    """Time at which the single-channel off probability meets the threshold."""
    q=death/(death+repair)
    threshold=lam**(-1/k)
    if threshold==initial:return 0
    if not min(q,initial)<threshold<max(q,initial):return math.inf
    return math.log((initial-q)/(threshold-q))/(death+repair)
RECOVERY=crossing(7)
LOSS=crossing(6,0)

def concentration(n=400):
    """Exact new and cumulative pivotal counts for the two x ports."""
    z=np.ones(31,dtype=object)
    x=np.asarray([int(bool(i&1)!=bool(i&2)) for i in range(1,32)],dtype=object)
    total=0
    for j,b in enumerate(islice(stream(cycle(MESSAGE)),n),1):
        count=int(x@V[b])
        total+=count
        yield j,b,int(min(z)),count,total
        z=z@T[b]
        x=x@T[b]
        assert max(z)<=9*min(z) and min(z)>=33**j

def logcount(n,count,q,k):
    return math.log10(count)+k*n*math.log10(q)

def spectral_check():
    # Ratio bounds for the spectral radius, using integer arithmetic.
    row=np.ones(31,dtype=object)@np.linalg.matrix_power(T[1],15)
    assert all(LO*x<y<HI*x for x,y in zip(row,row@T[1]))
    assert 2**6<LO<HI<2**7
    assert min(np.sum(T[0],axis=0))==min(np.sum(T[1],axis=0))==33
    assert 33**2>688
    print('Spectral enclosure',float(LO),float(HI))
    print('Channels per level at equal rates',math.log2(LAMBDA))
    print('Minimum repair/break ratio for 7n, equilibrium',LAMBDA**(1/7)-1)
    print('7n all off, recovery time',RECOVERY)
    print('6n all on, time through which it survives',LOSS)
    print('Fast repair at a=688, exceptional time dimension',math.log(LAMBDA,688))
    for initial,k,val in [(1,7,RECOVERY),(0,6,LOSS)]:
        assert abs(down(val,initial)**k * LAMBDA-1)<2e-14
        for h in [-1e-4,1e-4]:
            assert (down(val+h,initial)**k*LAMBDA<1)==(h>0 if initial==1 else h<0)
    assert math.isinf(crossing(6)) and math.isinf(crossing(7,0))

def finite_counts():
    import networkx as nx
    edges=0
    for b in (0,1):
        g=nx.Graph()
        g.add_nodes_from(sorted(D[b]))
        g.add_edges_from((p,add(p,d)) for p in sorted(D[b]) for d in DIR[1::2] if add(p,d) in D[b])
        assert len(g)==688 and g.number_of_edges()==711
        # Count directly the bridges separating each of the 15 pairs.
        bridges=list(nx.bridges(g))
        sides=[]
        for u,v in bridges:
            g.remove_edge(u,v)
            side=nx.node_connected_component(g,u)
            sides.append({k for k,p in enumerate(P[b]) if p in side})
            g.add_edge(u,v)
        for i in range(6):
            for j in range(i):
                brute=sum((i in s)!=(j in s) for s in sides)
                calc=sum(n for s,n in enumerate(V[b],1) if bool(s&(1<<i))!=bool(s&(1<<j)))
                assert brute==calc
                edges+=1
    print('Direct bridge counts verified on',edges,'mask and port-pair choices.')

def generators():
    from scipy.linalg import expm
    # A chain on the number of live channels. Removing state zero gives
    # the probability of remaining above zero throughout the interval.
    trials=0
    summary=[]
    for m in [1,6,7,12,14,21,28,35,42]:
        for death,repair in [(1.,1.),(1.,.4),(1.,1.7)]:
            Q=np.zeros((m+1,m+1))
            for j in range(m+1):
                if j:Q[j,j-1]=j*death
                if j<m:Q[j,j+1]=(m-j)*repair
                Q[j,j]=-Q[j].sum()
            for t in [.05,.47,RECOVERY,4]:
                F=expm(t*Q)
                for initial in (0,1):
                    q=down(t,initial,death,repair)
                    pred=np.array([math.comb(m,j)*(1-q)**j*q**(m-j) for j in range(m+1)])
                    assert np.max(abs(F[0 if initial else m]-pred))<1.e-11
                    trials+=1
            q=death/(death+repair)
            pi=np.array([math.comb(m,j)*(1-q)**j*q**(m-j) for j in range(m+1)])
            assert np.max(abs(pi@Q))<1.e-11
            # Add an absorbing state through the existing column zero.
            R=Q.copy()
            R[0,:]=0
            hit=float(pi@expm(R)[:,0])
            bound=(1+m*repair)*q**m
            assert q**m*(1-1e-10)<=hit<=bound*(1+1e-10)
            assert math.isclose(hit,1-pi[1:]@expm(Q[1:,1:])@np.ones(m),abs_tol=1e-11)
            if death==repair:summary.append([m,q**m,hit,bound])
    print('Transient binomial distributions verified against',trials,'generator cases.')
    print('One-unit interval bounds verified on 27 stationary chains.')
    with (ROOT/'outages.csv').open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['channels','off_at_instant','ever_off_in_one_unit','entry_bound'])
        w.writerows(summary)

def write_counts():
    with (ROOT/'levels.csv').open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['n','label','L_previous','x_new','x_total','log10_mean_new_6n_stationary','log10_mean_new_7n_stationary','log10_mean_new_7n_at_recovery'])
        for j,b,L,c,total in concentration():
            row=[j,b,L,c,total,logcount(j,c,.5,6),logcount(j,c,.5,7),logcount(j,c,down(RECOVERY),7)]
            w.writerow(row)
            if j in [1,10,100,400]:print(f'Level {j}, log10 mean new essential x joins down: 6n {row[-3]:.6f}, 7n {row[-2]:.6f}, 7n at threshold {row[-1]:.6f}')
    with (ROOT/'transient.csv').open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['time','channel_off_from_off','channel_off_from_on','lambda_q7_rebuilding','lambda_q6_decaying'])
        for t in sorted([i/100. for i in range(501)]+[LOSS,RECOVERY]):
            w.writerow([t,down(t),down(t,0),LAMBDA*down(t)**7,LAMBDA*down(t,0)**6])
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions.')
    spectral_check()
    finite_counts()
    generators()
    write_counts()

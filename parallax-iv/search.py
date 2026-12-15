"""Optional search for disjoint self-similar masks. Uses numpy + numba."""
import numpy as np
from itertools import product
from numba import njit
import sys
@njit
def score(R,vox,adj,roll,U,Q,seen,idx,prefer):
    k=0
    for i in range(len(R)):
        if R[i]:
            for v in vox[i]:
                if v<0:break
                U[v]=1+(k%2)
                idx[k]=v
                k+=1
    if k==0:return 1e8
    ports=0;edge=0;comps=0;largest=np.zeros(2,np.int32)
    for j in range(k):
        a=idx[j]
        if seen[a]: continue
        Q[0]=a; seen[a]=1; start=0;end=1;comps+=1
        while start<end:
            u=Q[start];start+=1
            for m in range(6):
                v=adj[u,m]
                if v<0:
                    if U[roll[u,m]]:ports+=1
                elif U[v]:
                    edge+=1
                    if not seen[v]:seen[v]=1;Q[end]=v;end+=1
        r=U[a]-1
        largest[r]=max(end,largest[r])
    for j in range(k):
        U[idx[j]]=0;seen[idx[j]]=0
    return (comps-2)*22+(k-largest.sum())*.45+max(0,12-ports)*4+(k*.032-edge*.002)*prefer
@njit
def run(n,vox,forbid,adj,roll,seed,cycles,steps,prefer):
    np.random.seed(seed)
    M=len(vox); U=np.zeros(n**3,np.int32);seen=np.zeros_like(U);Q=U.copy();idx=U.copy()
    best=1e9;opt=np.zeros(M,np.int32)
    for r in range(cycles):
        cur=np.zeros(M,np.int32);val=1e9
        for k in range(steps):
            j=np.random.randint(M)
            cand=cur.copy()
            if cur[j]:
                cand[j]=0
            else:
                for f in forbid[j]:
                    if f<0:break
                    cand[f]=0
                cand[j]=1
            sc=score(cand,vox,adj,roll,U,Q,seen,idx,prefer)
            if sc<val or np.random.rand()<np.exp((val-sc)/(12*(1-k/steps)**2+.17)):
                cur=cand;val=sc
                if val<best:
                    best=val;opt=cur.copy()
        if best<15:return opt,best
    return opt,best
def solve(n,t,seed,cycles,steps,prefer=1.0):
    def flat(p):return p[0]*n*n+p[1]*n+p[2]
    def rot(p):return sorted(set(p[i:]+p[:i] for i in range(3)))
    moves=[np.array(tup) for tup in product(range(-1,2),repeat=3) if sum(map(abs,tup))==1]
    idx=np.arange(n**3).reshape((n,n,n))
    adj=np.array([np.roll(idx,s,i).ravel() for i in range(3) for s in [-1,1]],np.int32).T.copy()
    roll=adj.copy()
    for i in range(3):
        for j,v in enumerate((n-1,0)):adj[np.where(np.indices(idx.shape)[i].ravel()==v)[0],2*i+j]=-1
    sh=np.array([v for p in [0,1] for v in product((0,t),repeat=3) if sum(v)//t%2==p],np.int32).reshape(2,4,3).transpose(1,0,2).reshape(8,3)
    R=[];V=[];C=[]
    for a in product(range(n-t),repeat=3):
        if sum(i==0 or i==n-t-1 for i in a)>=2 or a!=min(rot(a)):continue
        v=[flat(q) for p in rot(a) for q in (np.array(p)+sh)]
        c=set(v[1::2]);s=set(v[::2])
        if len(set(v))<len(v) or set(roll[list(s)].ravel())&c:continue
        V.append(v);R.append(a);C.append((s,c))
    H=[set() for a in R]
    for i,(s,c) in enumerate(C):
        vv=set(roll[list(s)].ravel())|set(v for v in s|c)
        ww=set(roll[list(c)].ravel())|set(v for v in s|c)
        for j,(f,g) in enumerate(C):
            if vv&g or ww&f:H[i].add(j)
    m=max(map(len,H))
    forbid=np.array([sorted(row)+[-1]*(m-len(row)) for row in H],np.int32)
    vox=np.array([row+[-1]*(24-len(row)) for row in V],np.int32)
    ans,sc=run(n,vox,forbid,adj,roll,seed,cycles,steps,prefer)
    print(n,t,round(sc,3),' '.join(''.join('0123456789ABCDEF'[x] for x in a) for bit,a in zip(ans,R) if bit),flush=True)
if __name__=='__main__':
    for n in range(7,16):
        for t in range(2,(n+1)//2):
            solve(n,t,761,22,4800)

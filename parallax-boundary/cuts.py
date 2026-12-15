"""Single contact propagation on all 31 unordered bipartitions of six ports."""
import networkx as nx
import numpy as np
from prism import D,DIR,P,add,sub
from verify import graph

def code(i):
    return 1<<i

def normalize(mask):
    return min(mask,63-mask)

def label(i):
    return ''.join(str(j) for j in range(6) if code(j)&i)

def matrices(b):
    g=graph(D[b])
    ports=P[b]
    # Collapse each component outside one cell to a point. A component
    # touching both sides of a split restores the lost connection.
    T=np.zeros((32,32),dtype=np.int64)
    v=np.zeros(32,dtype=np.int64)
    for x in g:
        outs=[(x,DIR.index(sub(p,x))) for p in g[x]]
        sides=[]
        for s in nx.connected_components(nx.restricted_view(g,[x],[])):
            dirs=sum(code(i) for _,i in outs if add(x,DIR[i]) in s)
            terms=sum(code(i) for i,p in enumerate(ports) if p in s)
            sides.append((dirs,terms))
        if x in ports:
            j=ports.index(x)
            sides.append((code(j),code(j)))
        assert sum(t for _,t in sides)==63
        for split in range(1,32):
            if any(0<(d&split)<d for d,_ in sides):continue
            key=normalize(sum(t for d,t in sides if d&split))
            T[key,split]+=1
    h=g.copy()
    for x,y in list(nx.bridges(g)):
        h.remove_edge(x,y)
        s=nx.node_connected_component(h,x)
        k=normalize(sum(code(i) for i,p in enumerate(ports) if p in s))
        v[k]+=1
        h.add_edge(x,y)
    return T[1:,1:],v[1:]

if __name__=='__main__':
    import json
    from prism import ROOT
    m=[]
    for b in [0,1]:
        T,v=matrices(b)
        m.append(dict(T=T.tolist(),v=v.tolist()))
        print(b,'eigenvalues',sorted(np.linalg.eigvals(T),key=abs,reverse=True)[:8])
        S=np.nonzero(T.sum(axis=1)+v)[0]
        print([label(i+1) for i in S])
        print('v',v[S])
        print('T',T[np.ix_(S,S)])
        print('column sums',T.sum(axis=0))
    (ROOT/'cuts.json').write_text(json.dumps(m),encoding='utf8')

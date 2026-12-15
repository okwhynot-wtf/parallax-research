"""Optional extension to the eight-cycle corridors with path two's last step fixed."""
from routes import OLD,Z,census,check,digits,BASE,BIG
from pieces import models,Piece,DIR,THREE,HALVES,cut_edges
from compact import add,mask,ports,graph,nx,sub
from check import ORDERED,PROTECTED
from itertools import product


def endpoint(k,i,p,t,G):
    path=OLD[k]
    x=add(p,t)
    candidates=list(Z[k].predecessors(p) if i==-1 else Z[k][p])
    if (k,i)==(1,-1):
        candidates=[path[-2]]
    fixed=set(G[x])-{add(t,path[-2 if i==-1 else 1])}
    assert x not in ports(set(G))
    labels=set()
    for u in candidates:
        z=add(u,t)
        if z not in fixed:
            labels.add(''.join(sorted(str(DIR.index(sub(y,x))) for y in fixed|{z})))
    return labels


def verify_routes():
    from compact import CORNERS
    check()
    assert census(1)==704718614097882075243
    allpairs=[]
    for b,m in enumerate(models()):
        G=graph(mask(b))
        assert [len(graph(digits(BIG,b))[q]) for q in ports(mask(b))]==[1,1,1,2,1,1]
        moves={add(t,p) for t in CORNERS[b] for path in OLD for p in path}
        assert not set.union(*(set(q) for q in nx.cycle_basis(G)))&moves
        possible={}
        for t,k,i in product(CORNERS[b],range(2),[0,-1]):
            p=OLD[k][i]
            choices=endpoint(k,i,p,t,G)
            possible[add(t,p)]=choices
            allowed={(0,0):{'015','013'},(0,-1):{'015','125','145'},
                     (1,0):{'123','235'},(1,-1):{'0123'}}
            assert choices<=allowed[k,i]
        for s in ['125','145','235']:
            p=Piece(b,s)
            assert p.center() in ('015','12s','024')
            for x in s:
                assert any(p.T.degree[k]==2 and k not in p.r for k in p.path(x,p.meet)[1:-1])
            m[s]=p
        for s,p in m.items():
            if len(s)!=3 or p.meet in p.r:
                continue
            if p.meet in possible:
                assert p.center()=='015' and possible[p.meet]<={'015','125','145'}
            elif len(p.meet)==2:
                assert p.center()=='12s'
            else:
                assert p.meet not in moves
        straight={}
        for s in ORDERED:
            p=m[''.join(sorted(s))]
            L=p.path(*s)
            straight[s]={p.leg[v,p.port[v,u][1]]+p.leg[v,p.port[v,w][1]]
                         for u,v,w in zip(L,L[1:],L[2:]) if v not in p.r and p.T.degree[v]==2 and v not in moves}
            if s in PROTECTED:
                scan={p.ty[k] for k in L if k not in p.r and p.T.degree[k]==3 and k not in moves}
                assert {'024','345'}<=scan
                if s in ('23','32'):
                    assert '03s' in scan
        allpairs.append(straight)
    for abc in product([0,1],repeat=3):
        for s in ORDERED:
            cur={s}
            for b in abc:
                cur=set().union(*(allpairs[b][v] for v in cur))
            assert PROTECTED<=cur
    print('Corridor checks passed for the restricted 704718614097882075243 recipes.')
    print('240 three-step directed passage tests, all four required orientations present.')


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    verify_routes()

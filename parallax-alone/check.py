"""Check the local facts used in Alone.md. Run with assertions enabled."""
from pieces import (ROOT,DIR,PAIRS,THREE,HALVES,SPLIT,cut_edges,models,mask,
                    graph,ports,add,nx,json,product,permutations)
from compact import MOVES,CORNERS,envelope,OFFSETS,interior

ORDERED = [''.join(p) for p in permutations('012345',2)]
EXPECTED = [
    ['1','024','024','024','024','024','015','024','s','024','015','024'],
    ['024','015','024','12s','024','4','024','4','024','12s','024','4'],
]
# A one-character output denotes a triangle. The character is its F arm.
RINGS = {('013','135'), ('245','34s'), ('234','245','34s')}
PROTECTED = {'01','10','23','32'}


def bend_checks(b):
    # Any subset of the fifteen changes acts by renaming the degree-two
    # cells. Only the centres of the changes and their neighbours can turn.
    S=mask(b)
    g=graph(S)
    E=envelope(b)
    h=graph(E)
    assert len(E)==672 and ports(S)==ports(E)
    assert all(0<=min(x) and max(x)<=38 and sum(c in (0,38) for c in x)<=1 for x in E)
    affected=set()
    for (u,v),t in product(MOVES,CORNERS[b]):
        a,z=add(u,t),add(v,t)
        assert a in S and z not in S
        feet=set(h[a])
        assert feet==set(g[a])==set(h[z]) and len(feet)==2
        assert all(g.degree[q]==2 and interior(q) for q in feet|{a})
        assert interior(z) and not affected&(feet|{a,z})
        affected |= feet|{a,z}
    assert len(affected)==240
    assert all(set(g[x])==set(h[x]) for x in S-affected)
    assert not affected&set(ports(S))
    for r in nx.cycle_basis(g):
        assert not affected&set(r)
    return affected


def audit_template(p,affected):
    assert all(k in RINGS for k in p.labels.values())
    assert all(p.ty[k] in PAIRS+THREE or len(p.ty[k])==1 for k in p.ty)
    assert set(p.s)=={v for v in p.T if isinstance(v,str)}
    for k in p.r:
        # For every expandable corner the leg which will go to F at the
        # next split must be a ring leg, not the external leg.
        attach={p.name(k,u):p.port[k,u] for u in p.T[k]}
        assert len(attach)==p.T.degree[k] and all(p.H.degree[v] in (2,3) for v in p.r[k])
        assert {v for v in p.r[k] if p.H.degree[v]==3}=={v for v,c in attach.values()}
        for s,(a,c) in attach.items():
            if s in ('013','234','34s'):
                assert p.leg[a,c] != ('1' if s=='013' else '4')
        if len(attach)==3:
            assert set(attach)=={'234','245','34s'}
            for s in ['234','34s']:
                u=attach[s][0]
                v,=[v for v in p.H[u] if p.leg[u,v]=='4']
                while p.H.degree[v]==2:
                    z,=set(p.H[v])-{u}
                    u,v=v,z
                assert v==attach['245'][0]
    if len(p.s)==2:
        return
    output=EXPECTED[p.bit][THREE.index(p.s)]
    c=p.center()
    if len(output)==1:
        assert isinstance(c,dict)
        assert set(c.values())=={'234','245','34s'} and c[output]=='245'
    else:
        assert c==output
        for d in p.s:
            route=p.path(d,p.meet)
            assert any(p.T.degree[k]==2 and k not in p.r and k not in affected for k in route[1:-1])


def marks(p,x,y):
    # D for the two-port ring AD, W for the two-port ring WF.
    # T for the three-port ring. L and R mark the leading or trailing
    # expanding end or distinguished arm, S the unused side arm.
    out=[]
    L=p.path(x,y)
    for a,k,c in zip(L,L[1:],L[2:]):
        if k in p.r:
            if p.T.degree[k]==2:
                left=p.name(k,a)
                if p.labels[k]==('013','135'):
                    out.append('D'+('L' if left=='013' else 'R'))
                else:
                    out.append('W'+('L' if left=='34s' else 'R'))
            else:
                f,=[t for t in p.T[k] if p.name(k,t)=='245']
                out.append('T'+('L' if a==f else 'R' if c==f else 'S'))
        elif p.T.degree[k]==3:
            t=p.ty[k]
            if t in ('03s','345'):
                special='s' if t=='03s' else '4'
                d=p.leg[k,p.port[k,a][1]]
                e=p.leg[k,p.port[k,c][1]]
                out.append(t+('L' if special==d else 'R' if special==e else 'S'))
            else:
                assert t in ('015','024','123','245','12s','25s')
                out.append('Y')
    return out


def line_table(m,affected):
    good={}
    exact={}
    events={}
    for s in ORDERED:
        p=m[''.join(sorted(s))]
        L=p.path(*s)
        pairs=set()
        for a,k,c in zip(L,L[1:],L[2:]):
            if k not in p.r and p.T.degree[k]==2 and k not in affected:
                pairs.add(p.leg[k,p.port[k,a][1]]+p.leg[k,p.port[k,c][1]])
        assert pairs and 'Y' in marks(p,*s)
        good[s]=sorted(pairs)
        exact[s]=sorted(set(p.line(*s)[0]))
        events[s]=marks(p,*s)
    assert {'DL','WL','345R'}<=set(events['01'])
    assert {'DR','WR','345L'}<=set(events['10'])
    assert '03sS' in events['23']
    if m['01'].bit==0:
        assert 'TL' in events['23'] and 'TR' in events['32']
    else:
        assert 'TS' in events['23']
    return dict(protected=good,original=exact,events=events)


def verify():
    envelope_one=envelope(1)
    assert all(tuple(x%39 for x in add(p,t)) not in envelope_one
               for p in envelope(0) for t in OFFSETS)
    M=models()
    data=[]
    for b,m in enumerate(M):
        affected=bend_checks(b)
        g=graph(mask(b))
        assert nx.is_connected(g) and len(g)==612 and g.number_of_edges()==619
        assert [g.degree[x] for x in ports(mask(b))]==[1,1,1,2,1,1]
        for p in m.values():
            audit_template(p,affected)
        for p in m.values():
            if p.meet is not None and p.meet not in p.r:
                # Central Y cells, including possible halves, do not change.
                u=p.meet[0] if len(p.meet)==2 else p.meet
                assert u not in affected
        d=line_table(m,affected)
        d.update(centers={s:m[s].center() for s in THREE},
                 cuts=cut_edges(b),ring_types=sorted(set(t for p in m.values() for t in p.labels.values())))
        data.append(d)
        print('Label',b,'checked 15 two-port and 12 three-port templates, including 4 halves.')
        print('  01',d['events']['01'])
        print('  23',d['events']['23'])
    assert len(ORDERED)==30
    baseline=None
    for i,j in product([0,1],repeat=2):
        for s in ORDERED:
            for key in ['original','protected']:
                v=set().union(*(set(data[j][key][x]) for x in data[i][key][s]))
                if key=='original':
                    if baseline is None:
                        baseline=v
                    assert v==baseline and len(v)==20
                assert PROTECTED<=v
    print('120 ordered two-step checks per model. Common original set',sorted(baseline))
    print('Protected passages available after any two substitutions',sorted(PROTECTED))
    print('All local checks passed. The infinite back-and-forth argument is in Alone.md.')
    return data


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Assertions must be enabled')
    report=verify()
    (ROOT/'local.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf8')

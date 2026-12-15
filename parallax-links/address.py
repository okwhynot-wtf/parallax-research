"""Finite witnesses for decoding the component labels. See Memory.md for the
topological arguments, including the passage to limits and the uniform bounds.
"""
from routes import (ROOT, OLD, Z, BASE, DIR, CORNERS, add, sub, graph, nx,
                    json, mask, ports, neighbors, digits)
from linking import fundamental, matrix, incidences
import verify as jt
from itertools import combinations, product
from compact import envelope, INDEX, ANCHORS


def first_bit():
    gs = [graph(mask(i)) for i in (0,1)]
    cc = list(map(fundamental,gs))
    links = matrix(*map(incidences,cc),2,1)
    assert len(links)==4 and all(len(row)==1 for row in links.values())
    chosen = [[set(cc[0][a]) for a in links],
              [set(cc[1][j]) for row in links.values() for j in row]]
    split=(19,19,16)
    assert jt.letters(gs[0],split)=='2345'
    # In the 0... marker, split just one parent via an internal bridge.
    u,v=(16,16,19),(17,16,19)
    assert {u,v} <= digits(BASE,0) & digits(set(ANCHORS)-set(INDEX),0)
    h = gs[0].copy()
    h.remove_edge(u,v)
    parts=list(nx.connected_components(h))
    assert len(parts)==2
    split_ports=sorted(''.join(str(i) for i,x in enumerate(ports(mask(0))) if x in A) for A in parts)
    assert all(any(set(pair)<=set(L) for L in split_ports) for pair in ('34','25'))
    assert not any(set('2345')<=set(L) for L in split_ports)
    print('Bridge',u,v,'separates the sets of ports',split_ports)
    report = {}
    for b,rings in enumerate(chosen):
        g = gs[b].copy()
        assert all(not (a & c) and not any(set(g[p])&c for p in a)
                   for a,c in combinations(rings,2))
        if b==0:
            twin=(99,99,99)
            for d in (2,5):
                w=add(split,DIR[d])
                g.remove_edge(split,w)
                g.add_edge(twin,w)
            g.add_edge(split,twin)
        rows=[]
        for R in rings:
            rest=g.copy()
            rest.remove_nodes_from(R)
            groups=[]
            for comp in nx.connected_components(rest):
                L=[min(c) for c in rings if c<=comp]
                if L:
                    groups.append(sorted(L))
            assert sum(map(len,groups))==3
            rows.append(dict(loop=min(R),others=sorted(groups)))
        report[b]=rows
        sizes=sorted(sorted(map(len,row['others'])) for row in rows)
        assert sizes==([[3]]*4 if b==0 else [[1,2],[3],[3],[3]])
        if b:
            key,=[row['loop'] for row in rows if len(row['others'])>1]
            assert key==(32,21,25)
            target,=[r for r in rings if min(r)==key]
            assert len([p for p in target if set(g[p])-target])==2
            h=g.copy()
            h.remove_edges_from(g.subgraph(target).edges)
            assert sorted(sum(a<=c for a in rings) for c in nx.connected_components(h)
                          if any(a<=c for a in rings))==[1,2]
        print('After removing each linked ring on side',b,sizes)
    return dict(bridge=[u,v],ports=split_ports,after_deletion=report)


def local_states():
    # Add three possible direction sets to the earlier finite substitution.
    extra={'125':'H','145':'I','123':'J'}
    jt.CODE.update(extra)
    jt.STATES.extend(extra)
    for bit in (0,1):
        jt.RULE[bit].update(dict(zip('HIJ',['BJC','JCJ'][bit])))
    models = [jt.Cores(b) for b in (0,1)]
    allowed=set()
    for p in Z[0].predecessors(OLD[0][-1]):
        r=DIR.index(sub(p,OLD[0][-1]))
        allowed.add(''.join(map(str,sorted([r,1,5]))))
    assert allowed=={'015','125','145'}
    table={}
    for i,m in enumerate(models):
        end={add(p,t):(a,k) for a,path in enumerate(OLD)
             for k,p in enumerate([path[0],path[-1]]) for t in CORNERS[i]}
        rings=set().union(*m.rings)
        assert rings.isdisjoint(end) and rings<=digits(BASE,i)
        # Check the only canonical Y centres whose incident directions
        # might be changed by rerouting the two paths.
        table[i]={}
        for s,row in m.rows.items():
            item=row['center']
            if not item:
                continue
            mark,V=item
            if len(V)==1:
                e=end.get(V[0])
                if e is not None:
                    assert (mark,e) in [('B',(0,1)),('J',(1,1))]
                    if mark=='B':
                        assert jt.letters(m.g,V[0])=='015'
                else:
                    assert V[0] in digits(BASE,i)
            table[i][s]=dict(mark=mark,points=V,births=row['births'])
        # The only sharing of two cyclic blocks is a fixed ring site.
        assert all(m.g.degree[x]==2 or x in digits(BASE,i) for x in m.g)
        assert [len(neighbors(p,envelope(i))) for p in m.P]==[1,1,1,2,1,1]
        # Count protected 01 vertices and the 23 directions on the yz rings.
        assert sum(any(jt.letters(m.g.subgraph(R),v)=='23' for v in R) for R in m.rings)==4
        for R in m.rings:
            assert sum(jt.letters(m.g.subgraph(R),v)=='23' for v in R) in (0,6)
    return models,table


def marker_checks(M):
    # At depth two only primitive ring direction pairs are inputs.
    initial=M[0].initial
    assert initial==M[1].initial
    eg=lambda m:sum(n*m.rows[s]['births'].count('EG') for s,n in initial.items())
    assert list(map(eg,M))==[0,28]
    m=M[0]
    used=sum(n*len(m.rows[s]['births']) for s,n in initial.items())
    verts=sum(n*sum(m.rows[s]['next_states'].values()) for s,n in initial.items())
    edges=verts+used
    assert (used,verts,edges)==(256,18064,18320)
    assert [s for s in jt.PAIRS+list(jt.NAMES.values()) if 'EG' in m.rows[s]['births']]==['03']
    assert m.rows['03']['births'].count('EG')==1
    assert 'EG' in M[1].rows['23']['births']
    # Each unused yz ring alone supplies at least six 23 vertices.
    assert edges//2==9160 < 10000 < (4*612-used)*6==13152
    print('Six-point marker bounds',edges//2,(4*612-used)*6)
    table={}
    for s in ['00','01','10','11']:
        short=jt.count_groups('0'+s+'000',M)
        long=jt.count_groups('0'+s+'1000',M)
        table[s]=[short[6],long[6],long[8]]
    assert table=={'00':[0,568,128],'01':[0,22064,128],
                   '10':[0,568,128],'11':[28,22232,128]}
    print('Original markers, by bits two and three',table)
    return table


def last_one(n8):
    if n8==0:
        return 3
    d=2
    while n8>=9*612**(d-1):
        d+=1
    assert n8>=20*612**(d-2)
    return d+2


def words(M):
    # Use complete zero-tailed witnesses to check the last-position rule
    # on every prefix, including all the possible leading three digits.
    checked=0
    for size in range(1,9):
        for w in map(''.join,product('01',repeat=size)):
            hist=jt.count_groups(w+'000',M)
            assert last_one(hist[8])==max(3,w.rfind('1')+1)
            checked+=1
    print('Last-position tests with all initial digits',checked)
    # Check that consecutive guaranteed rank intervals do not overlap.
    for k in range(16):
        n=612**k
        assert 4*n <= 8*n+2 < 4*612*n
    return checked


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    a=first_bit()
    M,states=local_states()
    t=marker_checks(M)
    n=words(M)
    report=dict(first_bit=a,triple_states=states,markers=t,last_position_checks=n)
    (ROOT/'address-check.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf8')

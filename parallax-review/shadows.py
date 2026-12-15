"""Complete local shadow-pair search for the 25-leaf menus, not arbitrary random trees."""
from review import masks,moves,Counter,product,sub
def proj(p):return [(i,*p[:i],*p[i+1:]) for i in range(3)]
def images(S):return Counter(x for p in S for x in proj(p))
def same_differences(A,B):
    return Counter(sub(p,q) for p in A for q in A)==Counter(sub(p,q) for p in B for q in B)
def fingerprint(S):
    # Exact evaluation of the displacement polynomial at (2, 2^7, 2^23).
    # An unequal residue proves inequality. Equal residues do not prove equality.
    m=1000003
    exponents=[x+7*y+23*z for x,y,z in S]
    return (sum(pow(2,v,m) for v in exponents)*sum(pow(2,-v,m) for v in exponents))%m
def solve():
    rows={}
    choices=[]
    for k in (0,1):
        for p,(old,options) in moves[k].items():
            for u in options:
                if u==old:continue
                bit=1<<len(choices)
                choices.append((k,old,u))
                for plane in proj(old)+proj(u):rows[plane]=rows.get(plane,0)^bit
    # Integer equality implies equality mod 2. Solve that weaker condition
    # exhaustively, then check exclusivity and the three full integer images.
    pivots={}
    for row in rows.values():
        while row:
            i=row.bit_length()-1
            if i in pivots:row^=pivots[i]
            else:pivots[i]=row;break
    free=sorted(set(range(len(choices)))-set(pivots))
    assert (len(choices),len(pivots),len(free))==(144,128,16)
    basis=[]
    for i in free:
        v=1<<i
        for j in sorted(pivots):
            if (pivots[j]&v).bit_count()%2:v^=1<<j
        assert not any((v&row).bit_count()%2 for row in rows.values())
        basis.append(v)
    counts=Counter();winners=[];count_parity=0
    for assignment in range(1<<len(basis)):
        v=0
        for j,b in enumerate(basis):
            if assignment>>j&1:v^=b
        changes=[]
        while v:
            bit=v&(-v)
            changes.append(choices[bit.bit_length()-1])
            v-=bit
        if len({(i,a) for i,a,b in changes})!=len(changes):continue
        count_parity+=1
        A,B=map(set,masks)
        for i,a,b in changes:
            S=(A,B)[i];S.remove(a);S.add(b)
        if images(A)!=images(B):continue
        counts[len(changes)]+=1
        if fingerprint(A)==fingerprint(B) and same_differences(A,B):winners.append(changes)
    print('144 variables. Rank mod 2:',len(pivots),'free:',len(free),'parity candidates after leaf exclusivity:',count_parity)
    print('Exactly matching axial multiplicities:',sum(counts.values()),'histogram by moved leaves:',dict(sorted(counts.items())))
    print('Matching full displacements also:',len(winners),'changes:',winners)
    assert counts=={0:1,4:2,8:13,12:24,16:59,20:94,24:107,28:120,32:60}
    assert winners==[[]]
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Run with assertions enabled')
    solve()

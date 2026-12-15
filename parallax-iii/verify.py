"""Integer checks for Parallax III. Python 3.10+ with the standard library."""
from collections import Counter
from itertools import permutations, product
from math import log
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent
def points(s):
    return {tuple(map(int,w)) for w in s.split()}

def sub(p,q):
    return tuple(x-y for x,y in zip(p,q))

def build_masks():
    seeds=points("011 021 112 122 135 142 152 222 225 235")
    A={p[i:]+p[:i] for p in seeds for i in range(3)}
    B=points("000 022 202 220")
    assert len(A)==28
    D={}
    for k in (2,3,4,5):
        a=A if k%2==0 else {sub((5,)*3,p) for p in A}
        b=B if k<4 else {sub((2,)*3,p) for p in B}
        D[k]={tuple(x+y for x,y in zip(u,v)) for u in a for v in b}
    return D

D=build_masks()
def groups(S):
    todo=S.copy()
    result=[]
    while todo:
        comp=set()
        stack=[todo.pop()]
        while stack:
            p=stack.pop()
            comp.add(p)
            for j,step in product(range(3),(-1,1)):
                q=p[:j]+(p[j]+step,)+p[j+1:]
                if q in todo:
                    todo.remove(q)
                    stack.append(q)
        result.append(comp)
    return sorted(result,key=len,reverse=True)

def faces(S,axis):
    lo,hi=({p[:axis]+p[axis+1:] for p in S if p[axis]==v} for v in [0,7])
    return lo,hi

def shadow(S,axis):
    return Counter(p[:axis]+p[axis+1:] for p in S)

def diff(S):
    return Counter(sub(p,q) for p,q in product(S,repeat=2))

def verify_masks():
    common=diff(D[2])
    for k,S in D.items():
        assert len(S)==112 and diff(S)==common
        assert all(min(p)>=0 and max(p)<=7 and sum(x in (0,7) for x in p)<=1 for p in S)
        assert {p for p in S if len(set(p))==1}=={(k,)*3}
        parts=groups(S)
        assert list(map(len,parts))==([112] if k in (2,5) else [97,5,5,5])
        leaves=[]
        for j in range(3):
            a,b=faces(S,j)
            assert len(a&b)==2 and max(len(a),len(b))==8
            assert shadow(D[2],j)==shadow(D[4],j)
            if k in (3,4):
                small_side=7 if k==4 else 0
                def part(v):
                    return {i for i,G in enumerate(parts) for p in G
                            if p[j]==v and p[:j]+p[j+1:] in a&b}
                assert part(7-small_side)=={0} and len(part(small_side))==1
                leaves.extend(part(small_side))
        if leaves:
            assert sorted(leaves)==[1,2,3]
    return len(common)

def ownership(keys):
    U=set.union(*(D[k] for k in keys))
    own={p:tuple(k for k in keys if p in D[k]) for p in U}
    stats=Counter(len(a) for a in own.values())
    per=Counter(len(own[p]) for p in D[2])
    for k in keys:
        assert per==Counter(len(own[p]) for p in D[k])
    maxima=Counter(max(own[p]) for p in D[2])
    if len(keys)==4:
        assert len(U)==286 and len(groups(U))==1
        assert all(len(set.intersection(*faces(U,j)))==14 for j in range(3))
        assert set.intersection(*D.values())==points("234 342 354 423 435 543")
        assert stats=={1:160,2:96,3:24,4:6} and per=={1:40,2:48,3:18,4:6}
        assert maxima=={2:40,3:18,4:36,5:18}
    else:
        assert len(U)==176 and per=={1:64,2:48} and maxima=={2:64,4:48}
    return dict(union=len(U),cells_by_owner_count=dict(sorted(stats.items())),
                within_one_mask=dict(sorted(per.items())),thread_maxima=dict(sorted(maxima.items())),
                dimension_private=log(per[1],8),dimension_typical_owners=sum(
                    cnt*log(n,8) for n,cnt in per.items())/112)

def start(word,alphabet):
    m=len(word)
    b=len(alphabet)
    rank=0
    for x in word:
        rank=b*rank+alphabet.index(x)
    return sum(k*b**k for k in range(1,m))+m*rank

def at(n,alphabet):
    size=len(alphabet)
    k=1
    while n>=k*size**k:
        n-=k*size**k
        k+=1
    r,i=divmod(n,k)
    return alphabet[(r//size**(k-1-i))%size]

def check_line():
    line={z:sorted(k for k in D if (2,2,z) in D[k]) for z in range(8) if (2,2,z) in D[2]}
    assert line=={1:[2,4],2:[2],3:[2,4,5],5:[2,3]}
    inv={max(v):z for z,v in line.items()}
    assert len(inv)==4
    return line,inv

def check_zoom(alphabet,inv):
    tested=0
    stream=''
    for m in range(1,7):
        for w in product(alphabet,repeat=m):
            assert start(w,alphabet)==len(stream)
            for k in w:
                assert at(len(stream),alphabet)==k
                p=(2,2,inv[k])
                assert p in D[2] and p in D[k] and k==max(i for i in alphabet if p in D[i])
                stream+=str(k)
            tested+=1
    examples={}
    for word in [(2,)*3,(4,)*3,(2,)*6,(4,)*6,(4,)*32,alphabet*9]:
        n=start(word,alphabet)
        assert all(at(n+i,alphabet)==x for i,x in enumerate(word))
        examples[''.join(map(str,word))]=str(n)
    return dict(words_checked=tested,depths=examples,first_48=stream[:48])

def run():
    if not __debug__:
        raise RuntimeError("Use Python without -O so the assertions run.")
    count=verify_masks()
    line,inv=check_line()
    data=dict(masks={k:sorted(S) for k,S in D.items()},displacements=count,
              full=ownership((2,3,4,5)),binary=ownership((2,4)),line=line,
              inverse=inv,zooms={''.join(map(str,A)):check_zoom(A,inv) for A in [(2,3,4,5),(2,4)]})
    prior=ROOT.parent/'parallax-inverse'/'certificate.json'
    if prior.is_file():
        original=json.loads(prior.read_text(encoding='utf-8'))['masks']
        for k in D:
            assert set(map(tuple,original[str(k)]['cells']))==D[k]
        print('All four masks agree with Parallax II.')
    (ROOT/'certificate.json').write_text(json.dumps(data,sort_keys=True,indent=1)+'\n',encoding='utf-8')
    print('Finite certificates pass.',data['full'],data['binary'],data['zooms'])
    return data

if __name__=='__main__':
    run()

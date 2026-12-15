"""Generate optional thin twins from section 7, and test selected frame sizes."""
from itertools import product
from math import log
from verify import mask, rot, parts, add, projection


def frame(k):
    """Digit set T in O(k) space, with 24 side supports."""
    if k < 6:
        raise ValueError("k must be at least 6")
    ends=(1,k-2)
    T={rot(v,i) for v in product(range(k),ends,ends) for i in range(3)}
    T.update(rot(v,i) for v in product((0,k-1),(2,k-3),ends) for i in range(3))
    return T


def combined(k, odd=False):
    """Maps are x -> (x+d)/(8*k), one for every returned d."""
    T=frame(k)
    return {add(t,d,k) for d in mask(int(odd)) for t in T}


def test(k):
    T=frame(k)
    assert len(T)==12*k+8
    assert all(sum(x in (0,k-1) for x in a)<2 for a in T)
    assert len(parts(T))==1
    assert all(len(parts(T-{a}))==1 for a in T)
    for axis in range(3):
        F={rot(t,axis) for t in T}
        assert sum((k-1,y,z) in F for x,y,z in F if x==0)==8
    P,Q=combined(k),combined(k,True)
    assert len(P)==len(Q)==112*len(T)
    assert all(projection(P,i)==projection(Q,i) for i in range(3))
    assert len(parts(P))==1
    assert list(map(len,parts(Q)))==[len(T)*r for r in [97,5,5,5]]
    print(f"k={k:2d}   {len(T)} frame digits   {len(P)} similarities   s={log(len(P),8*k):.8f}")


if __name__=='__main__':
    if not __debug__:
        raise SystemExit("Do not use -O.")
    for k in (6,7,8,11,24,32):
        test(k)
    print("PASS. All single frame-vertex deletions checked at these six sizes.")

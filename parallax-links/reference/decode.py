"""Two decoders. One takes intrinsic counts. One takes exact coordinates.
The rational points below are genuine points of the infinite coded sets.
"""
from fractions import Fraction
from itertools import product
from math import lcm
from compact import (ANCHORS, INDEX, digit, envelope, ports, mask,
                     graph, DIR, sub)
from verify import Cores, count_groups

ENV = [envelope(b) for b in range(2)]


def header(message):
    if not message or set(message) - set('01'):
        raise ValueError('Give a nonempty binary message')
    return '000' + ''.join('0'*int(x) + '1'*(len(message)+1-i) + '0'
                           for i,x in enumerate(message))


def birth_depth(count):
    """Infer d from a nonzero finite number of classes of a particular size."""
    if count<=0:
        raise ValueError('Expected a positive count')
    d = 2
    while 9*612**(d-1) <= count:
        d += 1
    if count < 20*612**(d-2):
        raise ValueError('Count falls in a forbidden gap')
    return d


def read_topology(hist):
    """Input maps class sizes to cardinalities. Ignore sizes below 16.
    Valid on the coded family. Only queries powers 16, 32, ... to first zero.
    """
    ends = []
    q = 2
    while hist.get(2**(q+2),0):
        d = birth_depth(hist[2**(q+2)])
        ends.append((q,d+q+1))
        q += 1
    previous = 2
    out = ''
    for q,e in reversed(ends):
        bit = e-previous-q-1
        assert bit in (0,1)
        out += str(bit)
        previous = e
    return out


def recover_word(x, depth):
    """Exact rational point. Include both closed cubes on any grid boundary."""
    word = ''
    scale = 1
    for j in range(depth):
        scale *= 39
        digits = []
        for coord in x:
            y = coord*scale
            k = y.numerator // y.denominator
            digits.append([k%39] if y.denominator!=1 else [(k-1)%39,k%39])
        hits = {b for p in product(*digits) for b in (0,1) if p in ENV[b]}
        if len(hits)!=1:
            raise ValueError('Point has no unique label at level '+str(j+1))
        word += str(hits.pop())
    return word


def read_prefix(word):
    """Parse a long enough recovered prefix. The stream has no period requirement."""
    assert word.startswith('000')
    j = 3
    message = ''
    if word[j]=='0':
        j += 1
    q = word.index('0',j)-j
    assert q>=2
    j = 3
    for size in range(q,1,-1):
        bit = int(word[j]=='0')
        message += str(bit)
        j += bit
        assert word[j:j+size+1] == '1'*size+'0'
        j += size+1
    body = word[j:]
    assert '1' not in body[1::2]
    return message,body[::4],body[2::4]


def rank(history):
    """Shortlex ranks. Children of node k are 153*k+1 through 153*k+153."""
    r = 0
    for i in history:
        assert 0<=i<153
        r = 153*r+1+i
    return r


def pattern(field, history):
    start = 15*rank(history)
    return sum(int(field(start+i))<<i for i in range(15))


def rational_point(prefix, period):
    out = []
    for k in range(3):
        a = b = 0
        for p in prefix:
            a = 39*a+p[k]
        for p in period:
            b = 39*b+p[k]
        out.append((a+Fraction(b,39**len(period)-1))/39**len(prefix))
    return tuple(out)


def point_test():
    # Periodicity is used only to obtain exact rational test coordinates.
    message = '10110'
    table = '11010011100100110101101'
    payload = '0111001'
    field = lambda i: table[i%len(table)]
    head = header(message)
    body = ''.join(field(j)+'0'+payload[j%len(payload)]+'0'
                   for j in range(lcm(len(table),len(payload))))
    target = head + body*2
    P = len(target)
    # First use genuinely movable slots, then a fixed slot for the periodic tail.
    mov = [i for i,a in enumerate(ANCHORS) if a in INDEX]
    fixed = next(i for i,a in enumerate(ANCHORS) if a not in INDEX)
    history = []
    prefix = []
    for j,c in enumerate(head):
        slot = mov[j%15]
        prefix.append(digit(slot,pattern(field,history),int(c),j%4))
        history.append(slot)
    x = rational_point(prefix,[digit(fixed,0,int(c),1) for c in body])
    # Construct a second point twice from the two sides of the same contact.
    g = graph(mask(0,pattern(field,[])))
    u,v = next(iter(g.edges))
    i = DIR.index(sub(v,u))
    pt = [ports(mask(b)) for b in (0,1)]
    def via(start,z):
        return rational_point([start]+[pt[int(c)][z] for c in head[1:]],
                              [pt[int(c)][z] for c in body])
    y = via(u,i)
    assert y==via(v,i^1) and y!=x
    for p in (x,y):
        result = recover_word(p,P)
        assert result == target
        msg,f,pay = read_prefix(result)
        assert msg == message and pay == payload*(len(pay)//len(payload))
        assert all(a==field(k) for k,a in enumerate(f))
        for slot in range(len(f)//15-1):
            assert pattern(f.__getitem__,[slot]) == pattern(field,[slot])
    print('Exact coordinates, ordinary and two-address points,',P,'levels each.')
    print('Recovered message',msg,'plus',len(f),'field bits and',len(pay),'payload bits from each.')
    print('Verified',len(f)//15,'complete 15-bit patterns including off-address choices.')


def count_test(models):
    total = 0
    for n in range(1,6):
        for msg in map(''.join,product('01',repeat=n)):
            # All later isolated 1s are irrelevant to sizes >= 16.
            word = header(msg)+'100010100'
            hist = count_groups(word,models)
            assert read_topology(hist)==msg
            for q in range(2,n+2):
                e = word.rindex('1'*q)+q
                assert e == birth_depth(hist[2**(q+2)])+q+1
            if msg=='101':
                print('Example',word,'class counts',[(k,hist[k]) for k in (16,32,64)])
            total += 1
    print('Decoded all',total,'nonempty headers through five bits from class counts.')
    # Additional check for longer runs contributing via FG as well as AD.
    for suffix in map(''.join,product('01',repeat=7)):
        w = '000'+suffix+'00'
        hist = count_groups(w,models)
        for q in range(1,9):
            count = hist[2**(q+2)]
            if '1'*q not in w:
                assert count==0
            else:
                assert birth_depth(count)+q+1 == w.rindex('1'*q)+q
    print('Last-run positions checked on all 128 seven-bit suffixes.')


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Assertions must be enabled')
    point_test()
    count_test([Cores(0),Cores(1)])

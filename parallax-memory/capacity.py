"""Optional codes that approach the full dimension of the ambient attractor."""
from itertools import repeat, islice, product, groupby, cycle
from math import log
from prism import stream,marker,read_stream

def dense(bits,q):
    """For positive q use consecutive source bits in guarded packets.
    Unlike stream(), this interface requires an infinite source.
    """
    assert q>=1
    yield from islice(stream(repeat(0)),q)
    source=iter(bits)
    cache=[]
    used=0
    def read(k):
        while len(cache)<=k:
            b=int(next(source))
            if b not in (0,1):
                raise ValueError('Nonbinary digit')
            cache.append(b)
        return cache[k]
    n=1
    while True:
        for size in range(q+1):
            yield 0
            yield from repeat(1,size)
        for i in range(n):
            yield 0
            yield from repeat(1,q+2+2*i+read(i))
        for _ in range(n**3):
            yield 0
            for _ in range(q):
                yield read(used)
                used+=1
        n+=1


def stage_end(bits,q,n):
    count=q
    for j in range(1,n+1):
        count+=(q+1)*(q+2)//2 + j*(q+3)+j*(j-1)+sum(bits[:j])+(q+1)*j**3
    return count


def lookup(has,size):
    """has(m) is the mathematical yes/no predicate for the patch.
    In tests it is evaluated from a large enough finite set of completed runs.
    """
    if not (has(marker(0)) and has(marker(1))):
        q,base=0,0
    else:
        q=1
        while has(marker(q+1)):
            q+=1
        base=q+2
    message=''
    for i in range(size):
        yes=[b for b in (0,1) if has(marker(base+2*i+b))]
        if len(yes)!=1:
            raise ValueError('Missing or ambiguous record')
        message+=str(yes[0])
    return q,message


def completed(w):
    # Discard initial label and any unfinished run. Every 0 from the
    # second label onward is a delimiter, including internal packet zeros.
    zeros=[j for j,x in enumerate(w) if x==0 and j>0]
    return {marker(b-a-1) for a,b in zip(zeros,zeros[1:])}


def dimension(q):
    return (log(688)+log(2)*q/(q+1))/log(39)


def tests():
    total=0
    for w in product((0,1),repeat=5):
        expect=''.join(map(str,w))
        assert lookup(completed(list(stream(w))+[0]).__contains__,5)==(0,expect)
        for q in [1,2,3,4,8,15,32]:
            # Irregular packet data after the first five digits.
            from itertools import chain
            packet=chain(w,cycle((1,1,1,1,1,0,0,1,0)))
            seq=list(islice(dense(packet,q),stage_end(w,q,5)+1))
            assert seq[-1]==0
            got=lookup(completed(seq).__contains__,5)
            assert got==(q,expect)
            total+=1
    print('Finite patch-signature simulations passed for',total,'packet examples and 32 basic examples.')
    for q in [0,1,4,16,64,256]:
        print('q =',q,'  dimension',round(dimension(q),9))
    print('Supremum',round(log(1376)/log(39),9))


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    tests()

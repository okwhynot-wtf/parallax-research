"""The final mask is a decoration of the two small skeletons in geometry.py."""
from geometry import A, B, add, sub, product, rot

K=7
BASE=13*K
R=K//2
def core(p):
    return tuple(t*K+R for t in p)
def offset(p):
    return tuple(t*K for t in p)
def rect(a,b,c,d):
    return ([(x,c) for x in range(a,b)]+[(b,y) for y in range(c,d)]+
            [(x,d) for x in range(b,a,-1)]+[(a,y) for y in range(d,c,-1)])
P=(6,6,4)
Q=(6,2,3)
C=[(0,y,z) for y,z in rect(1,5,-5,-1)]
F=[(x,3,z) for x,z in rect(-2,2,-7,-3)]
bar={rot((j,0,0),i) for i in range(3) for j in range(-R,R+1)}
G={add(core(p),v) for p in A for v in bar}
H={add(core(P),v) for v in C}
L={add(core(Q),sub(v,(0,K,-K))) for v in F}
ANCHORS=G|H|L
LARGE=[{add(g,offset(b)) for g in ANCHORS for b in S} for S in B]
LOOPS=[[add(core(P),v) for v in group] for group in (C,F)]

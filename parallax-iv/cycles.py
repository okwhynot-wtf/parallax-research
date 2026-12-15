from geometry import *
import networkx as nx
def cycles(S):
    g=nx.Graph()
    g.add_edges_from(edges(S))
    return list(nx.chordless_cycles(g))
def lk(C,F):
    # slightly shift F by (1/4,1/4,0) to make xy projection generic
    ans=0
    for a,b in zip(C,C[1:]+C[:1]):
        if a[:2]==b[:2]:continue
        for c,d in zip(F,F[1:]+F[:1]):
            if c[2]<=a[2]:continue
            if a[0]!=b[0] and c[1]!=d[1] and c[0]==min(a[0],b[0]) and a[1]==max(c[1],d[1]):
                ans+=(b[0]-a[0])*(d[1]-c[1])
            if a[1]!=b[1] and c[0]!=d[0] and c[1]==min(a[1],b[1]) and a[0]==max(c[0],d[0]):
                ans-=(b[1]-a[1])*(d[0]-c[0])
    return ans
if __name__=='__main__':
    C,F=map(cycles,D)
    for c in C,F:print(len(c),sorted(map(len,c))[:100])
    for V,W in [(C,F),(C,C),(F,F)]:
        links=sorted((len(c)+len(f),l,c,f) for c in V for f in W if not set(c)&set(f) and (l:=lk(c,f)))
        print(len(links),links[:1])

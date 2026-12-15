"""Plot the exact abstract graphs used for the periodic examples."""
import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import networkx as nx

S = 2
W,H = 1720,790
bg, paper, dim = '#0B1F2B','#EAF4EF','#B7CCD4'
gold, aqua, rule = '#FFC679','#61DFD1','#32505D'
im = Image.new('RGB',(W*S,H*S),bg)
canvas = ImageDraw.Draw(im)
fonts = Path('C:/Windows/Fonts')


def label(x,y,msg,size,col=paper,face='segoeui',a='lm'):
    try:
        f = ImageFont.truetype(str(fonts/(face+'.ttf')),size*S)
    except OSError:
        f = ImageFont.truetype('DejaVuSans.ttf',size*S)
    canvas.text((S*x,S*y),msg,fill=col,font=f,anchor=a)


def line(pts,col,width):
    canvas.line([(S*x,S*y) for x,y in pts],fill=col,width=int(S*width))


def dot(x,y,r,col):
    canvas.ellipse(((x-r)*S,(y-r)*S,(x+r)*S,(y+r)*S),fill=col)


def panel(cx,cy,r):
    k = 2**(1+r)
    h = r+1
    pos = {'D':(cx,cy+160)}
    leaves = []
    T = nx.Graph()
    T.add_edge('D',(0,0))
    for depth in range(h+1):
        for i in range(2**depth):
            a = math.pi/2 + 2*math.pi*(0.5+(i+0.5)*k/2**depth)/(k+1)
            rad = 160*(depth/h)**0.8
            v = (depth,i)
            pos[v] = cx+rad*math.cos(a),cy+rad*math.sin(a)
            if depth:
                T.add_edge((depth-1,i//2),v)
            if depth==h:
                leaves.append(v)
    assert nx.is_tree(T)
    outer = ['D']+leaves
    G = T.copy()
    nx.add_cycle(G,outer)
    assert len(G)==2**(r+2) and all(d==3 for v,d in G.degree)
    assert nx.node_connectivity(G)==3 and nx.is_planar(G)
    if r==1:
        X = G.copy()
        for z in [(2,0),(2,1)]:
            X = nx.contracted_nodes(X,(1,0),z,self_loops=False)
        assert nx.is_isomorphic(X,nx.circular_ladder_graph(3))
    for x,y in T.edges:
        line([pos[x],pos[y]],aqua,3.5)
    line([pos[v] for v in outer+['D']],gold,4)
    for v,p in pos.items():
        radius = 9.5 if r<2 else 7.5
        dot(*p,radius+2.5,bg)
        dot(*p,radius,gold if v in outer else aqua)
    label(cx,214,'0'+'1'*r,28,gold,'consola','mm')
    label(cx,627,str(len(G))+' junctions',31,paper,'segoeuib','mm')


label(60,48,'P A R A L L A X    /    C O M P A C T',20,aqua,'segoeuib')
label(60,110,'What survives stretching?',52,paper,'segoeuib')
label(1658,109,'Repeat the digits above each drawing forever.',25,dim,'segoeui','rm')
line([(60,163),(1660,163)],rule,2)
for j in range(4):
    panel(245+410*j,424,j)
    if j:
        line([(40+410*j,196),(40+410*j,655)],rule,1.5)
line([(60,685),(1660,685)],rule,2)
label(60,735,'Any two junctions have three routes that meet only at their ends.',25,paper,'segoeui')
for x,col,msg in [(1156,aqua,'Tree'),(1354,gold,'Outer cycle')]:
    line([(x,736),(x+47,736)],col,4)
    dot(x+23,736,7,col)
    label(x+64,735,msg,24,dim)
im.resize((W,H),Image.Resampling.LANCZOS).save(Path(__file__).with_name('Junctions.png'))
print('Four planar cubic graphs verified, including the triangular prism reduction.')

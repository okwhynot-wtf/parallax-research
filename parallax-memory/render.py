"""Coordinate-based orthographic rendering and the two finite network diagrams.
python render.py for the stills. Add --movie to also create the film.
"""
import math,sys
from functools import lru_cache
import numpy as np
import cv2
from PIL import Image,ImageFont,ImageDraw
from numba import njit
from prism import ROOT,D,FRAME,add,marker
import networkx as nx

W,H=1600,1000
SIDE=784
BG=(6,17,28)
GOLD=(255,177,73)
TEAL=(64,232,211)
MILK=(235,243,240)
GRAY=(159,185,200)
LINE=(42,67,82)
FPS=24
cv2.setNumThreads(3)


@lru_cache(None)
def font(size,style):
    try:
        return ImageFont.truetype('C:/Windows/Fonts/'+style+'.ttf',size)
    except OSError:
        return ImageFont.truetype('DejaVuSans.ttf',size)


def label(d,p,t,n=24,col=MILK,f='segoeui',anchor='lm'):
    d.text(p,t,fill=col,font=font(n,f),anchor=anchor)


def header(img,stage):
    d=ImageDraw.Draw(img)
    label(d,(58,51),'PARALLAX  2',22,TEAL,'consola')
    d.line((234,32,234,70),LINE,2)
    label(d,(265,49),'Memory Prism',36,MILK,'georgia')
    label(d,(W-58,51),stage,20,GRAY,'consola','rm')
    d.line((58,94,W-58,94),LINE,2)
    d.line((58,H-91,W-58,H-91),LINE,2)
    return d


def clouds():
    result=[]
    for i in [0,1]:
        A=np.array(sorted(D[i]),np.int32)
        B=np.array(sorted(D[0]),np.int32)
        points=(39*A[:,None]+B[None,:]).reshape(-1,3)-760
        result.append(points)
    for i in range(3):
        C=[np.bincount((P[:,i]+760)*1521+P[:,(i+1)%3]+760,minlength=1521**2) for P in result]
        assert np.array_equal(*C)
        print('Equal two-level mass on plane',i,'occupied bins',np.count_nonzero(C[0]),flush=True)
    return result


def rotation(a):
    # Rodrigues rotation about the cube diagonal. At multiples of 120
    # degrees use an exact axis permutation for the projection comparison.
    t=round(a/120)
    if abs(a-120*t)<1.e-7:
        return np.roll(np.eye(3),t,axis=0)
    s=math.sin(math.radians(a))/math.sqrt(3)
    c=math.cos(math.radians(a))
    u=(1-c)/3
    return np.array([[u+c,u-s,u+s],[u+s,u+c,u-s],[u-s,u+s,u+c]])


@njit(cache=True)
def project(data,R,scale,sz):
    z=np.zeros((sz,sz),np.float32)
    for p in data:
        a,b,c=p[0],p[1],p[2]
        x=(sz-1)*.5+(R[0,0]*a+R[1,0]*b+R[2,0]*c)*scale
        y=(sz-1)*.5-(R[0,1]*a+R[1,1]*b+R[2,1]*c)*scale
        i,j=int(x),int(y)
        assert i>=0 and i+1<sz and j>=0 and j+1<sz
        u,v=x-i,y-j
        z[j,i]+=(1-u)*(1-v)
        z[j,i+1]+=u*(1-v)
        z[j+1,i]+=(1-u)*v
        z[j+1,i+1]+=u*v
    return z


@njit(cache=True)
def shade(z,small,halo,table):
    out=np.empty((z.shape[0],z.shape[1],3),np.uint8)
    for i in range(z.shape[0]):
        for j in range(z.shape[1]):
            power=z[i,j]+small[i,j]*.42+halo[i,j]*.28
            k=min(8191,int(power*135))
            for d in range(3):
                out[i,j,d]=table[k,d]
    return out


def colorize(z,rgb):
    f=cv2.GaussianBlur(z,(5,5),.52)
    b=cv2.GaussianBlur(z,(17,17),2.65)
    h=cv2.resize(cv2.GaussianBlur(cv2.resize(z,(98,98),interpolation=cv2.INTER_AREA),(11,11),2.25),z.shape[::-1])
    k=np.arange(8192)[:,None]/135
    col=(np.array(rgb)/255.)**2.4
    table=np.clip(np.round(255-(255-np.array(BG))/(1+k*col*.68)**.89),0,255).astype(np.uint8)
    return Image.fromarray(shade(f,b,h,table))


def scene(cloud,angle,fade=0,hold=None):
    img=Image.new('RGB',(W,H),BG)
    R=rotation(angle)
    scale=0.311+0.104*(math.cos(math.radians(angle*1.5))**6)
    buffers=[project(p,R,scale,SIDE) for p in cloud]
    if hold:
        assert np.max(abs(buffers[0]-buffers[1]))<.001
        buffers[1]=buffers[0]
    for i,x in enumerate((400,1200)):
        tint=tuple((1-fade)*a+fade*b for a,b in zip((GOLD,TEAL)[i],MILK))
        img.paste(colorize(buffers[i],tint),(x-SIDE//2,118))
    d=header(img,'473,344 CELL CENTRES  /  TWO LEVELS')
    d.line((800,143,800,860),LINE,1)
    for i,x in enumerate((400,1200)):
        label(d,(x,146),'First bit   '+str(i),27,(GOLD,TEAL)[i],'segoeuib','mm')
    if hold:
        title='The two shadows coincide along '+hold+'.'
        tag='0 MISMATCHED POSITIONS'
    else:
        title='Turn away from an axis and the two shapes separate.'
        tag='ORTHOGRAPHIC VIEW'
    label(d,(58,953),title,29,MILK,'georgia')
    label(d,(1542,953),tag,21,TEAL if hold else GRAY,'consola','rm')
    return img


def network(r):
    m=2**(r+1)
    G=nx.Graph()
    xy={}
    # The four untouched corners and two rows of leaves form a rectangle.
    # The first two splits mark F on their mutual edge. Every later pair
    # of active tips has its next F on the leg toward the previous F.
    for s in [-1,1]:
        for y in [-1,1]:
            xy[s,'corner',y]=(s,y)
        for dep in range(r+2):
            k=2**dep
            for j in range(k):
                v=(s,dep,j)
                xy[v]=(s*(.21+.79*dep/(r+1)),((2*j+1)/k-1)*m/(m+1))
                if dep:
                    G.add_edge(v,(s,dep-1,j//2),part='tree')
        L=[(s,'corner',-1)]+[(s,r+1,j) for j in range(m)]+[(s,'corner',1)]
        nx.add_path(G,L,part='rim')
        G.add_edge(L[0],L[-1],part='bypass')
    for a in [-1,1]:
        G.add_edge((-1,'corner',a),(1,'corner',a),part='rim')
    G.add_edge((-1,0,0),(1,0,0),part='tree')
    assert len(G)==marker(r) and all(d==3 for _,d in G.degree)
    assert nx.is_planar(G) and nx.node_connectivity(G)==3
    return G,xy


def record():
    im=Image.new('RGB',(W*2,H*2),BG)
    d=ImageDraw.Draw(im)
    def msg(x,y,t,size,c=MILK,f='segoeui',a='lm'):
        label(d,(2*x,2*y),t,2*size,c,f,a)
    def line(A,B,col,w=2):
        d.line(tuple(2*x for x in A+B),fill=col,width=w*2)
    msg(60,55,'PARALLAX  2     /     MEMORY PRISM',22,TEAL,'consola')
    msg(60,128,'How a prism remembers the first bit',50,MILK,'georgia')
    msg(60,196,'Every pair of marked junctions has three routes that meet only at their ends.',27,GRAY)
    line((60,254),(1540,254),LINE)
    line((800,290),(800,804),LINE)
    for i,cx in enumerate([410,1190]):
        G,xy=network(i)
        pos={v:(cx+235*x,520+178*y) for v,(x,y) in xy.items()}
        tone=(GOLD,TEAL)[i]
        for u,v,p in G.edges(data=True):
            if p['part']=='bypass':
                x,y=pos[u]
                pts=[(2*(x+u[0]*83*math.sin(t)),2*(520+(y-520)*math.cos(t)))
                     for t in np.linspace(0,math.pi,121)]
                d.line(pts,fill=GRAY,width=10,joint='curve')
            else:
                line(pos[u],pos[v],tone if p['part']=='tree' else GRAY,5)
        for v,(x,y) in pos.items():
            for radius,col in [(15,BG),(10,tone)]:
                r=2*radius
                d.ellipse((2*x-r,2*y-r,2*x+r,2*y+r),fill=col)
        msg(cx,776,'Bit '+str(i)+'     /     '+str(len(G))+' junctions',34,tone,'segoeuib','mm')
    line((60,849),(1540,849),LINE)
    msg(60,921,'Connections inside one group',29,MILK,'georgia')
    msg(1538,921,'Paths are straightened. Other branches are omitted.',24,GRAY,'segoeui','rm')
    return im.resize((W,H),Image.Resampling.LANCZOS)


def film(cloud,card):
    from imageio_ffmpeg import write_frames
    dest=str(ROOT/'Memory-Prism.mp4')
    writer=write_frames(dest,(W,H),fps=FPS,codec='libx264',pix_fmt_in='rgb24',
                        pix_fmt_out='yuv420p',quality=9,macro_block_size=1,
                        output_params=['-preset','fast','-threads','4','-movflags','+faststart'])
    writer.send(None)
    def put(img,times=1):
        raw=img.tobytes()
        for k in range(times):
            writer.send(raw)
    try:
        for j,(a,b,n,axis) in enumerate([(-51,0,68,'Z'),(0,120,95,'X'),(120,240,95,'Y'),(240,306,65,None)]):
            for f in range(n):
                x=(f+1)/(n+1)
                w=x*x*(3-2*x)
                t=min(x if j else 1,1-x if axis else 1)
                last=scene(cloud,a+(b-a)*w,max(0,1-t*8))
                put(last)
            if axis:
                last=scene(cloud,b,1,axis)
                put(last,35)
            print('Turn',j+1,'complete',flush=True)
        for i in range(22):
            put(Image.blend(last,card,(i+1)/22))
        put(card,126)
    finally:
        writer.close()


if __name__=='__main__':
    data=clouds()
    scene(data,-45).save(ROOT/'Two-components.png')
    scene(data,0,1,'Z').save(ROOT/'Equal-shadows.png')
    card=record()
    card.save(ROOT/'Ten-and-eighteen.png')
    if '--movie' in sys.argv:
        film(data,card)

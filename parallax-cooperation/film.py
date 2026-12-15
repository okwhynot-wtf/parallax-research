"""A deliberately chosen swap followed by an unaltered finite sample path."""
from pathlib import Path
from functools import lru_cache
from math import sin,cos,pi
import sys
import numpy as np
import cv2
from PIL import Image,ImageDraw,ImageFont
from experiment import B,BASE,TOTAL,ROOT,read
W,H=1600,1000
FPS=24
BG=(6,18,30)
INK=(236,245,244)
TEAL=(80,235,209)
GRAY=(158,184,200)
LINE=(40,65,80)
AMBER=(255,186,91)
BLUE=(133,171,255)
CORAL=(255,125,108)
cv2.setNumThreads(2)
points=np.array(B.points,float)-19
E=np.array(B.edges)
PIVOT=B.opening
RIM=B.donor
@lru_cache(None)
def font(k,s):
    try:return ImageFont.truetype('C:/Windows/Fonts/'+k+'.ttf',s)
    except OSError:return ImageFont.truetype('DejaVuSans.ttf',s)
def txt(d,x,y,t,s=24,col=INK,k='segoeui',anchor='lm'):
    d.text((x,y),t,font=font(k,s),fill=col,anchor=anchor)
def rule(d,x1,y1,x2,y2):
    d.line((x1,y1,x2,y2),fill=LINE,width=2)
def header(d,title,tag):
    txt(d,54,49,'PARALLAX  2',23,TEAL,'consola')
    rule(d,231,30,231,68)
    txt(d,263,47,title,37,INK,'georgia')
    txt(d,1542,49,tag,22,GRAY,'consola','rm')
    rule(d,54,94,1546,94)
    rule(d,965,124,965,875)
    rule(d,54,912,1546,912)
def box(d,pos,r,ink):
    x,y=pos
    d.ellipse((x-r,y-r,x+r,y+r),fill=ink)
def dot(d,pos,r,ink,w=3):
    x,y=pos
    d.ellipse((x-r,y-r,x+r,y+r),outline=ink,width=w)
def field(missing,az,el,chosen=False,glint=None):
    pic=Image.new('RGB',(W,H),BG)
    a,b=cos(az),sin(az)
    u,v=cos(el),sin(el)
    R=np.array([[a,-b,0],[v*b,v*a,-u],[u*b,u*a,v]])
    xyz=points@R.T
    front=xyz[:,2]
    center=(xyz[:,:2].max(axis=0)+xyz[:,:2].min(axis=0))*.5
    scale=min(16.8,840/np.ptp(xyz[:,0]),704/np.ptp(xyz[:,1]))
    pos=np.round((xyz[:,:2]-center)*scale*2+np.array([940,779])).astype(np.int32)
    buf=np.zeros((1558,1880,3),np.uint8)
    clusters=B.clusters(sorted(missing))
    idx=np.zeros(688,int)
    for j,p in enumerate(clusters):idx[list(p)]=j
    def tint(group,depth):
        color=TEAL if group==0 else (AMBER if chosen else BLUE if group==1 else (105,143,179))
        return tuple(int(k*(.72+depth/112)) for k in color)
    for i in range(688):
        cv2.circle(buf,pos[i],5,tint(idx[i],front[i]),-1,cv2.LINE_AA)
    z=front[E].mean(axis=1)
    for j in np.argsort(z):
        i,k=E[j]
        if j in missing:continue
        glow=glint is not None and glint[j]>.0
        cv2.line(buf,pos[i],pos[k],(240,248,200) if glow else tint(idx[i],z[j]),8 if glow else 6,cv2.LINE_AA)
    buf=cv2.resize(buf,(940,779),interpolation=cv2.INTER_AREA)
    halo=cv2.resize(cv2.GaussianBlur(cv2.resize(buf,(235,195),interpolation=cv2.INTER_AREA),(15,15),3.1),(940,779))
    layer=cv2.addWeighted(buf,1.,cv2.GaussianBlur(buf,(11,11),2),.79,0)
    layer=cv2.addWeighted(layer,1.,halo,.80,0)
    layer=cv2.add(layer,tuple(map(int,BG)))
    pic.paste(Image.fromarray(layer),(15,110))
    d=ImageDraw.Draw(pic)
    for j in sorted(missing):
        x,y=(pos[E[j]].mean(axis=0)/2).astype(int)+[15,110]
        if chosen:
            dot(d,(x,y),20,BG,6);dot(d,(x,y),19,INK)
            d.line((x-16,y+11,x-37,y+33,x-63,y+33),fill=INK,width=2)
        else:
            box(d,(x,y),6,BG);box(d,(x,y),4,AMBER)
    return pic,d,clusters
def detail(d,after,flash):
    # The actual ring is in x=34, y=34..38, z=27..31.
    xy=lambda i,j:(1128+i*77,408+j*77)
    for i,j,k,l in [(0,0,4,0),(4,0,4,4),(0,4,4,4),(0,0,0,4),(0,-1,0,0)]:
        active=TEAL if after else AMBER
        if (i,j)==(0,-1) and not after:continue
        if after and (i,j,k,l)==(0,0,4,0):i=1
        d.line((xy(i,j),xy(k,l)),fill=active,width=5)
    for i in range(5):
        for j in range(5):
            if i in (0,4) or j in (0,4):
                box(d,xy(i,j),9,TEAL if after else AMBER)
    box(d,xy(0,-1),9,TEAL)
    d.line((xy(0,-1),xy(0,-1.48)),fill=TEAL,width=4)
    x,y=xy(.5,0) if after else xy(0,-.5)
    if flash>0:dot(d,(x,y),16+19*(1-flash),tuple(int(b+(a-b)*flash) for a,b in zip(AMBER,BG)),3)
    dot(d,(x,y),15,AMBER)
    txt(d,1161,314,'Bridge',22,GRAY)
    txt(d,1281,556,'15-step detour' if after else '16-cell loop',25,INK,'segoeuib','mm')
    txt(d,1281,601,'Gap on the loop' if after else 'Gap on the bridge',22,AMBER,'segoeui','mm')
    txt(d,1280,798,'710 working joins',30,INK,'georgia','mm')
    txt(d,1280,846,'1 gap   /   budget unchanged',21,GRAY,'consola','mm')
def single(s,still=False):
    after=s>=.48
    az=(-.63 if still else -.99+.83*s)
    pic,d,cc=field({RIM if after else PIVOT},az,.51,True)
    assert list(map(len,cc))==([688] if after else [452,236])
    header(d,'One repair, one new gap','01   /   SELECTED EXCHANGE')
    txt(d,60,148,'FIRST LEVEL    /    688 CELLS',20,GRAY,'consola')
    txt(d,1008,148,'THE SAME CORNER, MAGNIFIED',20,GRAY,'consola')
    txt(d,1008,210,'After the swap' if after else 'Before the swap',37,INK,'georgia')
    detail(d,after,max(0,1-abs(s-.48)*12))
    txt(d,58,862,'All 688 cells connected' if after else '452 cells' ,26,TEAL,'segoeuib')
    if not after:txt(d,212,862,'236 cells',26,AMBER,'segoeuib')
    txt(d,57,957,'The loop still carries traffic around the gap.' if after else 'A missing bridge separates the two groups.',29,INK,'georgia')
    txt(d,1542,957,'1 CONNECTED GROUP' if after else '2 CONNECTED GROUPS',21,TEAL if after else AMBER,'consola','rm')
    return pic
def run(frames):
    initial,events=read()
    missing=set(initial)
    first={x for x in missing if x<BASE}
    glint=np.zeros(BASE)
    ii=count=0
    trace=[(0,len(first))]
    for t in frames:
        while ii<len(events) and events[ii][0]<=t:
            when,x,y=events[ii]
            ii+=1
            missing.remove(x);missing.add(y)
            if x<BASE:first.remove(x);glint[x]=when+.56
            if y<BASE:first.add(y)
            if (x<BASE)!=(y<BASE):
                count+=1
                trace.append((when,len(first)))
        assert len(missing)==181
        pic,d,cc=field(first,-.59+2.65*t/70,.49+.13*sin(.13*t),glint=glint-t)
        header(d,'Where the gaps go','02   /   TWO-LEVEL SIMULATION')
        txt(d,60,147,'FIRST LEVEL    /    GAPS IN AMBER',20,GRAY,'consola')
        txt(d,59,865,'Largest group   '+str(len(cc[0]))+' cells',26,TEAL,'segoeuib')
        txt(d,1009,145,'489,879 JOINS   /   TWO LEVELS',20,GRAY,'consola')
        txt(d,1009,224,'181 gaps',44,INK,'georgia')
        txt(d,1009,294,'First level',23,AMBER)
        txt(d,1535,294,str(len(first)),28,AMBER,'consola','rm')
        txt(d,1009,353,'Second level',23,BLUE)
        txt(d,1535,353,str(len(missing)-len(first)),28,BLUE,'consola','rm')
        X=1009+round(526*len(first)/181)
        d.rectangle((1009,404,1535,422),fill=BLUE)
        d.rectangle((1009,404,X,422),fill=AMBER)
        rule(d,1009,482,1542,482)
        txt(d,1009,536,'FIRST-LEVEL GAP COUNT',20,GRAY,'consola')
        fx=lambda x:1064+int(x*462/70)
        fy=lambda y:780-(y-28)*25
        for v in [28,32,36]:
            rule(d,1064,fy(v),1526,fy(v))
            txt(d,1048,fy(v),str(v),20,GRAY,'consola','rm')
        last=trace[0][1]
        for when,num in trace:
            d.line((fx(when),fy(last),fx(when),fy(num)),fill=AMBER,width=4)
            last=num
        for (a,v),(b,_) in zip(trace,trace[1:]+[(t,None)]):
            d.line((fx(a),fy(v),fx(b),fy(v)),fill=AMBER,width=4)
        box(d,(fx(t),fy(len(first))),8,AMBER)
        txt(d,1009,855,str(count)+' exchanges between levels',24,INK)
        txt(d,57,957,'Each repair moves a gap to a neighbouring join.',28,INK,'georgia')
        txt(d,1542,957,'TIME  '+f'{t:05.2f}'+'    /    '+f'{ii:,}'+' SWAPS',21,GRAY,'consola','rm')
        yield pic

def movie():
    from imageio_ffmpeg import write_frames
    writer=write_frames(str(ROOT/'Cooperation.mp4'),(W,H),fps=FPS,codec='libx264',pix_fmt_in='rgb24',pix_fmt_out='yuv420p',quality=8,macro_block_size=1,output_params=['-preset','fast','-threads','5','-movflags','+faststart'])
    writer.send(None)
    try:
        for j in range(288):
            writer.send(single(j/287).tobytes())
        print('12 second example rendered',flush=True)
        for pic in run(np.linspace(0,70,432)):
            writer.send(pic.tobytes())
    finally:writer.close()
if __name__=='__main__':
    single(.12,True).save(ROOT/'Before.png')
    single(.8,True).save(ROOT/'After.png')
    next(run([41.5])).save(ROOT/'Exchange.png')
    if '--movie' in sys.argv:movie()

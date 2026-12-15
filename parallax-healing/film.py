"""A finite sample path on the first Parallax mask, with the analytical time marked."""
from functools import lru_cache
import math,sys,csv
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import cv2
from reference.prism import D,add,DIR
from healing import ROOT,RECOVERY

W,H=1600,1000
FPS=24
SEED=20261215
FOCUS=599
BG=(6,18,30)
INK=(236,245,244)
TEAL=(80,235,209)
GRAY=(158,184,200)
LINE=(40,65,80)
AMBER=(255,186,91)
BLUE=(122,168,252)
cv2.setNumThreads(2)
@lru_cache(None)
def font(k,s):
    try:return ImageFont.truetype('C:/Windows/Fonts/'+k+'.ttf',s)
    except OSError:return ImageFont.truetype('DejaVuSans.ttf',s)

def txt(d,x,y,t,s=24,col=INK,k='segoeui',anchor='lm'):
    d.text((x,y),t,font=font(k,s),fill=col,anchor=anchor)

sites=sorted(D[1])
ids={p:i for i,p in enumerate(sites)}
points=np.asarray(sites,dtype=float)-19
edges=np.array([(ids[p],ids[add(p,d)]) for p in sites for d in DIR[1::2] if add(p,d) in ids],np.int32)
assert len(edges)==711
def history():
    rng=np.random.default_rng(SEED)
    t=0.
    events=[]
    while True:
        t+=rng.exponential(1/(711*7))
        if t>5:break
        j,k=divmod(int(rng.integers(711*7)),7)
        events.append((t,j,k))
    return events

def samples(frames,events):
    on=np.zeros((711,7),bool)
    change=np.full(711,-1.)
    i=0
    for t in frames:
        while i<len(events) and events[i][0]<=t:
            tau,j,k=events[i]
            old=on[j].any()
            on[j,k]^=True
            if on[j].any()!=old:change[j]=tau
            i+=1
        yield t,on.any(axis=1),on[FOCUS].copy(),t-change

def draw(t,good,focus,ages):
    # Orthographic projection of the actual edges. Colour depth cue and add
    # a short burst of light for a newly reconnected contact.
    az=-.79+.49*t
    el=.43+.18*math.sin(t*1.7)
    a,b=math.cos(az),math.sin(az)
    u,v=math.cos(el),math.sin(el)
    R=np.array([[a,-b,0],[v*b,v*a,-u],[u*b,u*a,v]])
    xy=points@R.T
    front=xy[:,2]
    offset=(xy[:,:2].max(axis=0)+xy[:,:2].min(axis=0))*.5
    scale=min(16.,855/np.ptp(xy[:,0]),718/np.ptp(xy[:,1]))
    pos=np.round((xy[:,:2]-offset)*scale*2+np.array([962,810])).astype(np.int32)
    buf=np.zeros((1620,1924,3),np.uint8)
    alive=np.zeros(688,bool)
    alive[edges[good].reshape(-1)]=True
    for idx in np.argsort(front):
        x,y=pos[idx]
        a=1.0+float(front[idx])/110
        c=(65,162,177) if alive[idx] else (111,130,157)
        cv2.circle(buf,(x,y),int(4.6*a),tuple(int(a*k) for k in c),-1,cv2.LINE_AA)
    z=front[edges].mean(axis=1)
    for j in np.argsort(z):
        i,k=edges[j]
        if not good[j]:continue
        tint=.77+float(z[j])/116
        age=float(ages[j])
        c=(int(45*tint),int(212*tint),int(200*tint))
        if age<.066:c=(232,245,190)
        cv2.line(buf,pos[i],pos[k],c,5,cv2.LINE_AA)
    buf=cv2.resize(buf,(962,810),interpolation=cv2.INTER_AREA)
    small=cv2.GaussianBlur(buf,(11,11),2)
    halo=cv2.resize(cv2.GaussianBlur(cv2.resize(buf,(241,203),interpolation=cv2.INTER_AREA),(15,15),3.2),(962,810))
    layer=cv2.addWeighted(buf,1.,small,.84,0)
    layer=cv2.addWeighted(layer,1.,halo,.83,0)
    layer=cv2.add(layer,tuple(map(int,BG)))
    picture=Image.new('RGB',(W,H),BG)
    picture.paste(Image.fromarray(layer),(16,95))
    d=ImageDraw.Draw(picture)
    x,y=(pos[edges[FOCUS]].mean(axis=0)/2).astype(int)+[16,95]
    c=AMBER
    for r,col,w in [(18,(26,31,39),6),(17,c,3)]:
        d.ellipse((x-r,y-r,x+r,y+r),outline=col,width=w)
    d.line((x+16,y-11,x+33,y-28,x+56,y-28),fill=c,width=2)
    def rule(x1,y1,x2,y2):d.line((x1,y1,x2,y2),fill=LINE,width=2)
    txt(d,54,49,'PARALLAX  2',23,TEAL,'consola')
    rule(231,30,231,68)
    txt(d,265,47,'The healing of memory',36,INK,'georgia')
    txt(d,1542,49,'LOCAL REPAIR    /    MODEL TIME  '+f'{t:5.2f}',22,GRAY,'consola','rm')
    rule(54,94,1546,94)
    rule(978,128,978,858)
    txt(d,57,138,'688 CELLS    /    FIRST LEVEL',19,GRAY,'consola')
    txt(d,57,860,'Each bright segment is a working join.',23,GRAY)
    x=1022
    txt(d,x,151,'WORKING JOINS',21,TEAL,'consola')
    txt(d,x,214,str(int(good.sum())),60,INK,'georgia')
    txt(d,x+135,227,'of 711',30,GRAY)
    rule(x,280,1544,280)
    txt(d,x,327,'ONE JOIN    /    SEVEN CHANNELS',21,AMBER,'consola')
    for j in range(7):
        xx=x+j*76
        d.rounded_rectangle((xx,375,xx+55,438),radius=9,fill=TEAL if focus[j] else (21,44,60),outline=TEAL if focus[j] else (57,83,105),width=2)
        txt(d,xx+28,405,str(j+1),24,BG if focus[j] else GRAY,'consola','mm')
    txt(d,x,487,'Connected' if focus.any() else 'Broken',32,TEAL if focus.any() else AMBER,'segoeuib')
    txt(d,1537,487,f'{focus.sum()} active',25,GRAY,'segoeui','rm')
    txt(d,x,541,'A single active channel holds this join.',23)
    rule(x,606,1544,606)
    txt(d,x,656,'INFINITE MODEL    /    PREDICTION',21,GRAY,'consola')
    ready=t>=RECOVERY
    txt(d,x,719,'Message readable' if ready else 'Disconnected dust',38,TEAL if ready else AMBER,'georgia')
    txt(d,x,785,'Recovery at time 2.19146',25)
    txt(d,x,831,'Equal rates, all channels initially off.',22,GRAY)
    a,b=57,1542
    y=917
    threshold=a+(b-a)*RECOVERY/5
    cursor=a+(b-a)*t/5
    for st,en,clr in [(a,threshold,AMBER),(threshold,b,TEAL)]:
        d.line((st,y,en,y),fill=tuple(int(k*.36) for k in clr),width=6)
        if cursor>st:d.line((st,y,min(cursor,en),y),fill=clr,width=6)
    d.line((threshold,y-14,threshold,y+14),fill=INK,width=3)
    d.ellipse((cursor-9,y-9,cursor+9,y+9),fill=INK)
    txt(d,a,959,'0    /    ALL BROKEN',20,AMBER,'consola')
    txt(d,threshold,959,'2.19146',20,INK,'consola','mm')
    txt(d,b,959,'5    /    CONTINUING TURNOVER',20,TEAL,'consola','rm')
    return picture
def main():
    times=np.r_[np.zeros(18),np.linspace(0,5,660),np.full(42,5.)]
    events=history()
    assert tuple(sites[i] for i in edges[FOCUS])==((33,21,29),(34,21,29))
    print(len(events),'independent channel flips.')
    with (ROOT/'trace.csv').open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['time','join_index','channel_index'])
        w.writerows(events)
    for state in samples([2.29,3.81],events):
        draw(*state).save(ROOT/('Broken.png' if state[0]<3 else 'Regeneration.png'))
    if '--movie' in sys.argv:
        from imageio_ffmpeg import write_frames
        writer=write_frames(str(ROOT/'Healing.mp4'),(W,H),fps=FPS,codec='libx264',pix_fmt_in='rgb24',pix_fmt_out='yuv420p',quality=8,macro_block_size=1,output_params=['-preset','fast','-threads','5','-movflags','+faststart'])
        writer.send(None)
        try:
            for j,state in enumerate(samples(times,events)):
                writer.send(draw(*state).tobytes())
                if j%180==0:print('Frame',j,flush=True)
        finally:writer.close()
if __name__=='__main__':main()

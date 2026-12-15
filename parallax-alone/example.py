"""Two verified route fragments. Draw recorded events after their centre splits."""
from pieces import ROOT,models
from check import marks
from PIL import Image,ImageDraw,ImageFont

def fragment(M,w,n):
    # Position n is one-based. Follow the first ordinary cell in route 01.
    def bit(i):
        return int(w[(i-1)%len(w)])
    prefix=[]
    for i in range(1,n):
        p=M[bit(i)]['01']
        k=p.path('0','1')[1]
        assert k not in p.r and p.T.degree[k]==2 and p.ty[k]=='01'
        assert p.leg[k,'0']=='0'
        prefix.append(k)
    p=M[bit(n)]['01']
    raw=marks(p,'0','1')
    assert raw==['Y']*4+['WL','DL','Y','345R']+['Y']*5
    assert [bit(i) for i in (n,n+1,n+2)]==[0,1,0]
    assert M[1]['34s'].center()['4']=='245'
    assert M[1]['013'].center()=='024'
    assert M[1]['345'].center()['4']=='245'
    assert {M[0][s].center() for s in ['234','34s','245']}=={'024','015'}
    labels={'Y':'Y','WL':'B1','DL':'B0','345R':'T0'}
    return prefix,[labels[e] for e in raw]


def chart(terms):
    sc=2
    ink='#0B2230'
    aqua='#68DECF'
    gold='#FFCC86'
    pall='#ECF4F4'
    dim='#A5C1CA'
    muted='#345362'
    W,H=1700,852
    im=Image.new('RGB',(W*sc,H*sc),ink)
    draw=ImageDraw.Draw(im)
    def label(x,y,s,size,col=pall,face='segoeui',a='lm'):
        try:
            font=ImageFont.truetype('C:/Windows/Fonts/'+face+'.ttf',size*sc)
        except OSError:
            font=ImageFont.truetype('DejaVuSans.ttf',size*sc)
        draw.text((x*sc,y*sc),s,font=font,anchor=a,fill=col)
    def line(P,c=dim,w=4):
        draw.line([(x*sc,y*sc) for x,y in P],fill=c,width=w*sc,joint='curve')
    def dot(x,y,c=aqua,r=8):
        for rad,co in [(r+2,ink),(r,c)]:
            draw.ellipse(((x-rad)*sc,(y-rad)*sc,(x+rad)*sc,(y+rad)*sc),fill=co)
    label(70,54,'P A R A L L A X    /    A B S T R A C T   T O P O L O G Y',20,aqua,'segoeuib')
    label(68,118,'The same connections, one level deeper',54,pall,'segoeuib')
    line([(70,181),(1630,181)],muted,2)
    def row(y,word,where):
        label(70,y-123,word,33,pall,'consola')
        label(1630,y-123,where,26,dim,'segoeui','rm')
        start=84
        for j,(x,t) in enumerate(zip([155,255,355,455,628,863,1026,1172,1315,1382,1449,1516,1583],terms)):
            w={'Y':0,'B1':81,'B0':70,'T0':64}[t]
            line([(start,y),(x-w,y)],aqua)
            start=x+w
            if t=='Y':
                a=1 if j%2 else -1
                line([(x,y),(x+13*a,y+52*a)],aqua)
                dot(x+13*a,y+52*a,aqua,5)
                dot(x,y)
                continue
            if t=='B1':
                V=[(x-w,y),(x,y-61),(x+w,y),(x,y+61)]
                line([V[1],V[3]],gold)
            if t=='B0':
                V=[(x-w,y),(x+w,y)]
                draw.ellipse(((x-w)*sc,(y-43)*sc,(x+w)*sc,(y+43)*sc),outline=gold,width=4*sc)
            if t=='T0':
                V=[(x-w,y),(x,y-75),(x+w,y)]
                line([V[1],(x,y-97)],gold)
                dot(x,y-97,gold,5)
            if t!='B0':
                line(V+[V[0]],gold)
            for v in V:
                dot(*v,gold)
        line([(start,y),(1616,y)],aqua)
        dot(84,y,pall,6)
        dot(1616,y,pall,6)
    row(354,'010101010101…','Level 1    /    between the two x ports')
    row(652,'001001001001…','Level 2    /    inside the first cell on the same route')
    line([(70,754),(1630,754)],muted,2)
    label(70,803,'Each line stands for a connected piece with further detail. The two rows show one finite match.',26,dim)
    im.resize((W,H),Image.Resampling.LANCZOS).save(ROOT/'Same-network.png')


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    m=models()
    a=fragment(m,'01',1)
    b=fragment(m,'001',2)
    assert a[1]==b[1] and b[0]==[(0,31,19)]
    print('Verified common ordered route',a[1])
    print('First fragment at root, second inside',b[0])
    chart(a[1])

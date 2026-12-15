"""Schematic of the four linked rings. Read counts from the deletion test."""
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import json,math
root=Path(__file__).resolve().parent
rows=json.loads((root/'address-check.json').read_text())['first_bit']['after_deletion']
cuts={int(k):sorted(sorted(map(len,r['others'])) for r in L) for k,L in rows.items()}
assert cuts=={0:[[3]]*4,1:[[1,2],[3],[3],[3]]}
W,H=1500,680
S=2
ink='#0F2633'
aqua='#64DACC'
gold='#FFCA85'
snow='#F2F7F4'
steel='#9FBEC8'
muted='#355461'
im=Image.new('RGB',(W*S,H*S),ink)
c=ImageDraw.Draw(im)
def text(x,y,t,size,color=snow,b=False,a='lm'):
    name='segoeuib.ttf' if b else 'segoeui.ttf'
    try:
        font=ImageFont.truetype('C:/Windows/Fonts/'+name,S*size)
    except OSError:
        font=ImageFont.truetype('DejaVuSans.ttf',S*size)
    c.text((x*S,y*S),t,font=font,fill=color,anchor=a)
def ln(P,col=steel,w=5):
    c.line([(x*S,y*S) for x,y in P],fill=col,width=S*w)
def circ(x,y,r,col,fill=None,w=0):
    c.ellipse(((x-r)*S,(y-r)*S,(x+r)*S,(y+r)*S),outline=col,fill=fill,width=w*S)
def ring(x,y,accent=False):
    circ(x,y,43,gold if accent else aqua,ink,8)
    if accent:
        text(x,y-2,'×',36,gold,True,'mm')
def node(x,y):
    circ(x,y,10,snow,snow,1)
text(54,46,'P A R A L L A X    /    L I N K I N G',19,aqua,True)
text(54,106,'How the first digit survives stretching',47,snow,True)
ln([(56,161),(1444,161)],muted,2)
ln([(750,195),(750,551)],muted,2)
for x,t in [(384,'First digit 0'),(1116,'First digit 1')]:
    text(x,218,t,31,snow,True,'mm')
ln([(163,304),(292,385),(481,385),(605,304)])
ln([(163,460),(292,385)])
ln([(481,385),(605,460)])
node(292,385)
node(481,385)
for x in [163,605]:
    for y in [304,460]:
        ring(x,y,x==163 and y==304)
ln([(873,304),(1000,385),(1359,385)])
ln([(873,460),(1000,385)])
node(1000,385)
for x,y in [(873,304),(873,460),(1359,385),(1176,385)]:
    ring(x,y,x==1176)
text(384,548,'Remove any ring. The other three stay connected.',24,snow,False,'mm')
text(1116,548,'One ring separates the other three into two groups.',24,snow,False,'mm')
ln([(56,593),(1444,593)],muted,2)
text(750,633,'Schematic of the four linked rings in each test component. Lines condense the connecting paths.',23,steel,False,'mm')
im.resize((W,H),Image.Resampling.LANCZOS).save(root/'Separation.png')

"""Plot exact finite bridge probabilities and two actual cubic graphs."""
from math import exp,log1p
from itertools import cycle,islice
import csv,subprocess
from pathlib import Path
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase import pdfmetrics
from reportlab.lib.colors import HexColor as color
from threshold import T,V
from prism import stream,ROOT
from forgery import prism,fake
import networkx as nx
import numpy as np

def curves():
    bits=list(islice(stream(cycle('10110100')),400))
    w=np.array([int(bool(k&1)!=bool(k&2)) for k in range(1,32)],dtype=object)
    factors=(115,117.34861507114286,120,150)
    out=[[0,0,1.,1.,1.,1.]]
    for j,b in enumerate(bits):
        n=w@V[b]
        # Evaluate n log(1-p) as (n/a^j)*c * log(1-p)/p.
        values=[]
        for k,a in enumerate(factors):
            from decimal import Decimal,localcontext
            with localcontext() as ctx:
                ctx.prec=36
                scale=Decimal(str(a))**j
                p=float(Decimal('0.0001')/scale)
                val=float(Decimal(int(n))/scale)*.0001
                values.append(out[-1][k+2]*exp(val*(log1p(-p)/p if p else -1)))
        out.append([j+1,n,*values])
        w=w@T[b]
    with (ROOT/'crossings.csv').open('w',newline='') as f:
        wr=csv.writer(f)
        wr.writerow(['level','new_single_cuts',*factors])
        wr.writerows(out)
    for i in [1,2,3,50,150,300,400]:
        print(i,*(round(v,6) for v in out[i][2:]))
    return out

W,H=1000,590
dark='#071724'
teal='#50E6D0'
ice='#E6F1F7'
gray='#A3BECF'
amber='#FFBC62'
blue='#94ACFF'
rose='#FF8B87'
for k in ('georgia','segoeui','consola','segoeuib'):
    pdfmetrics.registerFont(TTFont(k,'C:/Windows/Fonts/'+k+'.ttf'))

tmp=ROOT/'tmp'/'pdfs'
tmp.mkdir(exist_ok=True,parents=True)
def label(x,y,t,font='segoeui',s=20,ink=ice,a='left'):
    c.setFont(font,s)
    c.setFillColor(color(ink))
    {'left':c.drawString,'mid':c.drawCentredString,'right':c.drawRightString}[a](x,H-y,t)
def line(x1,y1,x2,y2,ink='#2B4658',s=1.5):
    c.setLineWidth(s)
    c.setStrokeColor(color(ink))
    c.line(x1,H-y1,x2,H-y2)
def start(name,title,subtitle):
    global c
    c=Canvas(str(tmp/(name+'.pdf')),pagesize=(W,H))
    c.setFillColor(color(dark))
    c.rect(0,0,W,H,stroke=0,fill=1)
    label(46,50,title,'georgia',32)
    label(46,88,subtitle,'segoeui',19,gray)
    line(46,112,954,112)
def done(name):
    c.save()
    subprocess.run(['pdftoppm','-singlefile','-r','144','-png',str(tmp/(name+'.pdf')),str(ROOT/name)],check=True)
def plot():
    out=curves()
    start('Crossings','How long can a fragile crossing last?', 'Chance that every individually essential contact between the two x faces has survived.')
    for j in range(5):
        y=475-j*74
        label(85,y+6,f'{25*j}%','consola',16,gray,'right')
        line(99,y,935,y)
        label(99+j*209,505,str(j*100),'consola',17,gray,'mid')
    colors=(rose,amber,teal,blue)
    c.setLineCap(1)
    for k,(factor,ink,x) in enumerate(zip(('115','117.35*','120','150'),colors,(102,288,527,744))):
        line(x,143,x+26,143,ink,4)
        label(x+39,149,'a = '+factor,'consola',19,ink)
        p=c.beginPath()
        p.moveTo(99,115+296)
        for j,row in enumerate(out):p.lineTo(99+j*2.09,115+296*row[k+2])
        c.setLineWidth(3.7)
        c.setStrokeColor(color(ink))
        c.drawPath(p)
    label(517,542,'Depth of refinement','segoeuib',19,ice,'mid')
    label(46,572,'* Critical factor, rounded. Initial risk 1 in 10,000. Other combinations of cuts can also break a crossing.','segoeui',16,gray)
    done('Crossings')
def diagram():
    start('Lookalike','Two groups of ten, only one genuine zero','Coloured faces mark every four-edge cycle. The paths between junctions have been straightened.')
    line(500,142,500,510)
    a={0:(45,155),3:(383,155)}
    for i,(x,u,v) in enumerate([(102,6,7),(177,1,2),(252,4,5),(327,8,9)]):
        a[u]=(x,65)
        a[v]=(x,245)
    b={0:(28,279),6:(123,202),11:(123,117),7:(28,54),10:(177,54),1:(243,173),2:(305,54),5:(385,157),4:(269,234),3:(385,279)}
    for x,g,xy,ink,caption in [(36,prism(True,1),a,teal,'Genuine   /   3 four-edge cycles'),(540,fake(),b,amber,'Damaged   /   2 four-edge cycles')]:
        pt=lambda k:(x+xy[k][0],H-136-xy[k][1])
        for loop in nx.simple_cycles(g,length_bound=4):
            if len(loop)!=4:continue
            p=c.beginPath()
            p.moveTo(*pt(loop[0]))
            for v in loop[1:]:p.lineTo(*pt(v))
            p.close()
            c.setFillColor(color('#104B50' if ink==teal else '#64462B'))
            c.drawPath(p,fill=1,stroke=0)
        for u,v in g.edges:
            c.setLineWidth(3)
            c.setStrokeColor(color(gray))
            if x==36 and {u,v}=={0,3}:
                c.bezier(*pt(0),x+45,93,x+383,93,*pt(3))
            else:c.line(*pt(u),*pt(v))
        for v in g:
            c.setFillColor(color(ink))
            c.setStrokeColor(color(dark))
            c.circle(*pt(v),9,stroke=1,fill=1)
        label(x+213,485,caption,'segoeuib',21,ink,'mid')
    line(46,521,954,521)
    label(500,563,'Both groups still have three independent routes between every pair of junctions.','segoeui',20,gray,'mid')
    done('Lookalike')

if __name__=='__main__':
    plot()
    diagram()

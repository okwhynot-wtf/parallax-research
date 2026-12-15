"""Figures from the recorded run and exact bridge counts."""
from pathlib import Path
import csv,math,subprocess
import numpy as np
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor as color
from healing import ROOT,down,RECOVERY,concentration,logcount
from film import history,FOCUS
W,H=1000,590
navy='#06121E'
teal='#50E6D0'
ink='#ECF5F4'
gold='#FFBA5B'
lav='#B7AFFD'
gray='#AAC1CE'
linec='#274053'
for fam in ('segoeui','georgia','segoeuib','consola'):
    pdfmetrics.registerFont(TTFont(fam,'C:/Windows/Fonts/'+fam+'.ttf'))

tmp=ROOT/'tmp'/'pdfs'
tmp.mkdir(parents=True,exist_ok=True)
def txt(x,y,s,sz=18,col=ink,font='segoeui',anchor='left'):
    c.setFont(font,sz)
    c.setFillColor(color(col))
    {'left':c.drawString,'right':c.drawRightString,'mid':c.drawCentredString}[anchor](x,H-y,s)
def line(x,y,a,b,col=linec,width=1):
    c.setStrokeColor(color(col))
    c.setLineWidth(width)
    c.line(x,H-y,a,H-b)
def start(name,title,sub):
    global c
    c=Canvas(str(tmp/(name+'.pdf')),pagesize=(W,H))
    c.setFillColor(color(navy))
    c.rect(0,0,W,H,stroke=0,fill=1)
    txt(43,51,title,32,ink,'georgia')
    txt(43,89,sub,19,gray)
    line(43,116,957,116)
def done(name):
    c.save()
    subprocess.run(['pdftoppm','-singlefile','-png','-r','144',str(tmp/(name+'.pdf')),str(ROOT/name)],check=True)
def contacts():
    changes=[[] for i in range(711)]
    channels=np.zeros((711,7),bool)
    records=[]
    with (ROOT/'trace.csv').open() as f:
        for row in list(csv.reader(f))[1:]:
            t,i,j=float(row[0]),int(row[1]),int(row[2])
            records.append((t,i,j))
            before=channels[i].any()
            channels[i,j]^=True
            after=channels[i].any()
            if before!=after:changes[i].append(t)
    assert records==history() and len(records)==25085
    J=sorted((t,i) for i,v in enumerate(changes) for t in v)
    lo=max(t for t,i in J if t<RECOVERY)
    hi=min(t for t,i in J if t>RECOVERY)
    n=sum(sum(t<=RECOVERY for t in v)%2 for v in changes)
    assert lo<RECOVERY<hi and not any(t==RECOVERY for t,i,j in records)
    print('Total join state changes',len(J),'joins rebroken',sum(len(v)>1 for v in changes))
    print('First level unchanged on',lo,hi,'with',n,'live contacts.')
    a,b=1.92,2.48
    x=lambda t:117+(t-a)*829/(b-a)
    start('Quiet-instant','No first-level join switches at recovery','Eight selected joins in the run. Each coloured span is the state of one complete join.')
    for x0,clr,name in [(123,teal,'Connected'),(325,gold,'Broken')]:
        line(x0,147,x0+28,147,clr,8)
        txt(x0+39,153,name,17)
    txt(x(RECOVERY)+11,153,'2.19146    /    infinite model',18,ink,'consola')
    for i,k in enumerate((168,202,17,274,380,343,FOCUS,395)):
        y=193+i*37
        txt(92,y+6,f'#{k}',18,gray,'consola','right')
        for idx,(s,t) in enumerate(zip([0.]+changes[k],changes[k]+[5.])):
            if min(b,t)>max(a,s):line(x(max(a,s)),y,x(min(b,t)),y,teal if idx%2 else gold,19)
    line(x(RECOVERY),158,x(RECOVERY),479,'#FFFFFF',2.5)
    for t in (2.0,2.1,2.2,2.3,2.4):
        txt(x(t),501,f'{t:.1f}',17,gray,'consola','mid')
    line(43,524,957,524)
    txt(43,562,f'All 711 states stay fixed between {math.ceil(lo*10000)/10000:.4f} and {math.floor(hi*10000)/10000:.4f}. There are {n} working joins.',20,ink,'segoeui')
    done('Quiet-instant')
def layers():
    start('Scales','The change happens at ever finer scales','Expected number of broken joins first appearing at level n that alone would sever the x crossing.')
    colors=[gold,lav,teal]
    times=[2.0,RECOVERY,2.3]
    series=list(concentration(400))
    x=lambda j:115+827*j/400
    y=lambda m:171+(5-m)*28.6
    for j in range(-6,6,2):
        label={-6:'0.000001',-4:'0.0001',-2:'0.01',0:'1',2:'100',4:'10,000'}[j]
        txt(99,y(j)+5,label,16,gray,'consola','right')
        line(115,y(j),942,y(j),linec if j else '#647581',1.5)
    for j in [0,100,200,300,400]:txt(x(j),517,str(j),16,gray,'consola','mid')
    for cl,t,caption,left in zip(colors,times,['Time 2.0','Recovery time 2.19146','Time 2.3'],[117,344,739]):
        line(left,151,left+34,151,cl,4)
        txt(left+45,157,caption,18,cl,'segoeuib')
        path=c.beginPath()
        for n,b,L,count,total in series:
            val=logcount(n,count,down(t),7)
            assert -6<val<5
            (path.moveTo if n==1 else path.lineTo)(x(n),H-y(val))
        c.setStrokeColor(color(cl))
        c.setLineWidth(3.1)
        c.drawPath(path)
    txt(530,558,'Depth of refinement     /     Vertical scale is logarithmic',19,ink,'segoeui','mid')
    done('Scales')
if __name__=='__main__':
    contacts()
    layers()

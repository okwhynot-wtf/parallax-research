"""Build the illustrated paper from Memory-Prism.md on Windows with ReportLab."""
from pathlib import Path
import re
from html import escape
from reportlab.pdfbase import pdfmetrics as pm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph,Table,TableStyle,Spacer,Image
from reportlab.lib.pagesizes import A4

root=Path(__file__).resolve().parent
dest=root/'output/pdf'
dest.mkdir(exist_ok=True,parents=True)
p=(root/'Memory-Prism.md').read_text(encoding='utf8').strip().split('\n\n')
assert len(p)==126
for font in ['segoeui','segoeuib','georgia','consola','seguisym']:
    pm.registerFont(TTFont(font,'C:/Windows/Fonts/'+font+'.ttf'))
pm.registerFontFamily('segoeui',normal='segoeui',bold='segoeuib')
W,H=A4
M=49
B=W-2*M
navy='#06111C'
slate='#152F40'
muted='#436270'
green='#046D66'
aqua='#40E8D3'
light='#D9EFEA'
gold='#FFB149'
c=canvas.Canvas(str(dest/'Memory-Prism.pdf'),pagesize=A4,pageCompression=1)
c.setTitle('Parallax 2  /  Memory Prism')
c.setAuthor('Parallax research project')
def text(x,y,label,size=10,font='segoeui',ink=slate,right=False):
    c.setFillColor(HexColor(ink))
    c.setFont(font,size)
    (c.drawRightString if right else c.drawString)(x,y,label)
def rule(y,col=light):
    c.setStrokeColor(HexColor(col))
    c.setLineWidth(0.75)
    c.line(M,y,W-M,y)
def bookmark(page,title):
    loc='page'+str(page)
    c.bookmarkPage(loc)
    c.addOutlineEntry(title,loc,level=0,closed=False)

bookmark(1,'Memory Prism')
c.setFillColor(HexColor(navy))
c.rect(0,0,W,H,fill=1,stroke=0)
text(M,H-64,'P A R A L L A X    /    2',13,'consola',aqua)
text(W-M,H-64,'15 DECEMBER 2026',10,'consola','#B8D5DC',True)
text(M-2,H-142,'Memory Prism',55,'georgia','#FFFFFF')
text(M,H-186,'A spatial fractal with a message in every open patch',18,'segoeui','#D3E4E9')
c.drawImage(str(root/'Two-components.png'),15,239,W-30,(W-30)*.625)
rule(193,'#305060')
text(M,151,'What could you recover if you could stretch the fractal,',15,'georgia','#FFFFFF')
text(M,126,'lose the coordinate grid and keep only a small piece?',15,'georgia','#FFFFFF')
text(M,61,'RESEARCH DRAFT     /     FOR MATT SCHERF',10,'consola',gold)
c.showPage()

def fmt(t):
    t=escape(t.replace('–','-').replace('—','-'))
    t=re.sub(r'\[([^\]]+)\]\(([^)]*)\)',lambda m:('<link href="'+m[2]+'" color="'+green+'">'+m[1]+'</link>') if m[2].startswith('https') else '<font color="'+green+'">'+m[1]+'</font>',t)
    t=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',t)
    t=re.sub(r'([*`])(.*?)\1',lambda m:'<font color="'+green+'">'+m[2]+'</font>',t)
    t=t.replace('∪','<font name="seguisym">∪</font>')
    for char,sub in [('D_(wⱼ)','D<sub>wⱼ</sub>'),('Σ_{j=1}^n','Σ<sub>j=1</sub><super>n</super>'),('N^(1/3)','N<super>1/3</super>'),('N^(3/4)','N<super>3/4</super>'),('N^(1/4)','N<super>1/4</super>'),('2^(−qN/(q+1) + O_q(N<super>3/4</super>))','2<super>−qN/(q+1) + R</super>  with R = O_q(N<super>3/4</super>)')]:
        t=t.replace(char,sub)
    t=re.sub(r'([0-9a-zA-Z])_([bq])',r'\1<sub>\2</sub>',t)
    t=re.sub(r'\^\(([^()]+)\)',r'<super>\1</super>',t)
    t=re.sub(r'\^([Nj])',r'<super>\1</super>',t)
    return t

def blocks(ids,f):
    result=[]
    def para(t,size=f,ink=slate,name='segoeui',leading=1.39):
        return Paragraph(fmt(t),ParagraphStyle('body',fontName=name,fontSize=size,textColor=HexColor(ink),leading=size*leading,splitLongWords=0))
    def add(x,gap=0.72):
        result.append((x,gap*f))
    for j in ids:
        t=p[j] if isinstance(j,int) else j
        if t.startswith('## '):
            add(para(t[3:],min(25,f*2.05),navy,'georgia',1.19),1.15)
        elif t.startswith('### '):
            if result: add(Spacer(1,4),.15)
            add(para(t[4:],1.34*f,green,'segoeuib',1.2),.7)
        elif t.startswith('!['):
            file=re.search(r'\((.+?)\)',t)[1]
            add(Image(str(root/file),B,B*.625),1.05)
        elif t.startswith('|'):
            rows=[line.strip('|').split('|') for n,line in enumerate(t.splitlines()) if n!=1]
            body=[[para(y.strip(),f*.92,'#FFFFFF' if i==0 else navy,'segoeuib' if i==0 else 'segoeui',1.18) for y in row] for i,row in enumerate(rows)]
            widths=([.23,.48,.29] if j==78 else [1/len(rows[0])]*len(rows[0]))
            tab=Table(body,colWidths=[B*x for x in widths])
            padding=f*(.32 if len(rows)>8 else .46)
            tab.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),HexColor(slate)),('ROWBACKGROUNDS',(0,1),(-1,-1),[HexColor('#EEF5F6'),HexColor('#F8FBFC')]),('TOPPADDING',(0,0),(-1,-1),padding),('BOTTOMPADDING',(0,0),(-1,-1),padding),('LEFTPADDING',(0,0),(-1,-1),10),('VALIGN',(0,0),(-1,-1),'MIDDLE')]))
            add(tab,1.05)
        elif t.startswith('    '):
            body=[[para(x.strip(),f*1.02,slate,'segoeui',1.44)] for x in t.splitlines()]
            tab=Table(body,colWidths=[B])
            tab.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),HexColor('#ECF6F5')),('LINEBEFORE',(0,0),(0,-1),2.4,HexColor(green)),('LEFTPADDING',(0,0),(-1,-1),14),('TOPPADDING',(0,0),(-1,0),8),('BOTTOMPADDING',(0,-1),(-1,-1),8)]))
            add(tab,.85)
        elif t.startswith('* ') or t.startswith('1. '):
            for i,item in enumerate(t.splitlines()):
                bullet,x=item.split(' ',1)
                data=[[para('•' if bullet=='*' else '0'+str(i+1),f,green,'segoeuib'),para(x)]]
                tab=Table(data,colWidths=[28,B-28])
                tab.setStyle(TableStyle([('LEFTPADDING',(0,0),(-1,-1),0),('RIGHTPADDING',(0,0),(-1,-1),0),('BOTTOMPADDING',(0,0),(-1,-1),0),('TOPPADDING',(0,0),(-1,-1),0),('VALIGN',(0,0),(-1,-1),'TOP')]))
                add(tab,.67)
        else: add(para(t))
    return result

def crop(a,b): return list(range(a,b+1))
pages=[
('Two views of the same information',[3,4,5,'![Equal projections](Equal-shadows.png)',7,'**How to read this paper.** Pages 3-5 explain the claim and the code. Pages 6-13 give the geometric and topological argument. Pages 14-15 examine dimension. Page 16 tests how the memory can be lost.']),
('Proposed result',crop(8,12)),
('Reading the message',crop(13,21)),
('First three bits',['## The first three bits',25,26,22,23,24]),
('The geometric construction',crop(27,35)),
('Decoding and projections',['## What a point tells us']+crop(36,41)),
('Linking and finite graphs',crop(42,50)),
('Transition table',['### Direction triples and their successors']+crop(51,55)),
('Separating the groups',['### Why the pieces stay separate']+crop(56,63)),
('Keeping three routes',['### Following a group through refinements']+crop(64,71)),
('Identifying a recorded size',['### Detecting all triples of arcs']+crop(72,81)),
('Reading an open patch',crop(82,89)),
('Using the gaps between records',crop(90,96)),
('Hausdorff dimension',crop(97,109)),
('Forgetting and recovery',crop(110,117)),
('Verification',crop(118,121)),
('Context and further questions',[122,123,124,125,'### Selected finite checks','| Check | Result |\n| --- | --- |\n| Unit contacts across both masks | 1,422 passed |\n| Displacement histogram per mask | 473,344 ordered pairs |\n| Direct prism refinements | 13,072 cells per label |\n| All messages of lengths 1 to 7 | 254 recovered |\n| Additional packet examples | 224 recovered |','Full inputs, checks and outputs accompany this paper in the project archive. The finite counts support the calculations. The claim about every open patch rests on the infinite argument.'])]
for num,(title,ids) in enumerate(pages,2):
    bookmark(num,title)
    text(M,H-39,'PARALLAX  2    /    MEMORY PRISM',9.4,'consola',green)
    text(W-M,H-39,title.upper(),8.7,'consola',muted,True)
    rule(H-53)
    top=H-78
    for i in range(125,79,-1):
        f=i*.1
        ob=blocks(ids,f)
        heights=[obj.wrapOn(c,B,H)[1] for obj,gap in ob]
        height=sum(h+gap for h,(_,gap) in zip(heights,ob))-ob[-1][1]
        if height<=top-67: break
    assert height<=top-67
    yy=top
    for h,(obj,gap) in zip(heights,ob):
        yy-=h
        obj.drawOn(c,M,yy)
        yy-=gap
    print(num,title,round(f,1),round(top-height))
    rule(48)
    text(M,29,'RESEARCH DRAFT     /     15 DEC 2026',8.7,'consola',muted)
    text(W-M,29,f'{num:02d}   /   {len(pages)+1}',9.3,'consola',green,True)
    c.showPage()
c.save()

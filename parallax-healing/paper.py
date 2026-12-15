"""Build the illustrated paper from Healing.md on Windows with ReportLab."""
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
source=(root/'Healing.md').read_text(encoding='utf8').strip().split('\n\n---\n\n')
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
c=canvas.Canvas(str(dest/'Healing.pdf'),pagesize=A4,pageCompression=1)
c.setTitle('Parallax 2  /  The healing of memory')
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

def fmt(t):
    t=escape(t.replace('–','-').replace('—','-'))
    t=re.sub(r'\[([^\]]+)\]\(([^)]*)\)',lambda m:('<link href="'+m[2]+'" color="'+green+'">'+m[1]+'</link>') if m[2].startswith('https') else '<font color="'+green+'">'+m[1]+'</font>',t)
    t=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',t)
    t=re.sub(r'([*`])(.*?)\1',lambda m:'<font color="'+green+'">'+m[2]+'</font>',t)
    for word in ('(1−v)n','n+o(n)','−s nⱼ + o(nⱼ)'):
        t=t.replace('^('+word+')','<super>'+word+'</super>')
    t=t.replace('^mₙ','<super>mₙ</super>')
    t=t.replace('u_min','u<sub>min</sub>').replace('w_(d+1)','w<sub>d+1</sub>').replace('L_(d+1)','L<sub>d+1</sub>').replace('Z(n−1)','Z(n−1)').replace('^Z(n)','<super>Z(n)</super>').replace('^Z(n−1)','<super>Z(n−1)</super>').replace('^(2(m−d))','<super>2(m−d)</super>')
    t=re.sub(r'([0-9a-zA-Z])_([bdcq])',r'\1<sub>\2</sub>',t)
    t=re.sub(r'\^\(([^()]+)\)',r'<super>\1</super>',t)
    t=re.sub(r'\^([Njdknκv])',r'<super>\1</super>',t)
    return t.replace('ₙ₋₁','<sub>n−1</sub>')

def blocks(ids,f):
    result=[]
    def para(t,size=f,ink=slate,name='segoeui',leading=1.39):
        return Paragraph(fmt(t),ParagraphStyle('body',fontName=name,fontSize=size,textColor=HexColor(ink),leading=size*leading,splitLongWords=0))
    def add(x,gap=0.72):
        result.append((x,gap*f))
    for j in ids:
        t=j
        if t.startswith('# '):
            add(para(t[2:],28,navy,'georgia',1.12),.1)
        elif t.startswith('## '):
            add(para(t[3:],min(25,f*2.05),navy,'georgia',1.19),1.15)
        elif t.startswith('### '):
            if result: add(Spacer(1,4),.15)
            add(para(t[4:],1.34*f,green,'segoeuib',1.2),.7)
        elif t.startswith('!['):
            file=re.search(r'\((.+?)\)',t)[1]
            add(Image(str(root/file),B,B*(.625 if file=="Broken.png" else .59)),1.05)
        elif t.startswith('|'):
            rows=[line.strip('|').split('|') for n,line in enumerate(t.splitlines()) if n!=1]
            body=[[para(y.strip(),f*.92,'#FFFFFF' if i==0 else navy,'segoeuib' if i==0 else 'segoeui',1.18) for y in row] for i,row in enumerate(rows)]
            widths=([.245,.755] if len(rows[0])==2 else [1/len(rows[0])]*len(rows[0]))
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

titles=["Can memory outlive every join?","The first level","The recovery instant","The surviving information","Spatial input","An interval of time","A local repair law","The time of recovery","The deeper levels","Exceptional times","Dimension in time","Simultaneous failures","The path test","Weighted certificates","Context and limits","Reproducing the study"]
pages=list(zip(titles,[x.split("\n\n") for x in source],strict=True))
for num,(title,ids) in enumerate(pages,1):
    bookmark(num,title)
    text(M,H-39,'PARALLAX  2    /    THE HEALING OF MEMORY',9.4,'consola',green)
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
    text(W-M,29,f'{num:02d}   /   {len(pages)}',9.3,'consola',green,True)
    c.showPage()
c.save()

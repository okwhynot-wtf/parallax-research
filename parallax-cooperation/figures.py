"""Generate comparison plates directly from the finite contact graphs and counts."""
from PIL import Image,ImageDraw
from film import BG,TEAL,AMBER,GRAY,INK,LINE,txt,rule,field,ROOT,RIM,PIVOT
import csv

def start(title,sub):
    im=Image.new('RGB',(1600,1000),BG)
    d=ImageDraw.Draw(im)
    txt(d,51,61,title,45,INK,'georgia')
    txt(d,54,134,sub,27,GRAY)
    rule(d,53,185,1546,185)
    return im,d

def compare():
    im,d=start('One swap reconnects the graph','The same 710 working joins are distributed differently among 711 possible contacts.')
    for idx,k in enumerate([PIVOT,RIM]):
        x=400+800*idx
        src,_,groups=field({k},-.63,.51,True)
        view=src.crop((15,111,955,890)).resize((762,632),Image.Resampling.LANCZOS)
        im.paste(view,(x-381,226))
        txt(d,x,225,['MISSING BRIDGE','MISSING LOOP EDGE'][idx],26,[AMBER,TEAL][idx],'consola','mm')
        txt(d,x,889,['452 + 236 cells','688 cells together'][idx],34,INK,'georgia','mm')
    rule(d,800,207,800,916)
    rule(d,53,934,1546,934)
    txt(d,54,967,'PARALLAX  2    /    COOPERATION',21,TEAL,'consola')
    txt(d,1546,967,'First-level graph. The white circle marks the missing join.',22,GRAY,'segoeui','rm')
    im.save(ROOT/'Swap.png')

def scale():
    im,d=start('The difference between five and six','Mean number of missing joins born at level n whose loss alone would break the crossing between the x faces.')
    with (ROOT/'levels.csv').open() as f:
        r=list(csv.reader(f))[1:401]
    X=lambda n:159+1356*n/400
    Y=lambda y:315+(3-y)*15.9
    for y,t in [(2,'100'),(0,'1'),(-5,'10⁻⁵'),(-10,'10⁻¹⁰'),(-15,'10⁻¹⁵'),(-20,'10⁻²⁰'),(-25,'10⁻²⁵'),(-30,'10⁻³⁰')]:
        yy=Y(y)
        d.line((159,yy,1515,yy),fill=LINE if y else (90,116,137),width=2)
        txt(d,130,yy,t,24,GRAY,'segoeui','rm')
    for j in [0,100,200,300,400]:
        txt(d,X(j),885,str(j),24,GRAY,'consola','mm')
    for m,ink,x,t in [(3,TEAL,161,'Fivefold growth   /   a = 137.6'),(4,AMBER,874,'Sixfold growth   /   a = 114.667…')]:
        d.line((x,243,x+60,243),fill=ink,width=6)
        txt(d,x+84,243,t,28,ink,'segoeuib')
        pts=[(X(int(q[0])),Y(float(q[m]))) for q in r]
        d.line(pts,fill=ink,width=5)
        x,y=pts[-1]
        d.ellipse((x-7,y-7,x+7,y+7),fill=ink)
    txt(d,822,962,'Depth of refinement    /    Logarithmic vertical scale',27,INK,'segoeui','mm')
    im.save(ROOT/'Pressure.png')
def triangle():
    # An actual induced neighbourhood in the four-neighbour network.
    from incidence import selected, M
    B,C=M[1],M[0]
    j,v,k=next((j,v,k) for j,v,k in selected(B,C,4) if k==C.portsides[0][0])
    left,right=C.near[k]
    assert right in C.near[left]
    im,d=start('Which neighbour leads up a scale?','An actual three-neighbour view in the four-neighbour network. The distances in this diagram are arbitrary.')
    centre=(457,558)
    top=(457,295)
    l,r=(204,754),(710,754)
    for a,b in [(centre,l),(centre,r),(l,r),(centre,top)]:
        d.line((*a,*b),fill=AMBER if b==top else TEAL,width=8)
    for (x,y),ink in [(centre,INK),(top,AMBER),(l,TEAL),(r,TEAL)]:
        d.ellipse((x-25,y-25,x+25,y+25),fill=ink,outline=BG,width=5)
    txt(d,506,295,'Coarser',31,AMBER,'segoeuib')
    txt(d,505,554,'This join',29,INK,'segoeuib')
    txt(d,457,831,'Two neighbours at the same scale',29,TEAL,'segoeuib','mm')
    rule(d,876,235,876,889)
    for y,head,a,b in [(296,'01   /   COUNT','This join has exactly','three neighbours.'),(500,'02   /   CHECK','Two are linked to each other.','They form a triangle here.'),(704,'03   /   IDENTIFY','The neighbour outside the','triangle leads up one scale.')]:
        txt(d,958,y,head,25,TEAL,'consola')
        txt(d,958,y+66,a,33,INK,'georgia')
        txt(d,958,y+114,b,33,INK,'georgia')
    rule(d,53,934,1546,934)
    txt(d,54,967,'PARALLAX  2    /    COOPERATION',21,TEAL,'consola')
    txt(d,1546,967,f'Masks 10   /   join {j} to cell {v}, join {k}   /   local neighbours {left} and {right}',22,GRAY,'segoeui','rm')
    im.save(ROOT/'Triangle.png')

if __name__=='__main__':
    compare()
    scale()
    triangle()

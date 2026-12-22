import subprocess, random, os
from html import escape
from PIL import ImageFont
random.seed(7)
FN={w:ImageFont.truetype(os.path.expanduser(f'~/.fonts/kalam-latin-{w}-normal.ttf'),40) for w in (400,700)}
INK='#2b2b33';RED='#b23b3b';BL='#2f6690';GR='#3d7a4e';OR='#c46a1b';PU='#6b4a8a';PAPER='#fbf6e9'
W=1400;s=''
def T(x,y,t,size,color=INK,w=400,fam='Kalam',a='start',rot=0):
    r=f' transform="rotate({rot} {x} {y})"' if rot else ''
    return f'<text x="{x}" y="{y}" font-family="{fam}" font-size="{size}" font-weight="{w}" fill="{color}" text-anchor="{a}"{r}>{escape(t)}</text>'
def j(v=4): return random.uniform(-v,v)
def line(pts,c=INK,w=3.5,f='none'):
    d=f'M{pts[0][0]},{pts[0][1]}'
    for (a,b),(x,y) in zip(pts,pts[1:]): d+=f' Q{(a+x)/2+j()},{(b+y)/2+j()} {x},{y}'
    return f'<path d="{d}" fill="{f}" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def box(x,y,w,h,c,fill):
    p=lambda:[(x+j(),y+j()),(x+w/2,y+j()),(x+w+j(),y+j()),(x+w+j(),y+h/2),(x+w+j(),y+h+j()),(x+w/2,y+h+j()),(x+j(),y+h+j()),(x+j(),y+h/2),(x+j(),y+j())]
    return line(p(),c,4,fill)+line(p(),c,1.8)
def hi(x,y,w,c='#ffe27a'): return f'<path d="M{x},{y} L{x+w},{y-5}" stroke="{c}" stroke-width="30" opacity=".7" stroke-linecap="round"/>'
def arrow(x1,y1,x2,y2,c=INK):
    import math
    a=math.atan2(y2-y1,x2-x1)
    return line([(x1,y1),((x1+x2)/2,(y1+y2)/2),(x2,y2)],c,5)+''.join(line([(x2,y2),(x2-22*math.cos(a+d),y2-22*math.sin(a+d))],c,5) for d in (.5,-.5))
def wrap(t,maxw,size,w=400):
    out=[];cur=''
    for q in t.split(' '):
        n=(cur+' '+q).strip()
        if FN[w].getlength(n)*size/40>maxw and cur: out.append(cur);cur=q
        else:cur=n
    return out+[cur]
def circ(x,y,r,c,f,w=3): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{c}" stroke-width="{w}"/>'
def card(x,y,w,h,num,title,color,fill,items,size=29):
    o=box(x,y,w,h,color,fill)+circ(x+8,y+6,33,color,'#fff',5)+T(x+8,y+20,str(num),40,color,700,a='middle')
    o+=T(x+62,y+56,title,52,color,700,'Caveat'); yy=y+108
    for it in items:
        for k,l in enumerate(wrap(it,w-80,size)):
            if k==0: o+=line([(x+24,yy-9),(x+40,yy-9)],color,5)
            o+=T(x+52,yy,l,size); yy+=39
        yy+=10
    assert yy<y+h+20,(title,yy,y+h)
    return o
# titulo
s+=hi(330,108,760)+T(W/2,118,'Aplasia medular adquirida',92,INK,700,'Caveat','middle')
s+=T(W/2,175,'Médula vacía por un ataque inmune (linfocitos T)',34,BL,400,a='middle')
def marrow(cx,cy):
    o=f'<ellipse cx="{cx}" cy="{cy}" rx="150" ry="92" fill="#fdf0b8" stroke="{OR}" stroke-width="5"/>'
    for dx,dy in [(-90,-20),(-45,35),(10,-45),(55,20),(100,-15),(-5,15),(40,58),(-70,-55),(75,-50)]:
        o+=circ(cx+dx,cy+dy,19,'#d9a93a','#fffdf2')
    o+=circ(cx-30,cy-10,13,PU,'#c9b3de')+circ(cx+70,cy+35,13,PU,'#c9b3de')
    return o
s+=marrow(230,320)+T(230,455,'hipocelular (grasa)',30,OR,400,a='middle')
s+=arrow(405,320,480,320)
s+=card(510,215,840,260,1,'Pensar en ella',RED,'#fdeae6',['Pancitopenia: anemia, infecciones y sangrado','Reticulocitos bajos. SIN esplenomegalia (si la hay, buscar otra cosa)'])
s+=arrow(930,485,930,510)
s+=card(50,525,640,410,2,'Confirmar y descartar',BL,'#e6f0f8',['Biopsia de médula: hipocelular, sin infiltración ni fibrosis','Citogenética + NGS: ¿SMD hipoplásico?','Fragilidad cromosómica (Fanconi) y longitud telomérica','Citometría: buscar clon HPN'])
s+=card(720,525,630,410,3,'¿Qué tan grave? (Camitta)',PU,'#f0e9f6',['Severa: médula <25 % + 2 de 3 (por µL): neutrófilos <500, plaquetas <20 000, reticulocitos <60 000','Muy severa: además neutrófilos <200','Severa o muy severa: tratar de inmediato'])
s+=arrow(700,945,700,985)
s+=card(50,1000,640,370,4,'Con hermano compatible',GR,'#e8f4e9',['Joven y apto: trasplante alogénico de entrada','Médula ósea como fuente preferida','Sin corte fijo de edad (ASTCT 2024)'])
s+=card(720,1000,630,370,5,'Sin donante familiar',OR,'#fdf0dd',['hATG (caballo) + ciclosporina + eltrombopag','Ciclosporina al menos 12 meses; bajar muy lento','Sin respuesta a 6 meses: trasplante de otro donante o nueva inmunosupresión'])
for px,c in ((585,GR),(645,BL)):
    s+=circ(px,1275,17,c,'#fff',4)+line([(px,1292),(px,1328)],c,5)+line([(px-18,1308),(px,1298),(px+18,1308)],c,5)+line([(px-14,1352),(px,1328),(px+14,1352)],c,5)
s+=card(50,1420,1300,240,6,'Mientras tanto y después',RED,'#fdeae6',['Transfundir con criterio y profilaxis antimicrobiana (incluye antimoho si neutrófilos <500)','Vigilar recaída y evolución clonal a SMD/LMA (hemograma, HPN, citogenética, NGS)'])
s+=box(230,1705,940,170,INK,'#fff')+hi(280,1790,150,'#ffc9b8')+T(355,1815,'68 %',76,RED,700,a='middle')+T(455,1775,'respuesta global a 6 meses con triple terapia,',32)+T(455,1817,'vs 41 % sin eltrombopag (ensayo RACE)',32)
s+=T(W/2,1925,'BSH, Br J Haematol 2024 • RACE, NEJM 2022 • ASTCT 2024 • Fuentes revisadas solo por resumen [V-RS]',24,'#555',a='middle')
H=1960
grid=''.join(circ(x,y,1.6,'none','#d8ceb4') for x in range(20,W,36) for y in range(20,H,36))
open('out/aplasia-medular.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}"><rect width="{W}" height="{H}" fill="{PAPER}"/>{grid}{s}</svg>')
subprocess.run(['rsvg-convert','out/aplasia-medular.svg','-o','out/aplasia-medular.png'],check=True)

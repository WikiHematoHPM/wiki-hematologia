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

s+=hi(240,108,920)+T(W/2,118,'Trombosis venosa y embolia pulmonar',86,INK,700,'Caveat','middle')
s+=T(W/2,175,'TVP / EP en adultos: tratar, elegir dosis y decidir cuánto tiempo',34,BL,400,a='middle')
s+=card(50,230,640,300,1,'¿Inestable?',RED,'#fdeae6',['EP con compromiso hemodinámico: trombolisis sistémica (recomendación FUERTE)','Si está estable: anticoagular'])
s+=card(720,230,630,300,2,'¿Se puede ir a casa?',GR,'#e8f4e9',['No complicado y bajo riesgo: tratamiento ambulatorio','Hospitalizar si peligra la extremidad o hay alto riesgo de sangrado'])
s+=arrow(700,545,700,590)
s+=T(W/2,645,'DOAC antes que AVK: ambos parten sin heparina previa',44,INK,700,'Caveat','middle')
s+=card(50,680,640,300,3,'Apixabán',BL,'#e6f0f8',['10 mg cada 12 h por 7 días','luego 5 mg cada 12 h','Extendida: 2,5 mg cada 12 h (tras 6 meses)'])
s+=card(720,680,630,300,4,'Rivaroxabán',PU,'#f0e9f6',['15 mg cada 12 h por 21 días, con alimentos','luego 20 mg al día','Extendida: 10 mg al día (20 si alto riesgo), tras 6 meses o más'])
s+=arrow(700,1025,700,1070)
s+=card(50,1095,1300,330,5,'¿Cuánto tiempo?',OR,'#fdf0dd',['Tratamiento primario: 3 a 6 meses','Provocado por factor transitorio mayor (cirugía, trauma): suspender al completar (mínimo 3 meses)','No provocado o recurrente: anticoagulación indefinida, salvo alto riesgo de sangrado (FUERTE si es recurrente no provocado)'])
s+=card(50,1475,1300,300,6,'Ojo antes de recetar',RED,'#fdeae6',['ClCr <15 mL/min: ni apixabán ni rivaroxabán','Rivaroxabán con ClCr 15–49: tras la carga, considerar 15 mg al día si pesa más el sangrado','Si usas AVK en prevención secundaria: INR 2,0–3,0 (FUERTE). Revisa función hepática'])
s+=box(230,1820,940,170,INK,'#fff')+hi(265,1905,190,'#ffc9b8')+T(360,1930,'RR 0,63',66,RED,700,a='middle')+T(500,1890,'de sangrado mayor con DOAC vs AVK, sin',32)+T(500,1932,'diferencia en muerte ni en recurrencia',32)
s+=T(W/2,2045,'ASH 2020 [V-RS]: resumen, diapositivas y resúmenes secundarios • Fichas UE de apixabán y rivaroxabán',24,'#555',a='middle')
s+=T(W/2,2080,'No cubre cáncer, embarazo, pediatría, SAF, trombofilias ni TIH',24,'#555',a='middle')
H=2115
grid=''.join(circ(x,y,1.6,'none','#d8ceb4') for x in range(20,W,36) for y in range(20,H,36))
open('out/tev-anticoagulacion.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}"><rect width="{W}" height="{H}" fill="{PAPER}"/>{grid}{s}</svg>')
subprocess.run(['rsvg-convert','out/tev-anticoagulacion.svg','-o','out/tev-anticoagulacion.png'],check=True)

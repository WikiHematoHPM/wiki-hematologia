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

def title(a,b):
    global s
    s=hi(230,108,940)+T(W/2,118,a,88,INK,700,'Caveat','middle')+T(W/2,175,b,32,BL,400,a='middle')
def save(name,H,foot):
    global s
    s+=T(W/2,H-35,foot,23,'#555',a='middle')
    grid=''.join(circ(x,y,1.6,'none','#d8ceb4') for x in range(20,W,36) for y in range(20,H,36))
    open(f'out/{name}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}"><rect width="{W}" height="{H}" fill="{PAPER}"/>{grid}{s}</svg>')
    subprocess.run(['rsvg-convert',f'out/{name}.svg','-o',f'out/{name}.png'],check=True)

title('Gammapatías y mieloma','Del MGUS al mieloma activo: ¿quién se trata?')
s+=card(50,230,420,370,1,'MGUS',GR,'#e8f4e9',['Proteína M <3 g/dL','Plasmáticas <10 %','Sin daño de órgano','Progresa ~1 %/año','Solo observar'])
s+=arrow(485,420,505,420)
s+=card(520,230,400,370,2,'Quiescente',OR,'#fdf0dd',['Proteína M ≥3 g/dL y/o plasmáticas 10–60 %','Sin CRAB ni SLiM','Alto riesgo: daratumumab es opción (AQUILA)'])
s+=arrow(935,420,955,420)
s+=card(970,230,380,370,3,'Mieloma',RED,'#fdeae6',['Plasmáticas ≥10 % o plasmocitoma','MÁS ≥1 evento CRAB o SLiM','Se trata'])
s+=card(50,660,640,350,4,'CRAB',RED,'#fdeae6',['Calcio >11 mg/dL (o >1 sobre el límite)','Riñón: creatinina >2 mg/dL o clearance <40','Anemia: Hb <10 o 2 bajo el límite','Hueso: ≥1 lesión lítica (TC, PET-CT, Rx)'])
s+=card(720,660,630,350,5,'SLiM',PU,'#f0e9f6',['Sesenta: plasmáticas ≥60 %','Light chains: razón ≥100 (cadena implicada ≥100 mg/L)','MRI: >1 lesión focal ≥5 mm'])
s+=card(50,1070,1300,250,6,'Estudio y pronóstico',BL,'#e6f0f8',['Electroforesis + inmunofijación, cadenas livianas, orina 24 h, médula con FISH, imagen de cuerpo entero','R2-ISS: ISS + LDH + del17p + t(4;14) + 1q'])
save('mieloma-1-diagnostico',1410,'IMWG 2014 · AQUILA · R2-ISS · Fuentes por resumen [V-RS] · Wiki de Hematología')

title('Mieloma: primera línea','La pregunta que ordena todo: ¿puede trasplantarse?')
s+=card(50,230,640,720,1,'Trasplantable',GR,'#e8f4e9',['Inducción Dara-VRd (PERSEUS)','Melfalán 200 mg/m² + trasplante autólogo','Consolidación Dara-VRd','Mantención daratumumab + lenalidomida','Suspender daratumumab tras ≥24 meses de mantención con RC y EMR negativa sostenida 12 meses; seguir lenalidomida','SLP a 48 meses: 84 % vs 68 % con VRd'])
s+=card(720,230,630,340,2,'No trasplantable, fit',BL,'#e6f0f8',['Isa-VRd (IMROZ) o Dara-VRd','IMROZ: SLP a 60 meses 63 % vs 45 %'])
s+=card(720,610,630,340,3,'Frágil',OR,'#fdf0dd',['DaraRd, VRd-lite o DaraVMP','Evaluar fragilidad (IMWG) para elegir esquema e intensidad'])
s+=card(50,1010,1300,270,4,'Con IMiD: no olvidar la trombosis',RED,'#fdeae6',['0–1 factor de riesgo: aspirina 81–325 mg/día','≥2 factores, dexametasona alta o poliquimioterapia: enoxaparina 40 mg/día o warfarina INR 2–3'])
save('mieloma-2-primera-linea',1370,'PERSEUS · IMROZ · IMWG 2008 [V-RS] · EHA-ESMO 2021 (texto completo)')

title('Mieloma: recaída','Elegir según líneas previas y a qué es refractario')
s+=card(50,230,640,400,1,'Opción CAR-T',RED,'#fdeae6',['Con 1–3 líneas previas y refractario a lenalidomida','CAR-T anti-BCMA (cilta-cel), ya desde 2.ª línea','CARTITUDE-4: HR de SLP 0,26'],27)
s+=card(720,230,630,400,2,'Sin acceso a CAR-T',BL,'#e6f0f8',['DaraKd, IsaKd, IsaPd, PomVd y otros','t(11;14): venetoclax + Vd','Remisión ≥36 meses tras trasplante: considerar segundo autólogo'])
s+=card(50,690,1300,240,3,'Triple refractario (IP + IMiD + anti-CD38)',PU,'#f0e9f6',['Biespecíficos: teclistamab o elranatamab (BCMA), talquetamab (GPRC5D)','Vigilar infecciones y síndrome de liberación de citocinas'])
s+=card(50,990,1300,240,4,'No olvidar en cada recaída',GR,'#e8f4e9',['Repetir FISH (del17p, 1q) y reevaluar fragilidad y toxicidad previa','Ofrecer ensayo clínico; la disponibilidad local condiciona la elección'])
save('mieloma-3-recaida',1320,'CARTITUDE-4 · MajesTEC-1 · MagnetisMM-3 [V-RS] · EHA-ESMO 2021')

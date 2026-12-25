import subprocess
from html import escape
from PIL import ImageFont
def fc(q): return subprocess.run(['fc-match','-f','%{file}',q],capture_output=True,text=True).stdout
FR=ImageFont.truetype(fc('Inter:style=Regular'),40)
INK='#2a2220';MU='#6d605b';RUST='#b5532a';RD='#8c2f2f';BG='#fffaf5';SKIN='#f3ddcb';SK='#c99b7d';TE='#1f7a75';AM='#d9962b'
W=1400;s=''
def T(x,y,t,size,c=INK,w=400,a='start'):
    return f'<text x="{x}" y="{y}" font-family="Inter" font-size="{size}" font-weight="{w}" fill="{c}" text-anchor="{a}">{escape(t)}</text>'
def wrap(t,maxw,size):
    out=[];cur=''
    for q in t.split(' '):
        n=(cur+' '+q).strip()
        if FR.getlength(n)*size/40>maxw and cur: out.append(cur);cur=q
        else:cur=n
    return out+[cur]
def P(d,f='none',st=INK,w=4): return f'<path d="{d}" fill="{f}" stroke="{st}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def C(x,y,r,f,st='none',w=0): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{st}" stroke-width="{w}"/>'
def R(x,y,w,h,f,st='none',sw=0,r=22): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="{st}" stroke-width="{sw}"/>'
def banner(y,n,t): return C(78,y-13,30,RUST)+T(78,y,str(n),34,'#fff',800,'middle')+T(125,y+2,t,46,INK,800)

def person(cx,top,sc,nodes,spleen=False,extra=False,liver=False):
    b=(f'M-45,128 C-150,135 -185,170 -195,260 L-230,500 C-232,540 -190,545 -180,505 L-128,290 L-112,470 L-130,590 L-105,840 C-100,875 -42,875 -40,840 L0,620 L40,840 C42,875 100,875 105,840 L130,590 L112,470 L128,290 L180,505 C190,545 232,540 230,500 L195,260 C185,170 150,135 45,128 Z')
    o=f'<g transform="translate({cx},{top}) scale({sc})">'+C(0,65,66,SKIN,SK,7)+P(b,SKIN,SK,7)
    o+=P('M-175,375 C-90,345 90,345 175,375',st=TE,w=8)
    if liver: o+=P('M-95,400 C-55,372 30,380 55,405 C20,440 -10,440 -30,450 C-70,482 -105,450 -95,400Z','#a9503f',RD,6)
    if spleen: o+=C(75,415,34,'#8c2f5f','#fff',6)
    if extra: o+=C(-60,235,30,'#d9962b','#fff',6)
    for x,y in nodes: o+=C(x,y,30,'#b23b3b','#fff',7)
    return o+'</g>'

def out(name,H):
    open(f'out/{name}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}"><rect width="{W}" height="{H}" fill="{BG}"/>{s}</svg>')
    subprocess.run(['rsvg-convert',f'out/{name}.svg','-o',f'out/{name}.png'],check=True)
def lines(x,y,items,w,size=27,c=INK,gap=10):
    global s
    for it in items:
        for l in wrap(it,w,size): s+=T(x,y,l,size,c); y+=size+9
        y+=gap
    return y
def card(x,y,w,h,title,color,items,size=26,fill='#fff'):
    global s
    s+=R(x,y,w,h,fill,color,3)+T(x+25,y+45,title,31,color,800); lines(x+25,y+90,items,w-50,size)
def mark(x,y,n,col=RUST): return C(x,y,27,col,'#fff',5)+T(x,y+11,str(n),30,'#fff',800,'middle')

s=''
s+=T(50,100,'LMA: diagnóstico y riesgo',60,INK,800)+T(52,152,'Qué buscar en cada lugar y cómo clasificar (ELN 2022)',30,RUST,600)
s+=banner(240,1,'El estudio inicial, sobre el cuerpo')
cx,top,sc=700,290,.82
s+=person(cx,top,sc,[])
def at(dx,dy): return cx+dx*sc, top+dy*sc
spots=[('A',0,35,'l',310,'Sistema nervioso',['Punción lumbar solo con síntomas neurológicos, leucemia monocítica o hiperleucocitosis (por verificar)']),
('B',35,240,'r',310,'Corazón',['Ecocardiograma (FEVI) antes de antraciclinas']),
('C',-160,320,'l',590,'Sangre',['Hemograma y frotis','Coagulación, LDH, ácido úrico, función renal y hepática','HLA si es candidato a trasplante']),
('D',60,500,'r',520,'Médula ósea',['Morfología y % de blastos','Citometría de flujo','Cariotipo ± FISH','NGS: FLT3, NPM1, CEBPA, TP53, IDH1/2 y genes de mielodisplasia'])]
for k,dx,dy,side,cy,t,it in spots:
    x,y=at(dx,dy); bx=50 if side=='l' else 935
    h={'A':230,'B':170,'C':300,'D':340}[k]
    card(bx,cy,415,h,f'{k}. {t}',TE,it,24)
    s+=P(f'M{465 if side=="l" else 935},{cy+40} L{x},{y}',st=TE,w=3)+mark(x,y,k,TE)
y=1070
s+=banner(y,2,'¿Es LMA?'); y+=40
card(50,y,1300,170,'≥20 % de blastos en médula o sangre',RD,['Con una alteración genética definitoria bastan ≥10 % (excepto BCR::ABL1). La OMS 2022 no exige un mínimo en la mayoría de ellas.'],28)
y+=260
s+=banner(y,3,'Riesgo genético ELN 2022'); y+=40
for t,c,f,it,h in [('Favorable',TE,'#e8f4e9',['t(8;21) · inv(16) o t(16;16)','NPM1 mutado sin FLT3-ITD (sin citogenética adversa)','CEBPA con mutación in-frame en bZIP (mono o bialélica)'],225),
('Intermedio','#8a6414','#fdf3dc',['NPM1 mutado con FLT3-ITD · FLT3-ITD sin NPM1 · t(9;11) · lo que no es favorable ni adverso'],170),
('Adverso',RD,'#fdeae6',['Cariotipo complejo o monosómico · -5 / del(5q) · -7 / del(7q)','MECOM reordenado · t(6;9) · BCR::ABL1 · KMT2A reordenado (salvo t(9;11))','TP53 mutado (VAF ≥10 %)','ASXL1, BCOR, EZH2, RUNX1, SF3B1, SRSF2, STAG2, U2AF1 o ZRSR2 (salvo en subtipos favorables)'],310)]:
    card(50,y,1300,h,t,c,it,27,f); y+=h+20
s+=T(50,y+30,'Döhner et al., ELN 2022 [32] (resumen) y tablas publicadas que lo reproducen. Figura esquemática.',24,MU)
out('lma-1-diagnostico',y+70)

s=''
s+=T(50,100,'LMA: tratamiento',60,INK,800)+T(52,152,'Primero descartar promielocítica, después decidir según la aptitud',30,RUST,600)
s+=R(50,190,1300,150,'#fdeae6',RD,4)+T(80,245,'¿Sospecha de leucemia promielocítica? Es una urgencia',34,RD,800)
s+=T(80,292,'Coagulopatía (CID): iniciar ATRA de inmediato, sin esperar la confirmación molecular.',28)
s+=banner(420,1,'¿Apto para quimioterapia intensiva?')
s+=T(50,470,'Edad, estado funcional, comorbilidades y fragilidad',27,MU)
s+=person(230,500,.42,[])+T(230,900,'Apto',46,TE,800,'middle')
card(430,500,920,400,'Intensivo: inducción 7+3',TE,['Citarabina 200 mg/m² d1–7 + daunorrubicina 60 mg/m² d1–3','FLT3 mutado: agregar midostaurina; en FLT3-ITD, alternativa quizartinib','CD33+ de novo (sobre todo CBF): gemtuzumab ozogamicina 3 mg/m² (máx. 5 mg) d1, 4 y 7','LMA secundaria o relacionada con terapia: CPX-351'],27)
y=930
s+=banner(y+30,2,'Después de la remisión'); y+=70
for i,(t,c,it) in enumerate([('Favorable',TE,['Citarabina en dosis altas (HiDAC), 3–4 ciclos','Con gemtuzumab: 2 consolidaciones','Alo-TPH no indicado en 1.ª remisión']),('Intermedio','#8a6414',['EMR negativa: se puede diferir el trasplante','EMR positiva: alo-TPH']),('Adverso',RD,['Alo-TPH en 1.ª remisión si es candidato'])]):
    card(50+i*440,y,420,320,t,c,it,26)
y+=420
s+=person(230,y-10,.42,[])+T(230,y+390,'No apto',46,RD,800,'middle')
card(430,y,920,420,'Azacitidina + venetoclax',RD,['Azacitidina 75 mg/m² d1–7, ciclos de 28 días','Venetoclax 100 → 200 → 400 mg (días 1, 2 y 3+), SIEMPRE con comida','VIALE-A: sobrevida global mediana 14,7 vs 9,6 meses con azacitidina sola','Prevenir y vigilar lisis tumoral','Con azoles reducir venetoclax (posaconazol: bajar a 70 mg)'],27)
y+=450
s+=T(50,y+10,'ELN 2022 [32] · RATIFY [33] · QuANTUM-First [34] · CPX-351 [35] · VIALE-A [201] · Gemtuzumab [203].',24,MU)
s+=T(50,y+45,'Ensayos revisados por resumen [V-RS]. Figuras esquemáticas.',24,MU)
out('lma-2-tratamiento',y+80)

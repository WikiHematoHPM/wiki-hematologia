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

def title(t,sub):
    global s
    s=''; s+=T(50,100,t,60,INK,800)+T(52,152,sub,30,RUST,600)
def foot(y,*ls):
    global s
    for l in ls: s+=T(50,y,l,24,MU); y+=34
    return y

title('LMMC: diagnóstico','Leucemia mielomonocítica crónica · OMS 2022')
s+=banner(240,1,'Qué buscar, sobre el cuerpo')
cx,top,sc=700,290,.82
s+=person(cx,top,sc,[],spleen=True,liver=True)
def at(dx,dy): return cx+dx*sc, top+dy*sc
for k,dx,dy,side,cy,h,t,it in [
('A',-60,235,'l',310,250,'Piel',['Leucemia cutis','Vasculitis y otras manifestaciones autoinmunes']),
('B',75,415,'r',330,250,'Bazo e hígado',['Esplenomegalia, sobre todo en la forma proliferativa','Ecografía abdominal']),
('C',-160,320,'l',600,330,'Sangre',['Hemograma y frotis manual','Citometría: monocitos clásicos >94 %','Excluir BCR::ABL1 y PDGFRA/B']),
('D',60,500,'r',620,310,'Médula ósea',['Displasia, blastos (con promonocitos), fibrosis','Cariotipo','NGS: necesario para clonalidad y riesgo'])]:
    x,y=at(dx,dy); bx=50 if side=='l' else 935
    card(bx,cy,415,h,f'{k}. {t}',TE,it,25)
    s+=P(f'M{465 if side=="l" else 935},{cy+40} L{x},{y}',st=TE,w=3)+mark(x,y,k,TE)
y=1070
s+=banner(y,2,'Criterios OMS 2022'); y+=40
card(50,y,1300,260,'Requisitos: todos',RD,['Monocitos ≥0,5 × 10⁹/L y ≥10 %, persistentes (en la práctica, >3 meses)','Blastos <20 % en sangre y médula','Sin criterios de LMC, otra neoplasia mieloproliferativa ni neoplasia con fusión de tirosina quinasa'],28,'#fdeae6'); y+=290
card(50,y,620,270,'Criterios de apoyo',TE,['1. Displasia en ≥1 línea','2. Anomalía clonal citogenética o molecular','3. Monocitos clásicos >94 %'],27)
card(700,y,650,270,'Cuántos se exigen','#8a6414',['Monocitos ≥1 × 10⁹/L: al menos 1','Monocitos 0,5 a <1 × 10⁹/L: el 1 y el 2 juntos'],30,'#fdf3dc'); y+=340
s+=banner(y,3,'Clasificar'); y+=40
card(50,y,620,230,'Por leucocitos',TE,['Mielodisplásica: <13 × 10⁹/L','Mieloproliferativa: ≥13 × 10⁹/L'],30)
card(700,y,650,230,'Por blastos (SP / médula)',TE,['LMMC-1: <5 % y <10 %','LMMC-2: 5–19 % o 10–19 %','La LMMC-0 ya no existe'],30); y+=280
y=foot(y,'OMS 2022, Khoury et al. [59] (texto completo) · Patnaik y Tefferi 2024 [70] (resumen).','Figura esquemática.')
out('lmmc-1-diagnostico',y+30)

title('LMMC: riesgo','CPSS-Mol en dos pasos')
s+=banner(240,1,'Puntaje genético'); y=280
card(50,y,620,330,'Citogenética',TE,['Normal o −Y: 0 puntos','Otras alteraciones: 1 punto','+8, cromosoma 7 o complejo (≥3): 2 puntos'],30)
card(700,y,650,330,'Mutaciones',TE,['ASXL1: 1 punto','NRAS: 1 punto','SETBP1: 1 punto','RUNX1: 2 puntos'],32); y+=360
s+=R(50,y,1300,100,'#e6f2f1',TE,3)+T(700,y+62,'Suma: 0 bajo · 1 intermedio-1 · 2 intermedio-2 · ≥3 alto',33,INK,800,'middle'); y+=180
s+=banner(y,2,'Sumar la clínica'); y+=40
card(50,y,1300,280,'CPSS-Mol',RD,['Grupo genético: bajo 0 · int-1 1 · int-2 2 · alto 3','Blastos en médula ≥5 %: 1 punto','Leucocitos ≥13 × 10⁹/L: 1 punto','Dependencia transfusional de glóbulos rojos: 1 punto'],30); y+=350
s+=banner(y,3,'Qué significa el total'); y+=40
for i,(n,p,os_,aml,c,f) in enumerate([('Bajo','0 puntos','No alcanzada','0 %',TE,'#e8f4e9'),('Int-1','1 punto','64 meses','3 %','#8a6414','#fdf3dc'),('Int-2','2–3 puntos','37 meses','21 %',RUST,'#fbe9df'),('Alto','≥4 puntos','18 meses','48 %',RD,'#fdeae6')]):
    x=50+i*330
    s+=R(x,y,310,400,f,c,4)+person(x+155,y+20,.17,[],spleen=False)
    s+=T(x+155,y+205,n,42,c,800,'middle')+T(x+155,y+245,p,28,INK,600,'middle')+T(x+155,y+290,'SG mediana',22,MU,400,'middle')+T(x+155,y+325,os_,30,INK,800,'middle')+T(x+155,y+370,f'LMA a 4 años: {aml}',25,c,700,'middle')
y+=480
s+=banner(y,4,'Alternativa: Mayo Molecular Model'); y+=40
card(50,y,1300,230,'1 punto por cada uno',TE,['ASXL1 truncante · monocitos >10 × 10⁹/L · Hb <10 g/dL · plaquetas <100 × 10⁹/L · células mieloides inmaduras circulantes','Mediana de SG con 0, 1, 2 y ≥3 factores: 97, 59, 31 y 16 meses'],28); y+=290
y=foot(y,'Elena et al., Blood 2016 [69] (resumen) · puntajes según Nordic MDS Group [219].','Patnaik y Tefferi 2024 [70] (resumen).')
out('lmmc-2-riesgo',y+30)

title('LMMC: tratamiento','Según candidatura a trasplante, fenotipo y síntomas')
s+=banner(240,1,'¿Candidato a alo-trasplante?')
s+=T(50,290,'Riesgo alto, edad, comorbilidades y donante',27,MU)
s+=person(230,320,.42,[])+T(230,748,'Sí',48,TE,800,'middle')
card(430,320,920,400,'Trasplante de entrada',TE,['Única opción curativa','EBMT: preferirlo sin tratamiento modificador previo, cuando sea posible, sin importar el % de blastos','Considerar en CPSS-Mol int-2/alto o Mayo int-2/alto','Si no puede hacerse de entrada, individualizar la terapia puente'],30,'#e8f4e9')
y=800
s+=banner(y,2,'Sin trasplante: según el problema'); y+=40
for t,c,it in [('Sin síntomas ni citopenias relevantes',TE,['Observar con hemograma y examen del bazo']),
('Anemia (forma displásica)','#8a6414',['Agentes estimulantes de la eritropoyesis si EPO <500','Soporte transfusional']),
('Proliferativa: leucocitosis, bazo, síntomas',RUST,['Hidroxiurea como primera línea citorreductora','No modifica la historia natural']),
('Exceso de blastos o citopenias relevantes',RD,['Azacitidina 75 mg/m² d1–7 o decitabina 20 mg/m² d1–5, cada 28 días','Azacitidina (serie de 76 pacientes): respuesta 43 %, RC 17 %'])]:
    card(50,y,1300,190,t,c,it,29); y+=210
y+=60
s+=banner(y,3,'Ensayo DACOTA (fase 3)'); y+=40
s+=T(50,y+20,'LMMC proliferativa avanzada, 170 pacientes',28,MU); y+=50
for x,n,c,a,b,d in [(50,'Decitabina',TE,'12,1 meses','63 %','18,4 meses'),(720,'Hidroxiurea',RUST,'10,3 meses','35 %','21,9 meses')]:
    card(x,y,630,240,n,c,[f'Sobrevida libre de eventos: {a}',f'Respuesta: {b}',f'Sobrevida global: {d}'],30)
y+=270
s+=R(50,y,1300,100,'#fdeae6',RD,3)+T(700,y+62,'Más respuestas, sin ganancia significativa de sobrevida',33,RD,800,'middle'); y+=160
y=foot(y,'EBMT, Onida 2024 [217] · DACOTA, Itzykson 2023 [216] · Adès 2013 [72] · Patnaik 2024 [70].','Revisados por resumen [V-RS]. Verificar dosis y disponibilidad local. Figuras esquemáticas.')
out('lmmc-3-tratamiento',y+30)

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
s+=T(50,100,'Linfomas: diagnóstico y etapificación',60,INK,800)+T(52,152,'Primero tejido suficiente, después extensión (clasificación de Lugano 2014)',30,RUST,600)
s+=banner(245,1,'Biopsia: ganglio completo')
s+=R(50,285,1300,160,'#eef3f8','#2f6690',3)+T(80,340,'Escisional de preferencia; si no se puede, aguja gruesa. La citología por PAAF no basta.',29,INK,600)+T(80,385,'La arquitectura ganglionar es necesaria para clasificar.',28)+T(80,425,'Informe: histología + inmunohistoquímica ± FISH.',28)
s+=banner(530,2,'Lugano: ¿dónde está?')
s+=T(50,585,'La línea verde es el diafragma',27,TE,700)
st=[('I',[(-40,160)],'Una región ganglionar (o un sitio extralinfático: IE)'),('II',[(-40,160),(110,255)],'Dos o más regiones del mismo lado del diafragma (IIE si hay extensión contigua)'),('III',[(-40,160),(110,255),(-60,500),(60,500)],'Ganglios a ambos lados del diafragma'),('IV',[(-40,160),(110,255),(-60,500)],'Compromiso extranodal difuso o diseminado')]
for i,(n,nd,txt) in enumerate(st):
    cx=213+i*325
    s+=person(cx,610,.5,nd,liver=(n=='IV'))+T(cx,1105,n,56,RD,800,'middle')
    for k,l in enumerate(wrap(txt,295,25)): s+=T(cx,1145+k*33,l,25,INK,400,'middle')
y=1300
s+=R(50,y,620,150,'#e8f4e9',TE,3)+T(80,y+50,'Limitada: I y II',34,TE,800)+T(80,y+95,'El II voluminoso se trata como limitada',26)+T(80,y+128,'o avanzada según histología y factores',26)
s+=R(730,y,620,150,'#fdeae6',RD,3)+T(760,y+50,'Avanzada: III y IV',34,RD,800)+T(760,y+95,'Sufijos A/B (síntomas B):',26)+T(760,y+128,'solo en linfoma de Hodgkin',26)
s+=banner(1545,3,'PET-CT y médula')
s+=R(50,1585,1300,190,'#fff',RUST,3)
for i,l in enumerate(['PET-CT FDG en la etapificación de los linfomas ávidos; respuesta con Deauville (1–5)','Médula: no es de rutina en Hodgkin ni en la mayoría de los DLBCL si hay PET-CT','Sigue siendo útil sin PET-CT o en linfomas poco ávidos','B = fiebre, sudoración nocturna o baja >10 % del peso en 6 meses']): s+=T(80,1630+i*42,l,28)
s+=T(50,1825,'Cheson et al., J Clin Oncol 2014 (Lugano; resumen). Figuras esquemáticas.',24,MU)
H=1860
def out(name,H):
    open(f'out/{name}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}"><rect width="{W}" height="{H}" fill="{BG}"/>{s}</svg>')
    subprocess.run(['rsvg-convert',f'out/{name}.svg','-o',f'out/{name}.png'],check=True)
out('linfomas-1-etapificacion',H)

s=''
s+=T(50,100,'Linfomas: reconocer el subtipo',60,INK,800)+T(52,152,'La pista que orienta cada uno, y cómo se estratifica',30,RUST,600)
y=195
rows=[('Hodgkin clásico','#6b4a8a',[(-40,150),(40,225)],{},['CD30+, CD15+, CD20−; células de Reed-Sternberg','Cervical y mediastino; diseminación contigua']),
('DLBCL (el más frecuente)',RD,[(110,255)],{'extra':True},['CD20+, crece rápido, puede ser extranodal','Hans (CD10, BCL6, MUM1) y FISH MYC/BCL2/BCL6']),
('Folicular','#2f6690',[(-40,160),(110,255),(-55,480),(55,480)],{},['CD10+, BCL2+, t(14;18)','Indolente, adenopatías indoloras, recae']),
('Manto',TE,[(-40,160),(110,255),(60,500)],{'spleen':True},['CD5+, CD23−, ciclina D1+, SOX11+, t(11;14)','Médula y tubo digestivo con frecuencia']),
('Zona marginal','#8a6414',[],{'extra':True,'spleen':True},['CD5−, CD10−; MALT, esplénico o nodal','MALT gástrico: buscar H. pylori']),
('Burkitt','#b5532a',[(0,440),(45,465),(-45,465)],{},['Ki-67 ~100 %, BCL2−, MYC: t(8;14); cielo estrellado','Riesgo muy alto de lisis tumoral'])]
for name,col,nd,kw,txt in rows:
    s+=R(50,y,1300,215,'#fff',col,3)+person(150,y+8,.225,nd,**kw)+T(300,y+62,name,38,col,800)
    for i,l in enumerate(txt): s+=T(300,y+122+i*46,l,29)
    y+=235
y+=40; s+=banner(y,'★','Índices pronósticos'); y+=40
for name,col,lines in (('IPI (agresivos), 1 punto c/u',RD,['Edad >60 · estadio III–IV · LDH alta · ECOG ≥2 · ≥2 sitios extranodales','Bajo 0–1 · bajo-intermedio 2 · alto-intermedio 3 · alto 4–5']),
('FLIPI (folicular), 1 punto c/u','#2f6690',['Edad >60 · estadio III–IV · Hb <12 · LDH alta · ≥5 áreas ganglionares','Bajo 0–1 · intermedio 2 · alto ≥3']),
('IPS (Hodgkin avanzado), 1 punto c/u','#6b4a8a',['Albúmina <4 · Hb <10,5 · hombre · estadio IV · edad ≥45','Leucocitos ≥15.000 · linfocitos <600/µL o <8 %'])):
    s+=R(50,y,1300,150,'#fff',col,3)+T(80,y+48,name,32,col,800)
    for i,l in enumerate(lines): s+=T(80,y+92+i*38,l,27)
    y+=170
s+=T(50,y+25,'En las figuras: rojo = ganglios, naranja = sitio extranodal, morado = bazo. Ejemplos, no patrón obligado.',24,MU)
s+=T(50,y+60,'OMS-HEMA5 e ICC 2022 · IPI 1993 · FLIPI 2004 · Hasenclever 1998 (resumen o metadatos, [V-RS]).',24,MU)
out('linfomas-2-subtipos',y+95)

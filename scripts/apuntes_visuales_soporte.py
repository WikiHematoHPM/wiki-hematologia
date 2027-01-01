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


def box(y,h,color,title_,items,fill='#fff',x=50,w=1300,size=28):
    card(x,y,w,h,title_,color,items,size,fill)
title('Soporte: prevenir infecciones','Neoplasias hematológicas en tratamiento · sin trasplante alogénico')
s+=banner(240,1,'Qué cubrir, sobre el cuerpo')
cx,top,sc=700,290,.82
s+=person(cx,top,sc,[],liver=True)
def at(dx,dy): return cx+dx*sc, top+dy*sc
for k,dx,dy,side,cy,h,t,it in [
 ('A',0,75,'l',310,280,'Virus herpes',['Aciclovir 400 mg o valaciclovir 500 mg c/12 h','Bortezomib, inmunoquimioterapia, inducción de leucemia']),
 ('B',40,235,'r',310,280,'Pneumocystis',['Cotrimoxazol 2-3 veces por semana','LLA, FCR, alemtuzumab, corticoides > 4 semanas']),
 ('C',-55,405,'l',640,330,'Hepatitis B',['HBsAg, anti-HBc y anti-HBs a todos','Entecavir o tenofovir si crónica, o pasada con anti-CD20 o TPH','Hasta ≥ 12 meses después']),
 ('D',0,330,'r',640,330,'Bacterias y hongos',['Si neutrófilos < 100/µL por > 7 días','Levofloxacino 500 mg/día','LMA/SMD en inducción: posaconazol 300 mg c/12 h el día 1, luego 300 mg/día'])]:
    x,y=at(dx,dy); bx=50 if side=='l' else 935
    card(bx,cy,415,h,f'{k}. {t}',TE,it,25)
    s+=P(f'M{465 if side=="l" else 935},{cy+40} L{x},{y}',st=TE,w=3)+mark(x,y,k,TE)
y=1100; s+=banner(y,2,'Antes de indicar posaconazol'); y+=40
box(y,250,RD,'Revisar interacciones',['Venetoclax: contraindicado al inicio y en la escalada de LLC; en LMA reducir la dosis','Vincristina: más neurotoxicidad; usar azol solo si no hay alternativa','QT y función hepática'],'#fdeae6'); y+=310
y=foot(y,'ASCO/IDSA 2018 [166] · AGIHO 2022 [234] · ECIL 5 [235] · ASCO VHB 2020 [168]','Ensayos [171] [172] · ficha de posaconazol [238]. Figura esquemática.')
out('sop-1-infecciones',y+30)

title('Soporte: defensas','Factores de colonias, inmunoglobulina y vacunas')
s+=banner(240,1,'G-CSF según riesgo de neutropenia febril'); y=280
box(y,210,TE,'≈ 20 % o más',['Profilaxis primaria, si no hay un esquema igual de eficaz que no la requiera'],'#e8f4e9',50,620,30)
box(y,210,'#8a6414','Menos de 20 %',['Considerar si hay alto riesgo por edad, comorbilidad o enfermedad'],'#fdf3dc',700,650,30); y+=240
box(y,165,TE,'Dosis',['Filgrastim 5 µg/kg/día SC desde ≥ 24 h tras la quimioterapia','Pegfilgrastim 6 mg por ciclo; no entre 14 días antes y 24 h después']); y+=235
s+=banner(y,2,'Hipogammaglobulinemia'); y+=40
box(y,260,RUST,'IgG < 4 g/L o infecciones graves o repetidas',['IgIV 0,4 g/kg cada 4 semanas, o cotrimoxazol 160/800 mg diario','RATIONAL (63 pacientes): resultados similares; no demuestra equivalencia','Cochrane 2026: sin efecto claro en mortalidad; evidencia antigua, de certeza muy baja a baja']); y+=330
s+=banner(y,3,'Vacunas'); y+=40
box(y,400,TE,'Inactivadas: sí',['Influenza anual','Neumococo: conjugada y, ≥ 8 semanas después, polisacárida 23 (linfoides)','Zóster recombinante','Anti-CD20: vacunar antes; hasta 6 meses después casi no responden'],'#e8f4e9',50,620,28)
box(y,400,RD,'Vivas: no',['Mientras haya inmunosupresión','Habitualmente ≥ 3 meses tras quimioterapia y ≥ 6 meses tras rituximab','Tampoco con ruxolitinib o ITK'],'#fdeae6',700,650,28); y+=460
y=foot(y,'ASCO 2026 [167] · fichas FDA [236] [237] · RATIONAL [173] · Cochrane [243]','ECIL 7 [169] · AGIHO 2022 [234].')
out('sop-2-gcsf-vacunas',y+30)

title('Soporte: náuseas y viscosidad','Antieméticos según riesgo · síndrome de hiperviscosidad')
s+=banner(240,1,'Riesgo emetógeno'); y=280
for n,c,f,a,b in [('Alto',RD,'#fdeae6','Carmustina, ciclofosfamida ≥ 1500 mg/m², dacarbazina','NK1 + 5-HT3 + dexametasona + olanzapina'),('Moderado',RUST,'#fbe9df','Citarabina > 1000, daunorubicina, idarubicina, doxorubicina, bendamustina, azacitidina','5-HT3 + dexametasona'),('Bajo','#8a6414','#fdf3dc','Citarabina ≤ 1000, etopósido, metotrexato, bortezomib','Una dosis de 5-HT3 o dexametasona'),('Mínimo',TE,'#e8f4e9','Rituximab, vincristina, fludarabina, daratumumab','Sin profilaxis rutinaria')]:
    box(y,135,c,f'{n}: {b[0].lower()+b[1:] if n!="Alto" else b}',[a],f,50,1300,28); y+=155
y+=60; s+=banner(y,2,'Hiperviscosidad'); y+=60
cx=260; s+=person(cx,y,.42,[])
for k,dx,dy in [('1',-60,20),('2',60,90),('3',-150,300)]: s+=mark(cx+dx*.42,y+dy*.42,k,RD)
box(y,370,RD,'Sospechar',['1. Cefalea, vértigo, confusión, convulsiones','2. Visión borrosa: hacer fondo de ojo; epistaxis o gingivorragia','3. Sobre todo Waldenström (IgM ≥ 3 g/dL); menos, mieloma IgA o IgG'],'#fff',500,850,30); y+=420
box(y,240,TE,'Actuar',['Plasmaféresis urgente y tratar la enfermedad','Evitar transfundir glóbulos rojos antes de bajar la viscosidad [PV]','Rituximab puede subir la IgM al inicio'],'#e8f4e9'); y+=300
y=foot(y,'MASCC/ESMO 2023 [239] · ASCO 2020 [170] · Weaver 2020 [240]','[PV] = pendiente de verificar. Figuras esquemáticas.')
out('sop-3-emesis-viscosidad',y+30)

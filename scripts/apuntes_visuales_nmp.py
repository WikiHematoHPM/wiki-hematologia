import subprocess, os
from html import escape
from PIL import ImageFont
def fc(q): return subprocess.run(['fc-match','-f','%{file}',q],capture_output=True,text=True).stdout
FR=ImageFont.truetype(fc('Inter:style=Regular'),40); FB=ImageFont.truetype(fc('Inter:style=Bold'),40)
BG='#14213d';CARD='#1f3058';W_='#ffffff';MU='#b9c4de';YE='#ffd166';CO='#ff6b6b';TE='#2ec4b6';PU='#b388eb';BL='#5aa9ff'
W=1400;s=''
def T(x,y,t,size,c=W_,w=400,a='start'):
    return f'<text x="{x}" y="{y}" font-family="Inter" font-size="{size}" font-weight="{w}" fill="{c}" text-anchor="{a}">{escape(t)}</text>'
def wrap(t,maxw,size,f=FR):
    out=[];cur=''
    for q in t.split(' '):
        n=(cur+' '+q).strip()
        if f.getlength(n)*size/40>maxw and cur: out.append(cur);cur=q
        else:cur=n
    return out+[cur]
def rect(x,y,w,h,f,st,sw=3,r=26): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="{st}" stroke-width="{sw}"/>'
def path(d,c,w=18,dash=''):
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {f"stroke-dasharray={chr(34)}{dash}{chr(34)}" if dash else ""}/>'
def station(x,y,n,c): return f'<circle cx="{x}" cy="{y}" r="38" fill="{W_}" stroke="{c}" stroke-width="12"/>'+T(x,y+14,str(n),38,BG,800,'middle')
def platelet(x,y,sc=1,mood='ok'):
    o=f'<g transform="translate({x},{y}) scale({sc})"><path d="M-55,-5 C-60,-42 -20,-52 8,-44 C42,-58 68,-24 56,4 C70,34 28,54 2,42 C-30,58 -68,30 -55,-5Z" fill="#f4b6e0" stroke="#fff" stroke-width="4"/>'
    o+='<circle cx="-16" cy="-6" r="7" fill="#14213d"/><circle cx="20" cy="-6" r="7" fill="#14213d"/>'
    o+=f'<path d="{"M-12,22 Q2,10 18,22" if mood=="sad" else "M-12,14 Q2,30 18,14"}" fill="none" stroke="#14213d" stroke-width="5" stroke-linecap="round"/></g>'
    return o
def card(x,y,w,title,color,items,size=28,h=None):
    lines=[]
    for it in items:
        for k,l in enumerate(wrap(it,w-75,size)): lines.append((k==0,l))
        lines.append(None)
    lines.pop()
    tl=wrap(title,w-50,37,FB)
    need=40+len(tl)*46+10+sum(12 if l is None else 40 for l in lines)+22
    h=h or need
    o=rect(x,y,w,h,CARD,color,4); yy=y+55
    for l in tl: o+=T(x+28,yy,l,37,color,800); yy+=46
    yy+=8
    for l in lines:
        if l is None: yy+=12; continue
        if l[0]: o+=f'<circle cx="{x+34}" cy="{yy-9}" r="6" fill="{color}"/>'
        o+=T(x+52,yy,l[1],size); yy+=40
    return o,h


def sheet(name,title,sub,stations,final,foot):
    global s
    s=''
    s+=T(55,100,title,70,W_,800)+T(58,152,sub,30,MU)+platelet(1290,90,1.0)
    X=105; y=215; mids=[]; out=[]
    for n,(color,t,items) in enumerate(stations,1):
        c,h=card(190,y,1155,t,color,items,30); mid=y+h/2
        out.append(c+path(f'M{X},{mid} L190,{mid}',color,10)+station(X,mid,n,color)); mids.append((mid,color)); y+=h+40
    for (m1,c1),(m2,c2) in zip(mids,mids[1:]): s+=path(f'M{X},{m1} L{X},{m2}',c1)
    s+=''.join(out)
    s+=rect(190,y,1155,120,YE,YE)+T(767,y+75,final,37,BG,800,'middle'); y+=180
    for l in foot: s+=T(55,y,l,24,MU); y+=38
    open(f'out/{name}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{y+15}"><rect width="{W}" height="{y+15}" fill="{BG}"/>{s}</svg>')
    subprocess.run(['rsvg-convert',f'out/{name}.svg','-o',f'out/{name}.png'],check=True)
sheet('nmp-1-policitemia-vera','Policitemia vera','Objetivo: hematocrito <45 %',[
(TE,'Diagnosticar (3 mayores, o los 2 primeros + el menor)',['Mayor 1: Hb >16,5 (H) o >16 g/dL (M), o Hto >49 % / >48 %','Mayor 2: médula con panmielosis','Mayor 3: JAK2 V617F o exón 12','Menor: eritropoyetina baja']),
(CO,'Estratificar',['Bajo riesgo: <60 años y sin trombosis','Alto riesgo: ≥60 años o trombosis previa']),
(YE,'Base para todos',['Flebotomía hasta Hto <45 % (CYTO-PV)','AAS 81–100 mg/día si no hay contraindicación']),
(PU,'Citorreducción: alto riesgo o mala tolerancia',['Hidroxiurea 500–1500 mg/día','Ropeginterferón alfa-2b: 100 µg cada 2 semanas, hasta 500 µg']),
(BL,'Resistencia o intolerancia a hidroxiurea',['Ruxolitinib 10 mg cada 12 h (RESPONSE)'])],
'Vigilar trombosis y progresión a mielofibrosis',['OMS 2022 [59] · CYTO-PV [223] · PROUD-PV [152] · RESPONSE [151]','Criterios y ensayos por resumen o tablas publicadas [V-RS].'])
sheet('nmp-2-trombocitemia-esencial','Trombocitemia esencial','Diagnóstico y riesgo de trombosis (IPSET revisado)',[
(TE,'Diagnosticar',['Plaquetas ≥450 × 10⁹/L','Médula: megacariocitos grandes y maduros','Sin criterios de otra neoplasia mieloide','JAK2, CALR o MPL','Se exigen los 4, o los 3 primeros + marcador clonal o ausencia de causa reactiva']),
(BL,'Muy bajo: ≤60 años, sin trombosis, JAK2 no mutado',['AAS si hay riesgo cardiovascular; sin él no es imprescindible']),
(YE,'Bajo: ≤60 años, sin trombosis, JAK2 mutado',['AAS; considerar cada 12 h, sobre todo con riesgo cardiovascular']),
(PU,'Intermedio: >60 años, sin trombosis, JAK2 no mutado',['Citorreducción favorecida, no obligatoria; alternativa AAS cada 12 h']),
(CO,'Alto: trombosis previa, o >60 años con JAK2 mutado',['Citorreducción (hidroxiurea) + antitrombótico','Segunda línea: anagrelida o interferón'])],
'Plaquetas >1000 × 10⁹/L: descartar von Willebrand adquirido',['OMS [59] · IPSET revisado, Barbui 2015 [221] (texto completo).','La conducta por grupo es sugerencia de los autores, sin validación prospectiva.'])
sheet('nmp-3-mielofibrosis','Mielofibrosis','Primaria, post-PV y post-TE',[
(TE,'Estratificar',['GIPSS (solo genética): 0, 1, 2 y ≥3 puntos = SG mediana 26,4 · 8 · 4,2 · 2 años','MIPSS70+ v2.0: suma cariotipo, mutaciones, CALR, síntomas, anemia y blastos']),
(CO,'¿Candidato a alo-trasplante? (única cura)',['DIPSS int-2/alto, MIPSS70 o MIPSS70+ alto, o MTSS bajo/intermedio','Bazo >5 cm o sintomático: tratarlo antes, idealmente con inhibidor de JAK']),
(YE,'Bazo y síntomas',['Ruxolitinib 5–20 mg cada 12 h según plaquetas','Alternativa: fedratinib 400 mg/día (plaquetas ≥50 × 10⁹/L)']),
(PU,'Anemia',['Momelotinib 200 mg/día (MOMENTUM)']),
(BL,'Plaquetas <50 × 10⁹/L',['Pacritinib 200 mg cada 12 h (PERSIST)'])],
'El inhibidor de JAK se elige según las citopenias',['GIPSS [143] · MIPSS70+ [142] · EBMT/ELN 2024 [150] · COMFORT-I [147] · MOMENTUM [146] · PERSIST [148][149]','Fuentes por resumen [V-RS].'])
sheet('nmp-4-lmc','Leucemia mieloide crónica','BCR::ABL1: el recorrido del tratamiento (ELN 2025)',[
(TE,'Confirmar y estratificar',['BCR::ABL1 por PCR, FISH o citogenética','Score ELTS: edad, bazo, plaquetas y blastos']),
(CO,'Primera línea',['Imatinib 400 mg/día','Dasatinib 100 mg/día · nilotinib 300 mg cada 12 h · bosutinib 400 mg/día','Asciminib 80 mg/día (disponibilidad variable)']),
(YE,'Hitos favorables (BCR::ABL1 IS)',['3 meses: ≤10 %','6 meses: ≤1 %','12 meses: ≤0,1 %']),
(PU,'Si no responde',['Revisar adherencia y mutaciones; cambiar de ITK','Tras ≥2 ITK: asciminib (ASCEMBL)','Evaluar alo-trasplante en fase avanzada o falla múltiple']),
(BL,'¿Suspender? Mínimo en fase crónica',['ITK >5 años (>4 con 2.ª generación)','RM4 o mejor por >2 años','Controles frecuentes; reiniciar si se pierde la RMM'])],
'PCR cuantitativa cada 3 meses al inicio',['ELN 2025 [153] (texto parcial) · ELTS [154] · ASC4FIRST [224] · ASCEMBL [155]','Verificar dosis y disponibilidad local.'])

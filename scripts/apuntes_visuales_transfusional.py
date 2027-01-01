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
sheet('mt-1-globulos-rojos','Glóbulos rojos','¿Con qué hemoglobina transfundir? Adulto estable',[
(TE,'Hb < 7 g/dL: la regla',['Adultos hospitalizados estables (recomendación fuerte)','Incluye hemato-oncológicos (condicional)']),
(YE,'Hb < 7,5 g/dL',['Cirugía cardíaca']),
(PU,'Hb < 8 g/dL',['Cirugía ortopédica','Enfermedad cardiovascular preexistente']),
(CO,'Infarto agudo con anemia',['AABB 2023 no fija umbral','MINT: restrictiva 16,9 % vs liberal 14,5 % de muerte o reinfarto (p = 0,07)']),
(BL,'Después de cada unidad',['Reevaluar síntomas y sangrado antes de pedir otra'])],
'El número orienta; decide el contexto clínico',['AABB 2023 [106] · MINT [242]. Revisados por resumen [V-RS].'])
sheet('mt-2-plaquetas','Plaquetas','AABB/ICTMG 2025 · sin sangrado mayor',[
(TE,'< 10 × 10⁹/L',['Quimioterapia o alo-trasplante','Trombocitopenia por consumo en adultos','CVC en sitio compresible']),
(BL,'< 20 × 10⁹/L',['Punción lumbar (antes 50)','Radiología intervencional de bajo riesgo']),
(YE,'< 50 × 10⁹/L',['Cirugía mayor no neuroaxial','Radiología intervencional de alto riesgo']),
(CO,'Sin profilaxis',['Autotrasplante en adultos','Aplasia medular','Dengue'])],
'Una unidad basta: más dosis no es mejor',['AABB/ICTMG 2025 [241] · dosis: AABB 2015 [107].','Revisados por resumen [V-RS].'])
sheet('mt-3-reacciones','Reacción transfusional','Disnea, fiebre o hipotensión durante la transfusión',[
(CO,'Primero: detener la transfusión',['Controlar signos vitales y vía venosa','Verificar identidad y componente; avisar al banco de sangre']),
(YE,'Fiebre',['Febril no hemolítica: antipirético, tras descartar hemólisis y sepsis','Hemólisis aguda: hidratar; vigilar riñón y CID','Sepsis: cultivos y antibiótico de amplio espectro']),
(PU,'Alergia',['Leve: antihistamínico','Anafilaxia: adrenalina y soporte vital']),
(TE,'Disnea con sobrecarga: TACO',['Hipertensión, galope, antecedente cardíaco o renal','Oxígeno y diuréticos']),
(BL,'Disnea sin sobrecarga: TRALI',['Edema pulmonar no cardiogénico','Soporte respiratorio; los diuréticos no lo resuelven'])],
'Toda reacción se notifica al banco de sangre',['Delaney, Lancet 2016 [110]. Detalle clínico no verificado contra el texto completo [PV].','Seguir el protocolo local de hemovigilancia.'])
sheet('mt-4-aferesis','Aféresis terapéutica','Categorías ASFA 2023 en hematología',[
(TE,'Categoría I: primera línea',['PTT: recambio plasmático (1A)','Hiperviscosidad sintomática (1B) y antes de rituximab (1C)','Anemia falciforme con ACV agudo: recambio de glóbulos rojos (1C)']),
(YE,'Categoría II: segunda línea',['Trombocitosis sintomática: trombocitaféresis (2C)']),
(PU,'Categoría III: decidir caso a caso',['Hiperleucocitosis: leucaféresis (2B)','Trombocitosis profiláctica (2C)']),
(CO,'Vigilar',['Hipocalcemia por citrato: parestesias, tetania','Hipotensión, alergia, catéter','Coagulación y fibrinógeno antes y durante'])],
'La leucaféresis no debe retrasar la quimioterapia',['ASFA 9.ª edición [109]: categorías verificadas; lista de complicaciones [PV].'])

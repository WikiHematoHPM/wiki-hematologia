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
# cabecera
s+=T(55,100,'PTI del adulto',76,W_,800)+T(58,152,'Trombocitopenia inmune primaria · la ruta del tratamiento (ASH 2026)',30,MU)
s+=platelet(1270,100,1.15,'sad')+T(1270,200,'<100 ×10⁹/L',30,YE,700,'middle')
X=105; y=240
def step(n,color,title,items):
    global s,y
    c,h=card(190,y,1155,title,color,items)
    s_=c+path(f'M{X},{y+h/2} L190,{y+h/2}',color,10)+station(X,y+h/2,n,color)
    mid=y+h/2; y+=h+45
    return s_,mid,h
a,m1,h1=step(1,BL,'¿Es PTI? Diagnóstico de exclusión',['Plaquetas autodestruidas y producción insuficiente; el sangrado se correlaciona poco con el recuento','Ante la duda: corticoide ± IVIG por ≤2 semanas; si suben las plaquetas, apoya el diagnóstico'])
b,m2,h2=step(2,YE,'Primera línea: dos fármacos',['Corticoide ± IVIG + rituximab, o + agente trombopoyético (condicional, certeza baja)','Dexametasona 40 mg × 4 días (1–3 ciclos) o prednis(ol)ona 0,5–2 mg/kg/día','Corticoide ≤6 semanas'])
s+=path(f'M{X},{m1} L{X},{m2}',BL)+a+b
# bifurcacion
fy=y
c3,h3=card(50,fy+150,630,'Agente trombopoyético',TE,['Recomendación FUERTE (certeza moderada)','Respuesta durable a 12 meses: 89\u00a0% vs 70\u00a0%','Eltrombopag, romiplostim, avatrombopag','Vigilar trombosis'],27)
c4,h4=card(720,fy+150,625,'Rituximab',PU,['Condicional (certeza baja)','375 mg/m² semanal × 4','Útil si se quiere evitar tratamiento crónico','Antes: tamizar VHB; baja la respuesta a vacunas'],27)
hb=max(h3,h4)
c3,_=card(50,fy+150,630,'Agente trombopoyético',TE,['Recomendación FUERTE (certeza moderada)','Respuesta durable a 12 meses: 89\u00a0% vs 70\u00a0%','Eltrombopag, romiplostim, avatrombopag','Vigilar trombosis'],27,hb)
c4,_=card(720,fy+150,625,'Rituximab',PU,['Condicional (certeza baja)','375 mg/m² semanal × 4','Útil si se quiere evitar tratamiento crónico','Antes: tamizar VHB; baja la respuesta a vacunas'],27,hb)
fork=fy+55
s+=path(f'M{X},{m2+46} L{X},{fork} Q{X},{fork+40} {X+40},{fork+40} L325,{fork+40} Q365,{fork+40} 365,{fy+150}',TE)
s+=path(f'M{X},{m2+46} L{X},{fork} Q{X},{fork+40} {X+40},{fork+40} L995,{fork+40} Q1032,{fork+40} 1032,{fy+150}',PU,8)
s+=station(X,fork,3,TE)+T(190,fork+8,'Segunda línea: falló el corticoide',42,W_,800)
s+=c3+c4
y=fy+150+hb
s+=path(f'M365,{y} Q365,{y+40} 325,{y+40} L{X+40},{y+40} Q{X},{y+40} {X},{y+80}',CO)
s+=path(f'M1032,{y} Q1032,{y+40} 992,{y+40} L325,{y+40}',CO,8)
y0=y+40; y+=85
d,m4,h4_=step(4,CO,'Si no puede o no quiere lo anterior',['Inhibidor de BTK (rilzabrutinib 400 mg c/12 h), inhibidor de SYK o micofenolato (certeza muy baja, sin orden de preferencia)','Azatioprina: menos favorable, pero segura en embarazo'])
e,m5,h5=step(5,PU,'Esplenectomía: sin apuro',['Diferir ≥1 año desde el diagnóstico, si es posible','Vacunar ≥2 semanas antes; riesgo de sepsis y trombosis de por vida'])
s+=path(f'M{X},{y0+40} L{X},{m4}',CO)+path(f'M{X},{m4} L{X},{m5}',PU)+d+e
s+=rect(190,y,1155,150,YE,YE)+T(230,y+100,'1 sola',72,BG,800)+T(520,y+65,'recomendación fuerte en toda la guía:',32,BG,700)+T(520,y+110,'agente trombopoyético en segunda línea',32,BG,400)+platelet(X,y+75,.9)
y+=215
s+=T(55,y,'Cuándo tratar: la guía ASH 2026 no define un umbral de plaquetas.',27,MU)
s+=T(55,y+45,'Cuker et al. ASH, Blood Adv 2026 (PMID 42617047; texto completo) · Rilzabrutinib: LUNA3 (PMID 42753771; resumen)',24,MU)
H=y+85
open('out/pti-adulto.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}"><rect width="{W}" height="{H}" fill="{BG}"/>{s}</svg>')
subprocess.run(['rsvg-convert','out/pti-adulto.svg','-o','out/pti-adulto.png'],check=True)

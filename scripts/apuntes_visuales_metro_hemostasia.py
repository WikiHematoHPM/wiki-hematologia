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

s+=T(55,100,'Hemostasia y trombosis',76,W_,800)+T(58,152,'Cinco cuadros que hay que reconocer a tiempo',30,MU)
s+=platelet(1270,100,1.15,'sad')
X=105; y=215; mids=[]; out=[]
def step(n,color,title,items):
    global y
    c,h=card(190,y,1155,title,color,items)
    mid=y+h/2
    out.append(c+path(f'M{X},{mid} L190,{mid}',color,10)+station(X,mid,n,color))
    mids.append((mid,color)); y+=h+42
step(1,TE,'von Willebrand: el sangrado hereditario más frecuente',['Sangrado mucocutáneo. Pedir VWF:Ag, VWF:RCo y FVIII:C','Desmopresina 0,3 µg/kg en tipos 1 y 2A; NUNCA en 2B','Concentrado de VWF si la desmopresina no sirve'])
step(2,CO,'PTT: emergencia',['Trombocitopenia + esquistocitos: calcular PLASMIC','PLASMIC ≥6: recambio plasmático + corticoides + caplacizumab sin esperar ADAMTS13','ADAMTS13 <10 % confirma'])
step(3,YE,'CID: tratar la causa',['Score ISTH 2025 ≥5: CID abierta; repetir a diario','Reponer solo si sangra o habrá un procedimiento'])
step(4,PU,'TIH: calcular 4Ts antes de pedir exámenes',['≤3: casi descartada, no testear','≥4: suspender heparina y usar anticoagulante no heparínico (argatrobán, fondaparinux, bivalirudina, DOAC)','No transfundir plaquetas; warfarina solo con plaquetas >150 ×10⁹/L'])
step(5,BL,'Hemofilia adquirida A',['Adulto mayor que sangra con aPTT prolongado aislado','Mezcla que no corrige, FVIII bajo, inhibidor Bethesda','rFVIIa o CCPa para el sangrado + inmunosupresión siempre'])
for (m1,c1),(m2,c2) in zip(mids,mids[1:]): s+=path(f'M{X},{m1} L{X},{m2}',c1)
s+=''.join(out)
s+=rect(190,y,1155,150,YE,YE)+T(230,y+95,'No testear',60,BG,800)+T(640,y+65,'trombofilias de rutina antes de',32,BG,700)+T(640,y+110,'anticonceptivos (fuerte, ASH 2023)',32,BG)+platelet(X,y+75,.9)
y+=215
s+=T(55,y,'ASH, ISTH y consenso AHA 2018–2025 · Fuentes revisadas solo por resumen [V-RS]',24,MU)
s+=T(55,y+40,'SAF: ver la página. TVP/EP: apunte propio.',24,MU)
H=y+75
open('out/hemostasia-trombosis.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}"><rect width="{W}" height="{H}" fill="{BG}"/>{s}</svg>')
subprocess.run(['rsvg-convert','out/hemostasia-trombosis.svg','-o','out/hemostasia-trombosis.png'],check=True)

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
sheet('lla-1-primera-linea','LLA-B del adulto mayor','Primera línea: el recorrido según BCR::ABL1',[
(TE,'Antes de tratar',['Prefase para estabilizar','Comorbilidad, estado funcional y fragilidad','BCR::ABL1, CD20, CD19, CD22']),
(CO,'Ph positiva: el ITK es la base',['D-ALBA: dasatinib + corticoides y luego blinatumomab; SG 95 % a 18 meses (mediana 54 años)','PhALLCON: con quimioterapia reducida, RC con EMR negativa 34 % con ponatinib vs 17 % con imatinib','Ponatinib 30 mg, bajar a 15 mg con EMR negativa']),
(PU,'Ph negativa: menos quimioterapia, más anticuerpos',['EWALL-INO (≥55 años): inotuzumab + baja intensidad; RC/RCp 90 %, SG 73 % a 1 año','Mini-hyper-CVD + inotuzumab ± blinatumomab (≥60 años): SLP 44 % a 5 años','CD20+: rituximab (evidencia aleatorizada solo hasta 59 años)']),
(BL,'Consolidación con blinatumomab (Ph−, EMR negativa)',['E1910: SG a 3 años 85 % vs 68 %','En ≥55 años: 70 % vs 65 %, sin significación clara'])],
'La EMR decide el siguiente paso (umbral 0,01 %)',['ELN 2024 [204] · D-ALBA [205] · PhALLCON [206] · E1910 [207] · EWALL-INO [208] · MDACC [209]','E1910 a texto completo; el resto por resumen o extracto [V-RS].'])
sheet('lla-2-seguridad-recaida','LLA-B: seguridad y recaída','Lo que no puede faltar',[
(TE,'Sistema nervioso central',['Profilaxis en todos: intratecal (8–15 dosis) + fármacos que penetren al SNC','Intensificarla en regímenes sin quimioterapia']),
(CO,'Inotuzumab: cuidar el hígado',['Obstrucción sinusoidal: 11 % en INO-VATE','Antes de alo-TPH: máximo 2 ciclos y sin doble alquilante']),
(YE,'Blinatumomab y ponatinib',['Blinatumomab: vigilar neurotoxicidad (grado ≥3: 23 % vs 5 % en E1910)','Ponatinib: vigilar eventos arteriales']),
(PU,'Toxicidad en mayores',['Primera experiencia con inotuzumab + quimioterapia reducida + rituximab (>63 años): mortalidad en remisión 22–25 %']),
(BL,'Recaída o refractariedad',['TOWER, blinatumomab: SG mediana 7,7 vs 4,0 meses','INO-VATE, inotuzumab: RC/RCi 81 % vs 29 %','Derivar a un centro con experiencia'])],
'Ofrecer un ensayo clínico cuando exista',['ELN 2024 [204] · E1910 [207] · TOWER [210] · INO-VATE [211]','Fuentes por resumen o extracto [V-RS], salvo E1910 (texto completo).'])

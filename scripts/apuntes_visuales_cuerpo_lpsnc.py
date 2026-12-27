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
def head(cx,top):
    o=f'<g transform="translate({cx},{top})">'
    o+=P('M-150,330 C-150,290 -185,270 -200,225 C-240,80 -140,0 10,0 C140,0 215,85 210,185 L250,265 C252,282 225,285 212,288 L212,345 C205,385 160,385 115,378 L110,450 L-60,450 L-65,385 C-100,375 -140,360 -150,330Z',SKIN,SK,7)
    o+=P('M-165,190 C-185,90 -90,35 15,38 C110,36 175,95 165,165 C160,215 100,222 60,212 C30,245 -40,240 -70,215 C-120,232 -158,225 -165,190Z','#e9a9a0',RD,6)
    for d in ('M-120,90 C-80,120 -90,150 -130,160','M-40,55 C-20,95 -60,120 -40,160 C-20,190 10,180 20,205','M50,55 C40,100 90,100 80,140 C70,170 110,180 140,170','M100,75 C95,105 130,110 150,130'):
        o+=P(d,st=RD,w=5)
    o+=P('M-70,225 C-140,230 -130,300 -70,285 C-35,275 -30,240 -70,225Z','#d98c82',RD,5)
    o+=P('M5,228 C0,300 -5,350 -5,445',st='#d98c82',w=30)
    o+=C(158,235,27,'#fff',INK,5)+C(168,235,11,TE)
    return o+'</g>'
def title(t,sub):
    global s
    s+=T(55,100,t,62,INK,800)+T(58,150,sub,29,MU)

s='';title('Linfoma primario del SNC','Diagnóstico y etapificación · guía BSH 2026')
s+=head(700,215)+mark(720,330,1)+mark(858,450,2)+mark(700,600,3)
card(40,200,420,330,'1 · Encéfalo',RD,['RM con contraste y difusión: elección','Biopsia guiada: patrón de oro','La RM sola no basta'])
card(960,200,400,330,'2 · Ojo',TE,['Compromiso en ~20 %','Oftalmólogo en TODOS','Sospecha ocular sin biopsia: vitrectomía'])
card(40,560,420,300,'3 · LCR y médula',AM,['Citología + citometría','MYD88 L265P: apoyo si no se puede biopsiar','RM de columna solo con síntomas'])
card(960,560,400,300,'Fuera del SNC',RUST,['PET/CT en todos','Ecografía testicular: considerar','Médula ósea: no de rutina'])
s+=R(40,900,1320,170,'#fdecec','#c0392b',4)+T(75,960,'Antes de la biopsia: evitar los corticoides',40,RD,800)
lines(75,1010,['Si la lesión desaparece con ellos: suspender, RM en 4–6 semanas y biopsiar al recrecer. Serología VIH, VHB y VHC en todos.'],1250,28)
s+=T(700,1125,'Cwynarski K et al., Br J Haematol 2026 [213] · texto completo [V-TF] · Wiki de Hematología',23,MU,400,'middle')
out('lpsnc-1-diagnostico',1155)

s='';title('LPSNC: tratamiento','La aptitud decide la ruta y se reevalúa en cada ciclo')
y=200
def row(col,who,reg,items,h):
    global s,y
    s+=R(40,y,1320,h,'#fff',col,4)+R(40,y,24,h,col,r=10)
    s+=T(95,y+52,who,28,MU,700)+T(95,y+112,reg,50,col,800)
    lines(560,y+52,items,760,28); y+=h+24
row(RUST,'≤70 años y apto','MATRix ×4',['ECOG 0–3 (<65) o 0–2 (65–70)','Cosechar progenitores tras ciclo 1–2','Luego: tiotepa + trasplante autólogo'],200)
row(TE,'No apto MATRix','R-MA',['Si aún puede trasplantarse (≤80 años)','Consolidar con tiotepa 10 mg/kg + trasplante'],180)
row(AM,'No trasplantable','R-MP',['Tolera metotrexato en dosis altas','Mantención con procarbazina'],160)
row(RD,'No tolera MTX','Paliativo',['Temozolomida, radioterapia, dexametasona o soporte'],150)
s+=R(40,y,650,330,'#fff',INK,3)+T(70,y+50,'Claves',34,INK,800)
lines(70,y+100,['MTX ≥3 g/m²: 500 mg/m² en 30 min + 2–4 h','Aptitud dudosa: 1 ciclo de R-MTX y reevaluar','Sin quimioterapia intratecal','Tiotepa 20 mg/kg; 10 si >70 años','No usar BEAM'],590,27)
s+=R(710,y,650,330,'#fff',INK,3)+T(740,y+50,'Después',34,INK,800)
lines(740,y+100,['RM cada 2 ciclos y tras consolidar','Radioterapia: pesar neurotoxicidad, sobre todo ≥60 años','Cognición basal y seriada (MoCA)','Recaída: ensayo; trasplante si no lo tuvo'],590,27)
y+=385
s+=T(700,y,'Cwynarski K et al., Br J Haematol 2026 [213] · texto completo [V-TF]. Dosis de esquemas: ver protocolo.',23,MU,400,'middle')
out('lpsnc-2-tratamiento',y+30)

import subprocess
from html import escape
from PIL import ImageFont
def fc(q): return subprocess.run(['fc-match','-f','%{file}',q],capture_output=True,text=True).stdout
FR=ImageFont.truetype(fc('Inter:style=Regular'),40); FB=ImageFont.truetype(fc('Inter:style=Bold'),40)
INK='#222831';MU='#667085';MAR='#7a1f2b';BL='#2f6690'
STY={'n':('#f4f6f8','#98a2b3',INK),'q':('#eaf2f9',BL,INK),'r':('#fdecec','#c0392b','#8e1b10'),'g':('#e9f5ec','#2e7d4f',INK),'y':('#fff6df','#c98a0b',INK),'m':(MAR,MAR,'#ffffff')}
W=1400
def wrap(t,maxw,size,f):
    out=[];cur=''
    for q in t.split(' '):
        n=(cur+' '+q).strip()
        if f.getlength(n)*size/40>maxw and cur: out.append(cur);cur=q
        else:cur=n
    return out+[cur]
def T(x,y,t,size,c=INK,w=400,a='middle',fam='Inter'):
    return f'<text x="{x}" y="{y}" font-family="{fam}" font-size="{size}" font-weight="{w}" fill="{c}" text-anchor="{a}">{escape(t)}</text>'
class D:
    def __init__(s,title,sub):
        s.e=[];s.o=[];s.bottom=0
        s.o.append(T(50,95,title,58,MAR,700,'start','DejaVu Serif'))
        s.o.append(T(52,147,sub,29,MU,400,'start'))
    def box(s,cx,y,w,head,body=(),k='n'):
        fill,st,tc=STY[k]; L=[]
        for l in wrap(head,w-36,30,FB): L.append((l,700,30))
        for b in body:
            for l in wrap(b,w-36,27,FR): L.append((l,400,27))
        h=26+len(L)*38
        s.o.append(f'<rect x="{cx-w/2}" y="{y}" width="{w}" height="{h}" rx="18" fill="{fill}" stroke="{st}" stroke-width="3"/>')
        yy=y+43
        for l,wt,sz in L:
            assert (FB if wt==700 else FR).getlength(l)*sz/40<=w-20,l
            s.o.append(T(cx,yy,l,sz,tc,wt)); yy+=38
        s.bottom=max(s.bottom,y+h)
        return {'x':cx,'t':y,'b':y+h,'l':cx-w/2,'r':cx+w/2,'m':y+h/2}
    def arrow(s,pts):
        d='M'+' L'.join(f'{x},{y}' for x,y in pts)
        (x0,y0),(x,y)=pts[-2],pts[-1]
        if x==x0: dy=1 if y>y0 else -1; head=f'M{x-10},{y-15*dy} L{x},{y} L{x+10},{y-15*dy}'
        else: dx=1 if x>x0 else -1; head=f'M{x-15*dx},{y-10} L{x},{y} L{x-15*dx},{y+10}'
        for p in (d,head): s.e.append(f'<path d="{p}" fill="none" stroke="{BL}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>')
    def down(s,a,b): s.arrow([(a['x'],a['b']),(a['x'],b['t'])])
    def fan(s,a,bs,y=None):
        y=y or (a['b']+bs[0]['t'])/2
        for b in bs: s.arrow([(a['x'],a['b']),(a['x'],y),(b['x'],y),(b['x'],b['t'])])
    def label(s,x,y,t):
        w=FB.getlength(t)*25/40+22
        s.o.append(f'<rect x="{x-w/2}" y="{y-25}" width="{w}" height="34" rx="17" fill="#fff" stroke="{BL}" stroke-width="2"/>'+T(x,y,t,25,BL,700))
    def save(s,name,foot):
        H=s.bottom+105
        out=''.join(s.e)+''.join(s.o)+T(W/2,H-50,foot,23,MU)+T(W/2,H-18,s.note,23,MU)
        open(f'out/{name}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}"><rect width="{W}" height="{H}" fill="#fff"/>{out}</svg>')
        subprocess.run(['rsvg-convert',f'out/{name}.svg','-o',f'out/{name}.png'],check=True)


d=D('Microangiopatía trombótica (MAT)','Anemia hemolítica microangiopática + trombocitopenia + daño de órgano')
d.note='Adaptado y traducido de la figura de Brocklebank V, Wood KM, Kavanagh D. Wiki de Hematología.'
a=d.box(700,185,1000,'Reconocer la MAT',['Hb ↓ · plaquetas ↓ · LDH ↑ · haptoglobina ↓ · lesión renal','Si la coagulación está alterada, pensar en CID'],'q')
b=d.box(700,a['b']+45,1000,'Urgente: ¿es una PTT?',['Pedir actividad de ADAMTS13 · calcular PLASMIC'],'r'); d.down(a,b)
c=d.box(700,b['b']+45,1000,'Tratar sin esperar el resultado',['Soporte. Evitar transfundir plaquetas si es posible','Adultos: recambio plasmático','Niños: considerar eculizumab de entrada'],'r'); d.down(b,c)
y=c['b']+80
p=d.box(365,y,620,'ADAMTS13 <10 %: PTT',['Recambio plasmático + corticoides + caplacizumab ± rituximab *'],'g')
n=d.box(1035,y,620,'ADAMTS13 >10 %',['Descarta PTT'],'q'); d.fan(c,[p,n])
q=d.box(700,max(p['b'],n['b'])+60,1000,'¿Hay una causa no mediada por complemento?',k='m'); d.arrow([(1035,n['b']),(1035,q['t']-30),(700,q['t']-30),(700,q['t'])])
y=q['b']+50
t=d.box(700,y,1300,'Sí: confirmar y suspender (adultos el recambio; niños el eculizumab)',k='y'); d.down(q,t); y=t['b']+22
rows=[('SHU por E. coli (STEC)','Toxina Shiga: cultivo, serología, PCR','Soporte'),
('SHU neumocócico','Cultivo, antígeno urinario, Coombs +, antígeno T +','Soporte y tratar infección'),
('VIH y otras infecciones','Serologías y cultivos','Tratar infección; puede gatillar SHUa'),
('Fármacos','Identificar el agente causal','Suspender el fármaco'),
('Hipertensión severa','Historia, ECG, ecocardiograma','Tratar la hipertensión'),
('Autoinmune','LES: ANA, anti-DNA · SAF catastrófico: antifosfolípidos · crisis esclerodérmica: anti-Scl70, ACA, ARN pol III','Tratar la enfermedad; IECA en crisis renal'),
('Enfermedad glomerular','Biopsia renal: IgA, vasculitis ANCA, GEFS, membranosa, GNMP/C3','Tratar la enfermedad'),
('Trasplante','De médula ósea, o MAT de novo en órgano sólido','Soporte; corregir rechazo, infección, fármacos'),
('Cáncer','MAT asociada a neoplasia','Soporte; suspender fármaco si procede'),
('Déficit de cobalamina C','Homocisteína ↑, metionina ↓, ácido metilmalónico ↑, gen MMACHC','Hidroxocobalamina + betaína'),
('Mutación DGKE','Estudio genético','Soporte')]
for name,study,tx in rows:
    l=d.box(430,y,760,name,[study],'n'); r=d.box(1130,y,440,tx,[],'g'); d.arrow([(l['r'],l['m']),(r['l'],l['m'])]) if False else None
    y=max(l['b'],r['b'])+14
y+=55
m=d.box(700,y,1300,'No (causas descartadas): SHU atípico mediado por complemento',['Incluye el asociado al embarazo y el post trasplante renal','Adultos: suspender recambio e iniciar eculizumab · Niños: iniciar o continuar','Antes: vacuna antimeningocócica y profilaxis antibiótica *'],'r')
d.arrow([(q['l'],q['m']),(25,q['m']),(25,m['m']),(m['l'],m['m'])])
e=d.box(700,m['b']+55,1300,'Estudiar la predisposición del complemento',['C3, C4, factor H, factor I, anti-factor H, CD46 por citometría','Genética: CFH, CFI, CD46, C3, CFB','También en MAT asociada a infección o secundaria, en casos seleccionados'],'q'); d.down(m,e)
d.box(700,e['b']+35,1300,'* Agregado desde la wiki (no está en la figura de 2018)',['PTT: corticoides, caplacizumab y rituximab (ISTH) · Vacunación previa al bloqueo de C5','Hoy existe además ravulizumab como anti-C5 de acción prolongada'],'y')
d.save('mat-algoritmo','Clin J Am Soc Nephrol 2018;13:300-317 · doi:10.2215/CJN.00620117')

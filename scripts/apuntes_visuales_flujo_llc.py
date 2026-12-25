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


d=D('Leucemia linfocítica crónica','No toda LLC se trata: se trata la enfermedad activa')
d.note='Criterios iwCLL y ANACAN cotejados a texto completo; ensayos por resumen [V-RS]. Wiki de Hematología.'
a=d.box(700,185,1300,'¿Hay enfermedad activa? (iwCLL 2018; basta uno)',['Hb <10 g/dL o plaquetas <100 ×10⁹/L progresivas','Bazo ≥6 cm o ganglios ≥10 cm, o progresivos / sintomáticos','Linfocitos +50 % en 2 meses, o se duplican en <6 meses','Citopenia autoinmune refractaria a corticoides · compromiso extranodal','Baja ≥10 % del peso en 6 meses, fatiga (ECOG ≥2), fiebre ≥2 semanas, sudor nocturno ≥1 mes'],'m')
y=a['b']+75
no=d.box(365,y,620,'No: observar',['Control y hemograma cada 3–6 meses'],'g')
si=d.box(1035,y,620,'Sí: antes de tratar',['FISH (del17p), TP53, IGHV','Comorbilidades y serologías virales'],'q'); d.fan(a,[no,si])
y=max(no['b'],si['b'])+60
q=d.box(700,y,720,'¿del(17p) o mutación TP53?',k='m'); d.arrow([(1035,si['b']),(1035,y-28),(700,y-28),(700,y)])
y=q['b']+85
p=d.box(365,y,620,'Sí',['Inhibidor de BTK continuo (práctica habitual, por verificar [PV])','AMPLIFY excluyó a estos pacientes'],'r')
n=d.box(1035,y,620,'No',['Duración fija con venetoclax, o inhibidor de BTK continuo'],'g'); d.fan(q,[p,n])
y=max(p['b'],n['b'])+50
t=d.box(700,y,1300,'Duración fija: la evidencia',['Venetoclax + obinutuzumab, 12 meses (CLL14): PFS mediana 76,2 vs 36,4 meses','Acalabrutinib + venetoclax ± obinutuzumab (AMPLIFY): PFS 36 meses 76,5 / 83,1 % vs 66,5 %','Ibrutinib + venetoclax (ficha técnica)'],'n')
c=d.box(700,t['b']+30,1300,'En Chile (protocolo ANACAN/MINSAL 2025, GES)',['1.ª línea: venetoclax + rituximab por 24 meses, con o sin del17p/TP53','2.ª línea: ibrutinib indefinido'],'y')
d.save('llc-1-tratamiento','iwCLL 2018 [6] · CLL14 [10] · AMPLIFY [9] · Ficha venetoclax [17] · ANACAN 2025 [36]')

d=D('Venetoclax en LLC: seguridad','El riesgo principal al inicio es el síndrome de lisis tumoral')
d.note='Ficha técnica de la Unión Europea; verificar la ficha ISP Chile y el protocolo local. Wiki de Hematología.'
a=d.box(700,185,1300,'Tomar SIEMPRE con comida',['En ayuno se absorbe mucho menos. El protocolo ANACAN dice «en ayuno»: es un error'],'r')
y=a['b']+35; xs=[195,530,865,1200]; prev=None
ws=[d.box(x,y,300,f'Semana {i+1}' if i<4 else '',[v],'q') for i,(x,v) in enumerate(zip(xs,['20 mg/día','50 mg/día','100 mg/día','200 mg/día']))]
for u,v in zip(ws,ws[1:]): d.arrow([(u['r'],u['m']),(v['l'],v['m'])])
f=d.box(700,ws[0]['b']+55,720,'Desde la semana 5: 400 mg/día',k='m'); d.arrow([(1200,ws[3]['b']),(1200,f['m']),(f['r'],f['m'])])
h=d.box(700,f['b']+45,1300,'Antes de la primera dosis: estratificar (TAC + recuento de linfocitos)',k='n')
y=h['b']+75
r=[d.box(255,y,400,'Bajo',['Ganglios <5 cm y linfocitos <25 ×10⁹/L','Hidratación oral + alopurinol; ambulatorio'],'g'),
d.box(700,y,400,'Medio',['Ganglio 5 a <10 cm o linfocitos ≥25 ×10⁹/L','Hidratar ± EV; hospitalizar si ClCr <80 (considerar)'],'y'),
d.box(1145,y,400,'Alto',['Ganglio ≥10 cm, o linfocitos ≥25 con ganglio ≥5 cm','Hidratación EV, alopurinol ± rasburicasa; HOSPITALIZAR'],'r')]
d.fan(h,r)
y=max(x['b'] for x in r)+35
i=d.box(700,y,1300,'Interacciones',['Inhibidores potentes de CYP3A (azoles): contraindicados en la escalada','Después: reducir a ≤100 mg. Moderados: evitar en escalada o reducir ≥50 %','Evitar inductores, hierba de San Juan, pomelo, naranja amarga y carambola'],'n')
d.box(700,i['b']+30,1300,'Vigilar',['Potasio, ácido úrico, fósforo, calcio y creatinina en cada escalón · neutropenia · infecciones'],'q')
d.save('llc-2-venetoclax','Ficha técnica de venetoclax [17] · ANACAN 2025 [36]')

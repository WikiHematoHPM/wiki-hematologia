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

F='Wiki de Hematología. Verificar fichas técnicas ISP Chile y protocolo local.'

# 1. Diagnóstico y riesgo
d=D('Síndrome mielodisplásico','Citopenias + displasia + clonalidad: clasificar y medir riesgo'); d.note=F
a=d.box(700,185,1300,'Sospecha',['Citopenia persistente sin explicación (≥4 meses), sobre todo anemia macrocítica en mayor de 60 años'],'q')
b=d.box(700,a['b']+55,1300,'Descartar causas no clonales',['B12, folato, hierro, hemólisis, función hepática y renal, fármacos, alcohol']); d.down(a,b)
c=d.box(700,b['b']+55,1300,'Estudio de médula',['Aspirado y biopsia (displasia ≥10 % en ≥1 línea) · cariotipo (≥20 metafases) · FISH','NGS (31 genes del IPSS-M) · EPO sérica · clon HPN por citometría'],'y'); d.down(b,c)
y=c['b']+85
g=d.box(365,y,620,'OMS 2022: definidos por genética',['del(5q) aislada · blastos <5 %','SF3B1 mutado · blastos <5 %','TP53 bialélico'],'n')
m=d.box(1035,y,620,'OMS 2022: por morfología',['Blastos bajos · hipoplásico (≤25 %)','Blastos aumentados 1: MO 5–9 %','Blastos aumentados 2: MO 10–19 %','Con fibrosis'],'n'); d.fan(c,[g,m])
y=max(g['b'],m['b'])+45
k=d.box(700,y,1300,'IPSS-M: mediana de sobrevida global',[],'m')
y=k['b']+35
xs=[245,700,1155]
r1=[d.box(x,y,420,h,[t],c) for x,h,t,c in zip(xs,['Muy bajo','Bajo','Moderado bajo'],['10,6 años','6,0 años','4,6 años'],['g','g','g'])]
y=r1[0]['b']+30
r2=[d.box(x,y,420,h,[t],c) for x,h,t,c in zip(xs,['Moderado alto','Alto','Muy alto'],['2,8 años','1,7 años','1,0 año'],['y','r','r'])]
d.save('smd-1-diagnostico','OMS 2022 [59] · IPSS-M, Bernard 2022 [61] · Verificado por resumen y fuentes secundarias [V-RS]')

# 2. Bajo riesgo
d=D('SMD de bajo riesgo','IPSS-M muy bajo, bajo y moderado bajo: tratar las citopenias'); d.note=F
a=d.box(700,185,1000,'¿del(5q) aislada con anemia?',k='m')
y=a['b']+90
l=d.box(280,y,460,'Sí: lenalidomida',['10 mg/día, días 1–21 cada 28','Vigilar neutropenia y trombocitopenia'],'y')
q=d.box(990,y,720,'No: ¿anemia sintomática o transfusiones?',[],'q'); d.fan(a,[l,q])
y=max(l['b'],q['b'])+70
o=d.box(280,y,460,'No: observar',['Hemograma cada 3–6 meses'],'g')
s=d.box(990,y,720,'Sí: ¿SF3B1 mutado o sideroblastos en anillo?',[],'q'); d.arrow([(690,q['b']),(690,y-32),(280,y-32),(280,y)]); d.down(q,s)
y=s['b']+90
lu=d.box(365,y,620,'Sí: luspatercept',['1 mg/kg SC cada 3 semanas, hasta 1,75','COMMANDS incluyó transfusión-dependientes sin AEE previo y EPO <500'],'g')
ae=d.box(1035,y,620,'No: según EPO',['EPO <500: eritropoyetina 40.000–60.000 U/semana ± G-CSF','Transfusión-dependiente y EPO <500: luspatercept es alternativa','EPO ≥500: hipometilante o ensayo'],'n'); d.fan(s,[lu,ae])
y=max(lu['b'],ae['b'])+75
f=d.box(700,y,1300,'Falla o pérdida de respuesta: segunda línea',['Imetelstat 7,1 mg/kg IV cada 4 semanas (IT ≥8 semanas 40 % vs 15 % con placebo); vigilar citopenias','Luspatercept si no se usó · hipometilante'],'r')
d.arrow([(365,lu['b']),(365,f['t'])]); d.arrow([(1035,ae['b']),(1035,f['t'])])
d.save('smd-2-bajo-riesgo','COMMANDS [63] · IMerge [64] · Lenalidomida [62] · Ficha técnica imetelstat (FDA/EMA) · [V-RS]')

# 3. Alto riesgo
d=D('SMD de alto riesgo','IPSS-M moderado alto, alto y muy alto: tratar al diagnóstico'); d.note=F
a=d.box(700,185,1000,'¿Candidato a alo-TPH?',['Único tratamiento potencialmente curativo: evaluar de inmediato'],'m')
y=a['b']+85
s=d.box(365,y,620,'Sí',['Trasplante sin demora (modelo IPSS-M)','Azacitidina como puente si se requiere'],'g')
n=d.box(1035,y,620,'No',['Azacitidina 75 mg/m² SC × 7 días cada 28','Continuar hasta progresión o toxicidad'],'q'); d.fan(a,[s,n])
y=max(s['b'],n['b'])+50
v=d.box(700,y,1300,'Venetoclax + azacitidina: no es estándar en SMD',['VERONA (509 pacientes): sobrevida 22,2 vs 21,7 meses (HR 0,91; p=0,38), aunque más respuestas','Presentado en congreso; sin publicación en revista encontrada [PV]'],'y')
y=v['b']+35
t=d.box(700,y,1300,'TP53 bialélico',['Pronóstico muy pobre: priorizar ensayo clínico y discutir trasplante precozmente'],'r')
y=t['b']+35
so=d.box(365,y,620,'Soporte',['Plaquetas si <10 ×10⁹/L o sangrado','Antibióticos en neutropenia febril','Quelación: ferritina >1.000 ng/mL y expectativa >1 año (bajo riesgo)'],'n')
re_=d.box(1035,y,620,'Respuesta completa IWG 2023',['Blastos MO <5 % y SP 0 %','Hb ≥10 g/dL · plaquetas ≥100 ×10⁹/L','Neutrófilos ≥1,0 ×10⁹/L','Desaparece la «RC medular»'],'n')
d.save('smd-3-alto-riesgo','AZA-001 [65] · VERONA [66] · Tentori 2024 [67] · IWG 2023 [215] · [V-RS]')

# Trombocitosis
d=D('Trombocitosis: enfoque inicial','Adulto con plaquetas ≥450 ×10⁹/L'); d.note='Traducido y redibujado de «Thrombocytosis for the generalist» (autoría no indicada en la imagen). Wiki de Hematología.'
e=d.box(245,185,420,'Urgencia',['Trombosis aguda, hemorragia mayor o déficit neurológico focal nuevo','Derivación urgente a hematología: plaquetas >1.000 ×10⁹/L'],'r')
c=d.box(700,185,420,'Confirmar el recuento',['Hemogramas previos','Repetir hemograma con diferencial','Revisar el frotis'],'q')
w=d.box(1155,185,420,'Riesgo de sangrado',['Von Willebrand adquirido: estudiar si hay sangrado sin explicación; considerar desde ≥1.000','FVW antígeno, actividad y factor VIII'],'y')
y=max(e['b'],c['b'],w['b'])+40
x=d.box(245,y,420,'No iniciar aspirina solo por la cifra',['Primero aclarar la causa y el riesgo de sangrado'],'m')
t=d.box(700,y,420,'¿Trombocitosis real?',k='q'); d.down(c,t)
no=d.box(1155,y,420,'No: espuria o resuelta',['Terminar el estudio'],'g'); d.arrow([(t['r'],t['m']),(no['l'],t['m'])]); d.label((t['r']+no['l'])/2,t['m']-22,'No')
y=max(x['b'],t['b'],no['b'])+100
re1=d.box(365,y,620,'Buscar causa reactiva',['Ferropenia, pérdida de sangre, cirugía reciente, esplenectomía','Infección, inflamación, neoplasia','Ferritina, saturación de transferrina, PCR, VHS'],'n')
cl=d.box(1035,y,620,'Buscar pistas de clonalidad',['Trombosis previa, esplenomegalia','Hematocrito alto, basofilia, desviación izquierda, frotis atípico','Una causa reactiva puede coexistir con una NMP'],'n'); d.fan(t,[re1,cl],y-45)
y=max(re1['b'],cl['b'])+60
q=d.box(700,y,760,'¿Causa reactiva clara y sin pistas de clonalidad?',k='m')
d.arrow([(365,re1['b']),(365,y-28),(700,y-28),(700,y)]); d.arrow([(1035,cl['b']),(1035,y-28),(700,y-28),(700,y)])
y=q['b']+85
si=d.box(245,y,420,'Sí: tratar la causa',['Repetir hemograma tras la recuperación','Normaliza: terminar el estudio'],'g')
de=d.box(935,y,780,'No: derivar a hematología',['JAK2 V617F y BCR::ABL1','Si JAK2 es negativo: CALR y MPL'],'q'); d.fan(q,[si,de])
d.arrow([(si['r'],si['m']),(de['l'],si['m'])]); d.label((si['r']+de['l'])/2,si['m']-22,'Persiste')
y=max(si['b'],de['b'])+85
res=[d.box(245,y,420,'BCR::ABL1 positivo',['Evaluar leucemia mieloide crónica'],'y'),
 d.box(700,y,420,'JAK2, CALR o MPL positivo',['Biopsia de médula para clasificar la neoplasia mieloide'],'y'),
 d.box(1155,y,420,'Todo negativo',['La TE sigue siendo posible','Si hay alta sospecha: biopsia de médula y NGS mieloide'],'n')]
d.fan(de,res,y-40)
d.save('trombocitosis-algoritmo','Algoritmo aportado por el autor de la wiki; contenido no cotejado contra una guía específica.')

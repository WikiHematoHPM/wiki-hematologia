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
        out=''.join(s.e)+''.join(s.o)+T(W/2,H-50,foot,23,MU)+T(W/2,H-18,'Fuentes revisadas por resumen o metadatos, salvo [87] (texto completo). Wiki de Hematología.',23,MU)
        open(f'out/{name}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}"><rect width="{W}" height="{H}" fill="#fff"/>{out}</svg>')
        subprocess.run(['rsvg-convert',f'out/{name}.svg','-o',f'out/{name}.png'],check=True)

# 1 mapa
d=D('Citopenias: por dónde empezar','1) Cuenta las series  2) Mira el frotis  3) Busca las banderas rojas')
a=d.box(700,190,560,'Hemograma alterado',k='m')
q=d.box(700,a['b']+55,620,'¿Cuántas series están bajas?',k='q'); d.down(a,q)
y=q['b']+75
c=[d.box(255,y,400,'1 serie',['Anemia → ver Anemias','Plaquetas → esquema 3','Neutrófilos → esquema 4']),d.box(700,y,400,'2 series',['Estudiar como pancitopenia, con foco en las series afectadas']),d.box(1145,y,400,'3 series',['Pancitopenia → esquema 2'],'y')]
d.fan(q,c)
y=max(x['b'] for x in c)+50
e=d.box(700,y,620,'¿Hay una serie elevada?',k='q'); y=e['b']+75
f=[d.box(370,y,520,'Eosinófilos altos',['Esquema 5'],'n'),d.box(1030,y,520,'Hb o Hto altos',['Esquema 6'],'n')]; d.fan(e,f)
y=f[0]['b']+60
r=d.box(700,y,1300,'Banderas rojas: hematología HOY',['Blastos o bastones de Auer (¿leucemia promielocítica?)','Esquistocitos + trombocitopenia (microangiopatía trombótica)','Neutropenia febril: antibiótico en menos de 1 hora'],'r')
d.box(700,r['b']+30,1300,'También urgente',['Pancitopenia severa sin causa (<48 h) · Ferritina ≥2000 µg/L: pensar en linfohistiocitosis (HScore)'],'y')
d.save('citopenias-1-mapa','Chew & Kamangar 2024 [87] · Gnanaraj 2018 [88] · Kim 2025 [92]')

# 2 pancitopenia
d=D('Pancitopenia','Hb <10 g/dL, leucocitos <4 y plaquetas <100 ×10⁹/L')
a=d.box(700,185,760,'Reticulocitos + frotis (siempre)',k='m')
r=d.box(700,a['b']+45,1300,'Primero, lo urgente en el frotis',['Blastos o Auer → aspirado medular, descartar leucemia promielocítica','Esquistocitos → microangiopatía trombótica (PTT, SHU, CID)'],'r'); d.down(a,r)
y=r['b']+85
L=d.box(365,y,610,'Reticulocitos <2 %',['La médula no produce'],'q'); R=d.box(1035,y,610,'Reticulocitos >2 %',['Destrucción o consumo'],'q'); d.fan(r,[L,R])
y=L['b']+50
h0=d.box(365,y,610,'¿Qué muestra el frotis?',k='q'); d.down(L,h0)
BX,BW=390,560; prev=h0; items=[]
for t,sub,k in (('Macrocitosis (VCM >100)','B12, folato, TSH','n'),('Leucoeritroblástico / dacriocitos','Biopsia: infiltración o fibrosis','n'),('Normal o inespecífico','Fármacos, infecciones, cobre','n')):
    prev=d.box(BX,prev['b']+30,BW,t,[sub],k); items.append(prev)
for it in items: d.arrow([(75,h0['m']),(75,it['m']),(it['l'],it['m'])])
d.e.append(f'<path d="M{h0["l"]},{h0["m"]} L75,{h0["m"]}" stroke="{BL}" stroke-width="5" fill="none"/>')
l3=items[-1]
l4=d.box(BX,l3['b']+60,BW,'Sin causa → biopsia medular',k='y'); d.down(l3,l4)
l5=d.box(365,l4['b']+60,610,'Según la médula',['Hipoplásica → aplasia medular','Displásica → SMD / neoplasia mieloide','Infiltrada → leucemia, linfoma, metástasis, fibrosis'],'g'); d.arrow([(BX,l4['b']),(BX,l5['t'])])
r1=d.box(1035,y,610,'Haptoglobina, LDH, bilirrubina indirecta, Coombs'); d.down(R,r1)
y2=r1['b']+85
h1=d.box(880,y2,290,'Hemólisis +',['AHAI, HPN, MAT (PTT, SHU)'],'g'); h2=d.box(1190,y2,290,'Hemólisis −',['¿Bazo grande?'],'q'); d.fan(r1,[h1,h2])
y3=max(h1['b'],h2['b'])+85
s1=d.box(880,y3,290,'Sí',['Hiperesplenismo: ecografía'],'g'); s2=d.box(1190,y3,290,'No',['VIH, VHB, VHC, parvovirus, TBC; ANA, anti-DNA'],'g'); d.fan(h2,[s1,s2])
d.save('citopenias-2-pancitopenia','Chew & Kamangar 2024 [87] · Gnanaraj 2018 [88]')

# 3 trombocitopenia
d=D('Trombocitopenia','Plaquetas <150 ×10⁹/L (clínicamente relevante: <100)')
a=d.box(520,190,700,'Paso 1: repetir en tubo con citrato',['¿Es real?'],'m')
p=d.box(1150,190,400,'Se normaliza',['Pseudotrombocitopenia por EDTA: fin del estudio'],'g'); d.arrow([(a['r'],a['m']),(p['l'],a['m'])])
b=d.box(520,a['b']+90,700,'Paso 2: frotis',k='m'); d.down(a,b); d.label(520,a['b']+55,'sigue baja')
y=b['b']+90
c=[d.box(195,y,310,'Esquistocitos',['MAT: PTT, SHU, CID. Urgente'],'r'),d.box(530,y,310,'Blastos',['Leucemia aguda. Urgente'],'r'),d.box(865,y,310,'Plaquetas gigantes',['Hereditaria: Bernard-Soulier, MYH9'],'y'),d.box(1200,y,310,'Sin hallazgos',['Seguir al paso 3'],'g')]
d.fan(b,c,b['b']+45)
y=max(x['b'] for x in c)+75
e=d.box(700,y,700,'Paso 3: ¿aislada o con otras citopenias?',k='m'); d.arrow([(1200,c[3]['b']),(1200,y-35),(700,y-35),(700,y)])
y=e['b']+85
i=d.box(425,y,750,'Aislada: buscar causa',['Fármacos; heparina → score 4Ts','Infecciones: VIH, VHC, H. pylori','Hígado y bazo','Embarazo: gestacional, preeclampsia, HELLP'],'q')
j=d.box(1090,y,480,'Con otras citopenias',['Ir al esquema de pancitopenia'],'n'); d.fan(e,[i,j])
k=d.box(425,i['b']+55,750,'Todo descartado → PTI',['Es un diagnóstico de exclusión'],'g'); d.down(i,k)
d.save('citopenias-3-trombocitopenia','Swain & Bird, Platelets 2020 [89]')

# 4 neutropenia
d=D('Neutropenia','RAN <1,5 ×10⁹/L (Duffy-null: <1,0) · crónica si dura >3 meses')
a=d.box(520,190,700,'¿Fiebre y RAN <0,5?',['≥38,3 °C una vez, o ≥38,0 °C por 1 h'],'m')
em=d.box(1150,190,420,'Sí: EMERGENCIA',['Hemocultivos y antibiótico empírico en <1 h (cefepime o piperacilina-tazobactam)'],'r'); d.arrow([(a['r'],a['m']),(em['l'],a['m'])])
y=max(a['b'],em['b'])+80
b=d.box(520,y,700,'Confirmar: repetir en 2–4 semanas',k='q'); d.down(a,b); d.label(520,a['b']+45,'no')
c=d.box(520,b['b']+55,700,'¿Duffy-null, asintomático y RAN estable 1,0–1,5?',k='q'); d.down(b,c)
g=d.box(1150,c['t'],420,'Sí: es benigna',['Sin estudio exhaustivo ni derivación'],'g'); d.arrow([(c['r'],c['m']),(g['l'],c['m'])])
e=d.box(700,max(c['b'],g['b'])+80,1300,'Estudio inicial',['Historia de fármacos y frotis · VIH, VHB, VHC','B12, folato y cobre (si hay otras citopenias)','ANA y factor reumatoide · inmunoglobulinas'],'n'); d.arrow([(520,c['b']),(520,e['t'])]); d.label(520,c['b']+45,'no')
y=e['b']+85
f=[d.box(255,y,400,'Fármacos',['Metamizol, clozapina, antitiroideos, quimioterapia, metotrexato, TMP-SMX'],'y'),d.box(700,y,400,'Otras adquiridas',['Infecciones, autoinmune, déficits, leucemia LGL (bazo + artritis reumatoide)'],'y'),d.box(1145,y,400,'Congénitas',['ELANE, HAX1, cíclica (21 días), Shwachman-Diamond'],'y')]
d.fan(e,f)
y=max(x['b'] for x in f)+45
for cx,t,v,k in ((212,'Leve','1,0–1,5','g'),(537,'Moderada','0,5–1,0','y'),(862,'Severa','<0,5','r'),(1187,'Muy severa','<0,2','r')): d.box(cx,y,300,t,[v+' ×10⁹/L'],k)
d.save('citopenias-4-neutropenia','EHA/EuNet-INNOCHRON 2023 [90] · Kim 2025 [92]')

# 5 eosinofilia
d=D('Hipereosinofilia','Eosinófilos >1,5 ×10⁹/L (eosinofilia: >0,5)')
a=d.box(520,190,720,'¿Hay daño de órgano?',['Troponina, BNP, ecocardiograma; pulmón, piel, digestivo, neurológico'],'m')
u=d.box(1150,190,420,'Sí: urgente',['Prednisona 1 mg/kg/día mientras se estudia'],'r'); d.arrow([(a['r'],a['m']),(u['l'],a['m'])])
b=d.box(700,max(a['b'],u['b'])+60,1300,'Descartar causas secundarias',['Parásitos (Strongyloides) · fármacos (DRESS) · atopia','Vasculitis (GEPA) · tumor sólido · linfoma T o de Hodgkin'],'q'); d.arrow([(520,a['b']),(520,b['t'])])
c=d.box(700,b['b']+55,1300,'Sin causa: estudiar clonalidad',['FIP1L1-PDGFRA · triptasa y B12 · citometría (CD3⁻CD4⁺) · TCR por PCR','Descartar también PDGFRB, FGFR1, JAK2, FLT3 y ETV6::ABL1'],'q'); d.down(b,c)
y=c['b']+85
f=[d.box(255,y,400,'PDGFRA positivo',['Forma mieloproliferativa: imatinib 100 mg/día (respuesta >95 %)'],'g'),d.box(700,y,400,'T aberrante',['Forma linfocítica: corticoides'],'g'),d.box(1145,y,400,'Todo negativo',['SHE idiopático: corticoides ± mepolizumab'],'y')]
d.fan(c,f)
d.save('citopenias-5-eosinofilia','Klion 2022 [93] · Shomali & Gotlib 2022 [94] · Valent 2023 [95] · OMS 2022 [59]')

# 6 eritrocitosis
d=D('Eritrocitosis','Hb >16,5 (hombre) o >16,0 (mujer) · Hto >49 % o >48 %')
a=d.box(700,190,720,'Confirmar: repetir en 2–4 semanas',k='q')
b=d.box(700,a['b']+55,900,'¿Es relativa?',['Deshidratación, diuréticos, tabaco (Gaisböck)'],'q'); d.down(a,b)
c=d.box(700,b['b']+55,720,'JAK2 V617F + EPO sérica',k='m'); d.down(b,c)
y=c['b']+95
f=[d.box(195,y,310,'JAK2 +',['Evaluar policitemia vera (EPO suele estar baja)'],'r'),d.box(530,y,310,'JAK2 − y EPO baja',['JAK2 exón 12; si es negativo, EPOR (familiar)'],'y'),d.box(865,y,310,'JAK2 − y EPO normal',['Caso a caso; médula si sospecha neoplasia'],'y'),d.box(1200,y,310,'JAK2 − y EPO alta',['Eritrocitosis secundaria'],'g')]
d.fan(c,f,c['b']+45)
y=max(x['b'] for x in f)+65
p=d.box(365,y,640,'Policitemia vera (OMS 2022)',['Mayores: Hb/Hto · médula con panmielosis · JAK2','Menor: EPO subnormal','Diagnóstico: 3 mayores, o los 2 primeros + el menor'],'r'); d.arrow([(195,f[0]['b']),(195,p['t'])])
s=d.box(1035,y,640,'Causas secundarias',['Hipoxia: EPOC, SAHOS, altura, cardiopatía','Testosterona, EPO, anabólicos','Tumor productor de EPO: riñón, hígado, cerebelo'],'g'); d.arrow([(1200,f[3]['b']),(1200,s['t'])])
d.box(700,max(p['b'],s['b'])+40,1300,'PV confirmada: Hto <45 %',['Flebotomía + AAS 100 mg/día. Ojo: la ferropenia puede enmascararla (microcitosis + trombocitosis)'],'n')
d.save('citopenias-6-eritrocitosis','OMS 2022 [59] · Alberta PV 2025 [96]')

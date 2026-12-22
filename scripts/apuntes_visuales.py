import subprocess, math
from html import escape
from PIL import ImageFont
def fc(q): return subprocess.run(['fc-match','-f','%{file}',q],capture_output=True,text=True).stdout
SERIF='Source Serif 4'
if 'SourceSerif' not in fc(SERIF+':bold'): SERIF='DejaVu Serif'
SANS='Inter'
FS=ImageFont.truetype(fc(SANS+':style=Regular'),32)
INK='#1f2b36';MUT='#4a5560';RED='#873a3a';LINE='#c4c8cc';BLUE='#3b6275'
RC='#c96f63';RD='#8f4038';RL='#e3a093';CR='#f3e3b0';CRD='#c9ab62';PU='#b7a5cf';PUD='#5e4478'
W=1320
def T(x,y,s,size,color=INK,fam=SANS,weight=400,anchor='start'):
    return f'<text x="{x}" y="{y}" font-family="{fam}" font-size="{size}" font-weight="{weight}" fill="{color}" text-anchor="{anchor}">{escape(s)}</text>'
def rbc(x,y,r,rot=0,fill=RC,pale=.28,sq=.68):
    return (f'<g transform="translate({x},{y}) rotate({rot})"><ellipse rx="{r}" ry="{r*sq}" fill="{fill}" stroke="{RD}" stroke-width="3.5"/>'
            f'<ellipse rx="{r*pale*1.6}" ry="{r*pale}" fill="{RL}" stroke="{RD}" stroke-width="1.5" opacity=".9"/></g>')
def drop(x,y,s,fill): return f'<path transform="translate({x},{y}) scale({s})" d="M0,-40 C14,-18 28,-2 28,14 A28,28 0 1 1 -28,14 C-28,-2 -14,-18 0,-40Z" fill="{fill}" stroke="{RD}" stroke-width="3"/>'
def circ(x,y,r,f,s,w=3): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{s}" stroke-width="{w}"/>'
def path(d,f='none',s=INK,w=4): return f'<path d="{d}" fill="{f}" stroke="{s}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def box(x,y,w,h,f,s,r=14,sw=3.5): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="{s}" stroke-width="{sw}"/>'
# icons centred at 0,0, about 260x220
def i_small():
    return rbc(-55,-35,58,-18,'#dd9a90',.45)+rbc(55,-12,52,22,'#dd9a90',.45)+rbc(-12,55,55,8,'#dd9a90',.45)
def i_tube(label):
    return (path('M-38,-100 L-38,65 A38,38 0 0 0 38,65 L38,-100','#eef3f5',BLUE,5)+path('M-35,-5 L-35,65 A35,35 0 0 0 35,65 L35,-5 Z',RC,RD,3)
            +box(-52,-112,104,22,'#8a6fa8',PUD,8)+box(-58,8,116,42,'#fff',BLUE,6,3)+T(0,37,label,24,INK,SANS,700,'middle'))
def i_pillbag():
    s=box(20,-100,90,130,'#f6ecd2',CRD,18)+T(65,-30,'Fe',34,RD,SERIF,700,'middle')+path('M65,30 C65,80 40,70 30,105',s=CRD,w=5)+path('M45,-112 L85,-112 M65,-112 L65,-100',s=BLUE)
    s+='<g transform="translate(-60,20) rotate(-35)">'+box(-65,-27,130,54,'#fff',RD,27)+f'<path d="M0,-27 L38,-27 A27,27 0 0 1 38,27 L0,27Z" fill="{RC}" stroke="{RD}" stroke-width="3.5"/></g>'
    return s+circ(-75,-60,24,RL,RD)
def neutro(x,y):
    s=circ(x,y,70,'#f4e6ea','#b98b9c')
    pts=[(-34,-18),(-8,-38),(24,-26),(36,8),(10,32),(-24,24)]
    s+=path('M'+' L'.join(f'{x+a},{y+b}' for a,b in pts),s=PUD,w=6)
    return s+''.join(circ(x+a,y+b,15,PUD,PUD,1) for a,b in pts)
def i_megalo(): return neutro(-45,-30)+rbc(65,35,66,-25,RC,.22,.8)+rbc(-50,75,45,15,RC,.22,.8)
def i_nerve():
    s=circ(-75,-50,36,PU,PUD)+circ(-75,-50,13,PUD,PUD)
    for d in ['M-95,-80 L-112,-102','M-108,-42 L-130,-35','M-60,-83 L-52,-106']: s+=path(d,s=PUD,w=6)
    s+=path('M-48,-26 L90,80',s=PUD,w=8)
    for k in range(4):
        t=k/4+.12; cx=-48+138*t; cy=-26+106*t
        s+=f'<ellipse cx="{cx}" cy="{cy}" rx="21" ry="13" transform="rotate(37.5 {cx} {cy})" fill="{CR}" stroke="{CRD}" stroke-width="3"/>'
    return s+path('M90,80 L112,72 M90,80 L96,104',s=PUD,w=6)+path('M45,-75 L20,-25 L48,-28 L28,15','none',RD,7)
def i_syringe():
    s='<g transform="rotate(-38)">'+box(-80,-30,140,60,'#eef3f5',BLUE,8,5)+box(-20,-24,74,48,'#d8707f',RD,4,2)
    s+=path('M60,0 L125,0',s=INK,w=4)+path('M-80,0 L-112,0 M-112,-28 L-112,28',s=BLUE,w=8)+path('M-55,-30 L-55,-12 M-30,-30 L-30,-12 M-5,-30 L-5,-12',s=BLUE,w=3)+'</g>'
    return s+circ(-60,70,34,CR,CRD)+T(-60,81,'B12',28,INK,SANS,700,'middle')
def i_liver():
    return (path('M-105,-45 C-60,-100 70,-95 112,-55 C105,-5 50,0 15,12 C-20,28 -50,65 -88,48 C-115,30 -118,-15 -105,-45Z','#b5655a',RD,5)
            +path('M20,-78 C10,-45 18,-15 15,10',s=RD,w=3)+''.join(circ(x,y,15,CR,CRD) for x,y in [(55,45),(20,78),(75,90)])
            +T(46,88,'',1)+path('M105,105 L105,48 M88,68 L105,47 L122,68',s=RD,w=7))
def i_macro():
    s=path('M-90,-30 C-110,-95 -30,-105 0,-80 C55,-110 120,-60 98,-5 C135,45 75,105 30,80 C-10,115 -95,85 -82,35 C-125,25 -120,-20 -90,-30Z','#ecd9e4','#9a6a86',5)
    s+=path('M-40,-35 C5,-60 55,-35 30,-5 C5,15 -55,10 -40,-35Z',PU,PUD,4)
    return s+''.join(circ(x,y,16,CR,CRD) for x,y in [(-45,35),(-8,52),(35,42),(55,5)])+T(0,-17,'Fe',26,PUD,SERIF,700,'middle')
def i_target():
    return circ(0,0,100,'#eef3f5',BLUE,5)+circ(0,0,66,'#fff',BLUE,5)+circ(0,0,32,RC,RD,4)+path('M0,0 L85,-85 M62,-88 L85,-85 L88,-62',s=INK,w=6)
def i_lysis():
    s=rbc(-60,-30,62,-15)
    s+=path('M15,-25 C45,-75 100,-50 92,-15 L70,-5 L98,12 C95,60 35,70 15,35 L40,18 L10,5 L38,-8 Z',RC,RD,4)
    return s+''.join(circ(x,y,r,RL,RD,2) for x,y,r in [(112,-48,11),(120,25,8),(96,62,13),(55,78,7)])+rbc(-55,62,40,20)
def i_coombs():
    s=circ(0,0,58,RC,RD,4)+circ(0,0,24,RL,RD,2)
    for a in (20,140,260):
        s+=f'<g transform="rotate({a})">'+path('M0,-60 L0,-86 M0,-86 L-20,-112 M0,-86 L20,-112',s=BLUE,w=9)+'</g>'
    return s
def wrap(s,maxw,size):
    out=[];cur=''
    for w in s.split():
        t=(cur+' '+w).strip()
        if FS.getlength(t)*size/32>maxw and cur: out.append(cur);cur=w
        else: cur=t
    return out+[cur]
def note(name,title,sub,rows,big,bigt,bigs,foot):
    BX=390;BW=W-BX-55;s='';y=200
    for i,(icon,head,bul) in enumerate(rows):
        lines=[]
        for b in bul:
            for j,l in enumerate(wrap(b,BW-30,29)): lines.append((j==0,l))
        h=max(75+len(lines)*42+len(bul)*6,265)
        s+=f'<g transform="translate(195,{y+h/2-8})">{icon}</g>'
        yy=y+52; s+=T(BX,yy,head,42,RED,SERIF,700); yy+=52
        for first,l in lines:
            if first: s+=circ(BX+7,yy-10,5,RED,RED,1); yy_=yy
            s+=T(BX+28,yy,l,29); yy+=42
        y+=h
        if i<len(rows)-1:
            s+=path(f'M195,{y-20} L195,{y+22} M183,{y+8} L195,{y+24} L207,{y+8}',s=BLUE,w=6)
            s+=path(f'M{BX},{y+4} L{W-55},{y+4}',s=LINE,w=2); y+=22
    y+=20; s+=path(f'M45,{y} L{W-45},{y}',s=RED,w=4)
    bs=68
    while ImageFont.truetype(fc(SERIF+':bold'),bs).getlength(big)>360: bs-=4
    s+=T(50,y+95,big,bs,RED,SERIF,700)
    tl=wrap(bigt,W-440-50,31); sl=wrap(bigs,W-440-50,28); yy=y+55
    for l in tl: s+=T(440,yy,l,31,INK,SANS,700); yy+=40
    for l in sl: s+=T(440,yy,l,28,MUT); yy+=38
    y=max(yy,y+130)+5; s+=path(f'M45,{y} L{W-45},{y}',s=LINE,w=2); y+=12
    for f in foot:
        for l in wrap(f,W-100,23): y+=33; s+=T(50,y,l,23,MUT)
    H=y+35
    svg=(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="#fff"/>'
         +T(45,92,title,60 if len(title)<36 else 52,INK,SERIF,700)+T(48,148,sub,32,MUT)+path(f'M45,180 L{W-45},180',s=LINE,w=2)+s+'</svg>')
    open(f'out/{name}.svg','w').write(svg)
    subprocess.run(['rsvg-convert',f'out/{name}.svg','-o',f'out/{name}.png'],check=True)

note('anemia-ferropenica','Anemia ferropénica','Déficit de hierro: diagnóstico, causa y tratamiento',[
 (i_tube('Ferritina'),'Confirmar con ferritina',['≤30 ng/mL en adultos; ≤50 si hay síntomas o factores de riesgo','Con inflamación: agregar TSAT (ferropenia si TSAT <20 % o ferritina <100)']),
 (i_small(),'Buscar siempre la causa',['Hombres y posmenopáusicas: gastroscopia + colonoscopia; descartar celiaquía','No retrasar el hierro mientras se estudia (salvo colonoscopia inminente)']),
 (i_pillbag(),'Reponer el hierro',['Oral de inicio: 50–100 mg de hierro elemental al día o día por medio, en ayunas','IV: malabsorción, inflamación, sangrado activo, intolerancia, falla o urgencia','Carboximaltosa: vigilar fosfato'])],
 '+10 g/L','Alza de Hb a las 2 semanas','Sugiere fuertemente déficit absoluto. Seguir ~3 meses tras normalizar la Hb.',
 ['Powers et al. ASH, Blood Adv 2026 (PMID 42747316) • Snook et al. BSG, Gut 2021 • PHOSPHARE-IBD, Gut 2023 (PMID 36343979)','Verificado con texto completo.'])

note('anemia-megaloblastica','Anemia megaloblástica','Déficit de vitamina B12 y folato',[
 (i_megalo(),'Macrocitosis y frotis',['Síntesis de ADN alterada: eritropoyesis ineficaz','VCM >100 fL, ovalocitos y neutrófilos hipersegmentados','LDH y bilirrubina indirecta altas; puede haber pancitopenia']),
 (i_nerve(),'Pedir B12 y folato juntos',['B12 <180 ng/L: déficit. 180–350: zona gris, pedir ácido metilmalónico','Folato <3 ng/mL: déficit','El daño neurológico por B12 puede ocurrir sin anemia y ser irreversible']),
 (i_syringe(),'Tratar sin demora',['Tomar las muestras antes de iniciar','Con clínica neurológica: hidroxocobalamina 1000 µg IM en días alternos hasta que no haya más mejoría; luego cada 2 meses','Folato: 5 mg/día, 4 meses. Nunca solo sin descartar déficit de B12'])],
 'Día 5–7','Crisis reticulocitaria: confirma la respuesta','La Hb sube en 2–4 semanas. Vigilar el potasio las primeras 48 h si la anemia es grave.',
 ['NICE NG239 (2024) • BSH, Devalia et al. 2014 • Consenso Delphi B12, Obeid et al. 2024','Fuentes revisadas solo por resumen [V-RS].'])

note('anemia-inflamacion','Anemia de la inflamación','Anemia de enfermedad crónica',[
 (i_liver(),'La hepcidina sube',['La inflamación (IL-6) induce hepcidina en el hígado','La hepcidina degrada la ferroportina: el hierro no sale de enterocitos ni macrófagos']),
 (i_macro(),'Hierro secuestrado',['Leve a moderada, casi siempre normocítica','Hierro sérico bajo, TIBC baja o normal, ferritina normal o alta','Descartar ferropenia asociada: ferritina + TSAT (sTfR si hay duda)']),
 (i_target(),'Tratar la causa',['La anemia mejora al controlar la inflamación','Con ferropenia asociada: preferir hierro IV','Agentes estimulantes de eritropoyesis en ERC o quimioterapia: Hb objetivo 10–11,5 g/dL'])],
 'TSAT <20 %','o ferritina <100 ng/mL: pensar en ferropenia','Umbrales ASH 2026 para adultos con anemia de la inflamación (certeza muy baja).',
 ['Nemeth & Ganz 2014 • Weiss et al. Blood 2019 (resumen [V-RS])','Powers et al. ASH, Blood Adv 2026 (PMID 42747316; texto completo).'])

note('anemias-hemoliticas','Anemias hemolíticas','Reconocer la hemólisis y encontrar la causa',[
 (i_lysis(),'¿Hay hemólisis?',['Reticulocitos altos','LDH y bilirrubina indirecta altas; haptoglobina baja','Mirar el frotis: esferocitos, esquistocitos, células mordidas']),
 (i_coombs(),'Coombs directo (DAT)',['IgG ± C3d: autoinmune caliente. Solo C3d: fría','Negativo: pensar en HPN (citometría FLAER), esferocitosis (EMA), G6PD, hemoglobinopatía o MAT']),
 (i_pillbag().replace('>Fe<','>Ac<'),'Tratar según la causa',['AHAI caliente: prednis(ol)ona; agregar rituximab si es grave o no responde','Crioaglutininas: rituximab ± bendamustina o sutimlimab; corticoides no sirven','HPN: inhibidor del complemento, con vacuna antimeningocócica previa'])],
 '~70 %','de las AHAI son por anticuerpos calientes','Predniso(lo)na: respuesta de 80–90 %, pero cerca de la mitad recae al reducirla.',
 ['Jäger et al. 2020 • Barcellini & Fattizzo, Blood 2021 • Berentsen et al. 2023 • BSH 2017','Fuentes revisadas solo por resumen [V-RS].'])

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
s+=T(50,100,'Hemocromatosis y sobrecarga de hierro',60,INK,800)+T(52,152,'Falta hepcidina → se absorbe hierro sin freno → se deposita en los órganos',30,RUST,600)
# 1 cuerpo
s+=banner(240,1,'Dónde se deposita')
cx=700; top=300
body=(f'M{cx-45},{top+128} C{cx-150},{top+135} {cx-185},{top+170} {cx-195},{top+260} L{cx-230},{top+500} C{cx-232},{top+540} {cx-190},{top+545} {cx-180},{top+505} L{cx-128},{top+290} L{cx-112},{top+470} '
      f'L{cx-130},{top+590} L{cx-105},{top+840} C{cx-100},{top+875} {cx-42},{top+875} {cx-40},{top+840} L{cx},{top+620} L{cx+40},{top+840} C{cx+42},{top+875} {cx+100},{top+875} {cx+105},{top+840} L{cx+130},{top+590} L{cx+112},{top+470} '
      f'L{cx+128},{top+290} L{cx+180},{top+505} C{cx+190},{top+545} {cx+232},{top+540} {cx+230},{top+500} L{cx+195},{top+260} C{cx+185},{top+170} {cx+150},{top+135} {cx+45},{top+128} Z')
s+=C(cx,top+65,66,SKIN,SK,5)+P(body,SKIN,SK,5)
s+=C(cx,top+55,17,RD)
s+=P(f'M{cx+18},{top+235} C{cx-30},{top+195} {cx-35},{top+270} {cx+22},{top+312} C{cx+85},{top+270} {cx+70},{top+195} {cx+18},{top+235}Z','#d9605a',RD,4)
s+=P(f'M{cx-95},{top+338} C{cx-55},{top+305} {cx+40},{top+315} {cx+62},{top+340} C{cx+35},{top+372} {cx-5},{top+372} {cx-30},{top+385} C{cx-70},{top+420} {cx-105},{top+390} {cx-95},{top+338}Z','#a9503f',RD,4)
s+=P(f'M{cx-10},{top+420} C{cx+30},{top+395} {cx+80},{top+390} {cx+95},{top+405} C{cx+70},{top+430} {cx+30},{top+445} {cx-10},{top+420}Z','#eac16a','#a8791f',4)
s+=C(cx-22,top+530,18,'#c58ab0','#7c4a70',4)+C(cx+22,top+530,18,'#c58ab0','#7c4a70',4)
for dx in (-210,210): s+=C(cx+dx,top+492,20,AM,'#8a5a10',4)
def call(px,py,x,y,title,txt,color):
    o=P(f'M{px},{py} L{x+(390 if x<cx else 0)},{y+20}',st=color,w=3)+C(px,py,7,color)
    lines=wrap(txt,350,25); o+=R(x,y-30,390,62+len(lines)*33,'#fff',color,3)+T(x+20,y+10,title,31,color,800)
    for i,l in enumerate(lines): o+=T(x+20,y+48+i*33,l,25)
    return o
s+=call(cx-17,top+55,50,340,'Hipófisis','Hipogonadismo, hipopituitarismo','#6b4a8a')
s+=call(cx+55,top+250,960,370,'Corazón','Miocardiopatía y arritmias','#b23b3b')
s+=call(cx-70,top+360,50,560,'Hígado (el principal)','Fibrosis, cirrosis, hepatocarcinoma',RD)
s+=call(cx+80,top+408,960,590,'Páncreas','Diabetes','#8a6414')
s+=call(cx-210,top+492,50,790,'Articulaciones','2.ª y 3.ª metacarpofalángicas',TE)
s+=call(cx+22,top+530,960,810,'Gónadas','Hipogonadismo','#7c4a70')
# 2 diagnostico
y=1270; s+=banner(y,2,'Ferritina alta: mirar primero la TSAT')
y+=40
s+=R(50,y,620,250,'#eef3f8','#2f6690',3)+T(80,y+50,'TSAT normal',34,'#2f6690',800)
for i,l in enumerate(wrap('Probablemente NO es hemocromatosis: inflamación, hígado graso, alcohol o síndrome metabólico',560,28)): s+=T(80,y+100+i*40,l,28)
s+=R(730,y,620,250,'#fdeee6',RUST,3)+T(760,y+50,'TSAT alta',34,RUST,800)
for i,l in enumerate(['>45 % mujer · >50 % hombre','Pedir genotipo HFE (C282Y)','C282Y homocigoto + ferritina >200 (mujer)','o >300 µg/L (hombre, posmenop.) = HH']): s+=T(760,y+100+i*40,l,27)
s+=T(700,y+290,'Otro genotipo: demostrar el hierro hepático (RM o biopsia). Estudiar a familiares adultos.',27,MU,400,'middle')
# 3 tratamiento
y=1665; s+=banner(y,3,'Sangrar el hierro: flebotomía')
s+=T(50,y+60,'400–500 mL cada 1–2 semanas. Suspender si Hb <11 g/dL (espaciar si <12).',29)
by=y+150
s+=R(50,by,1300,56,'#eadfd8',r=28)+R(50,by,360,56,TE,r=28)
s+=C(410,by+28,38,'#fff',TE,9)+T(410,by+39,'50',30,TE,800,'middle')
s+=T(410,by-25,'Meta de inducción (µg/L)',26,TE,700,'middle')+T(210,by+100,'Mantención: 50–100 µg/L',28,TE,800,'middle')
s+=T(1200,by-25,'Ferritina al inicio',26,RD,700,'middle')+P(f'M1260,{by+95} L520,{by+95} M545,{by+78} L520,{by+95} L545,{by+112}',st=RD,w=5)+T(900,by+135,'ir bajando, con ferritina de control',25,MU,400,'middle')
# 4 transfusional
y=2000; s+=banner(y,4,'En el politransfundido es otra historia')
s+=R(50,y+40,1300,210,'#fbe9e9',RD,3)+T(90,y+125,'T2* <20 ms',64,RD,800)
for i,l in enumerate(['RM cardíaca: la ferritina NO predice el hierro del corazón','Tratamiento: quelantes (deferasirox, deferoxamina, deferiprona)','Deferiprona: riesgo de agranulocitosis']): s+=T(500,y+95+i*45,l,26,INK,600 if i==0 else 400)
s+=T(50,y+300,'EASL 2022 · ACG 2019 · BSH 2018 · BIOIRON 2022 · Anderson, Eur Heart J 2001 (texto completo). Metas según EASL.',24,MU)
H=y+335
open('out/sobrecarga-hierro.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}"><rect width="{W}" height="{H}" fill="{BG}"/>{s}</svg>')
subprocess.run(['rsvg-convert','out/sobrecarga-hierro.svg','-o','out/sobrecarga-hierro.png'],check=True)

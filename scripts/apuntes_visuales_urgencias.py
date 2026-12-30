from engine import *
F='Verificado: resumen o texto de las guías citadas · [PV] = pendiente de verificar · 2026-12-30'
def sec(d,y,t):
    d.o.append(T(50,y,t,34,MAR,700,'start','DejaVu Serif'))
def mk(title,sub,note):
    d=D(title,sub); d.note=note; return d

# 1 SLT
d=mk('Síndrome de lisis tumoral','Diagnóstico, riesgo y manejo','Cairo-Bishop 2004 · Howard, NEJM 2011 · BCSH 2015')
a=d.box(700,185,1300,'SLT de laboratorio: 2 o más (desde 3 días antes a 7 días después del tratamiento)',['K ≥ 6,0 mmol/L · fósforo ≥ 4,5 mg/dL · calcio ≤ 7 mg/dL · ácido úrico ≥ 8 mg/dL','(o cambio ≥ 25 % desde el basal)'],'q')
c=d.box(700,a['b']+45,1300,'SLT clínico = laboratorio + creatinina ≥ 1,5 × LSN, arritmia, convulsión o muerte súbita',[],'r'); d.down(a,c)
q=d.box(700,c['b']+60,700,'¿Ya hay SLT? Si no, estratificar riesgo',[],'m'); d.down(c,q)
y=q['b']+90
bs=[d.box(210,y,310,'Bajo',['Hidratación y monitoreo'],'g'),d.box(535,y,310,'Intermedio',['Hidratación + alopurinol'],'y'),d.box(860,y,310,'Alto',['Hidratación + rasburicasa profiláctica'],'r'),d.box(1190,y,320,'SLT establecido',['Rasburicasa + hidratación + monitoreo intensivo'],'r')]
d.fan(q,bs)
y=max(b['b'] for b in bs)+55
l=d.box(372,y,645,'Rasburicasa',['Ficha: 0,2 mg/kg/día IV','BCSH: en adultos, 3 mg única (fuera de ficha), repetir según ácido úrico','Contraindicada en déficit de G6PD','No asociar alopurinol'],'n')
r=d.box(1027,y,645,'Soporte',['Suero IV 2.500-3.000 mL/m²/día en alto riesgo; diuresis ≥ 2 mL/kg/h','No alcalinizar la orina','Calcio solo si hipocalcemia sintomática','Diálisis: K o P refractarios, oliguria, sobrecarga'],'n')
d.save('urg-1-lisis',F)

# 2 Leucostasis
d=mk('Hiperleucocitosis y leucostasis','Emergencia: citorreducir sin retrasar la quimioterapia','Giammarco 2017 · Röllig, Blood 2015 · ASFA 2023')
a=d.box(700,185,900,'Hiperleucocitosis: leucocitos > 100.000/µL',['Más riesgo en LMA que en LLA; raro en leucemias crónicas'],'q')
b=d.box(700,a['b']+60,900,'Leucostasis = hiperleucocitosis + daño de órgano',['Pulmón: disnea, hipoxemia · SNC: cefalea, confusión, hemorragia'],'r'); d.down(a,b)
y=b['b']+90
x=[d.box(250,y,420,'Citorreducción',['Inducción lo antes posible','Hidroxiurea como puente'],'g'),d.box(700,y,420,'Soporte',['Hidratación y balance','Prevenir y tratar SLT','Buscar y tratar CID'],'y'),d.box(1150,y,420,'Leucaféresis',['ASFA III (2B): rol no establecido, individualizar','Nunca retrasa la quimioterapia'],'n')]
d.fan(b,x)
d.box(700,max(i['b'] for i in x)+60,1300,'Evitar lo que aumente la viscosidad [PV]',['Transfusión de glóbulos rojos no imprescindible y diuréticos, hasta citorreducir'],'r')
d.save('urg-2-leucostasis',F)

# 3 NF
d=mk('Neutropenia febril','Antibiótico primero: idealmente antes de 1 hora','IDSA (Freifeld 2011) · ASCO/IDSA 2018')
a=d.box(700,185,1200,'Fiebre ≥ 38,3 °C (o ≥ 38,0 °C por 1 h) + RAN < 500/µL',['o RAN que se espera < 500/µL en 48 h'],'r')
b=d.box(700,a['b']+50,900,'2 sets de hemocultivos + antibiótico < 1 h',['No esperar resultados'],'m'); d.down(a,b)
q=d.box(700,b['b']+50,700,'¿Riesgo? MASCC (≥ 21 = bajo)',[],'q'); d.down(b,q)
y=q['b']+90
l=d.box(360,y,610,'Bajo riesgo + condiciones sociales',['Fluoroquinolona + amoxicilina/clavulánico (clindamicina si alergia)','No si recibía fluoroquinolona profiláctica','Observar ≥ 4 h; reevaluar si no baja la fiebre en 2-3 días'],'g')
r=d.box(1040,y,610,'Alto riesgo: hospitalizar',['Cefepime, piperacilina-tazobactam o carbapenem','Vancomicina no de rutina','Fiebre a los 4-7 días y neutropenia > 7 días: considerar antifúngico'],'y')
d.fan(q,[l,r])
d.box(700,max(l['b'],r['b'])+55,1300,'Agregar vancomicina si:',['inestabilidad hemodinámica · neumonía · infección de catéter o de piel · SAMR o enterococo resistente'],'n')
d.save('urg-3-neutropenia',F)

# 4 Hemorragia
d=mk('Hemorragia crítica','Activar temprano, controlar el foco, corregir por metas','Guía europea de trauma 2023 · PROPPR · CRASH-2 · HALT-IT · WOMAN · Baveno VII')
a=d.box(700,185,1100,'Activar protocolo de hemorragia masiva y controlar el foco',['Razón inicial GR:plasma:plaquetas ≤ 2:1:1'],'m')
b=d.box(700,a['b']+50,1300,'Metas en trauma',['Hb 7-9 g/dL · fibrinógeno: reponer si ≤ 1,5 g/L (3-4 g) · plaquetas > 50.000/µL (> 100.000 si TEC)','Calcio iónico 1,1-1,3 mmol/L · evitar hipotermia y exceso de cristaloides'],'q'); d.down(a,b)
sec(d,b['b']+65,'Ácido tranexámico: depende del escenario')
y=b['b']+90
x=[d.box(260,y,430,'Trauma: sí',['1 g en 10 min + 1 g en 8 h','antes de 3 horas'],'g'),d.box(700,y,430,'Posparto: sí',['1 g lo antes posible; repetir a los 30 min si sigue'],'g'),d.box(1140,y,430,'Digestiva: no',['Sin beneficio y más trombosis venosa'],'r')]
y=max(i['b'] for i in x)+65; sec(d,y,'Anticoagulado con sangrado vital')
z=[d.box(260,y+25,430,'Antivitamina K',['CCP 25-50 U/kg + vitamina K 5-10 mg IV'],'n'),d.box(700,y+25,430,'Anti-Xa',['CCP 25-50 U/kg','Andexanet: retirado en EE. UU.'],'n'),d.box(1140,y+25,430,'Dabigatrán',['Idarucizumab 5 g IV'],'n')]
d.box(700,max(i['b'] for i in z)+55,1300,'Várices (Baveno VII): es distinto',['Hb 7-8 g/dL · bajar la presión portal · no plasma ni tranexámico · plaquetas y fibrinógeno solo caso a caso'],'y')
d.save('urg-4-hemorragia',F)

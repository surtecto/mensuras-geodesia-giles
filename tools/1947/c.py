from leer import *; import math; P,p=nuevo()
RE='Agrim. Manuel I. Reyna'
def dg(d,m=0,s=0): return math.radians(d+m/60+s/3600)
def pxs(Z): return ','.join(f'{k} {x:.3f} {-y:.3f}' for k,(x,y) in Z.items())
# 22
Z={}
def di(a,L,drop,b): Z[b]=(Z[a][0]+L*math.cos(math.radians(drop)),Z[a][1]-L*math.sin(math.radians(drop)))
def ba(a,L,b,dx=0): Z[b]=(Z[a][0]+L*math.sin(math.radians(dx)),Z[a][1]-L*math.cos(math.radians(dx)))
Z['k']=(0,0); di('k',76.85,4.858,'l'); ba('k',40.5,'n'); ba('l',41.77,'m'); ba('l',-40.7,'C'); di('C',14.05,4.715,'a'); di('C',28.05,4.715,'D'); ba('D',42.55,'E'); di('E',33,4.83,'F'); ba('F',-42.55,'G'); di('G',11,4.9,'H'); ba('H',42.55,'I'); di('I',24,4.8,'h')
e=1.12; ba('h',40.61,'i',e); ba('a',82.3,'j'); ba('n',14,'o'); di('o',77.01,5.865,'p'); ba('o',81.78,'r'); ba('p',80.47,'q'); ba('r',14,'a1'); di('a1',77.05,4.787,'b1'); ba('a1',61.02,'d1'); ba('b1',75.45,'c1')
ba('j',14,'s'); di('s',81.9,5.77,'t'); ba('s',80.26,'v'); ba('t',78.65,'u',e); ba('v',14,'e1'); di('e1',81.94,4.767,'f1'); ba('e1',77.85,'i1'); ba('f1',87.25,'g1',e)
di('i1',48.2,14.6,'h1')
ba('t',10,'t1',e); ba('t',30,'t2',e); di('t1',-21.46,-1.1,'w1'); di('t2',-23.7,-1.1,'w2')
Z['X']=(-19.6,-148.0); di('X',-76.65,4.83,'W'); ba('W',42.4,'z'); ba('X',57.38,'y')
Z['A']=(-1.8,.15); Z['M']=(-1.6,-210.9); di('h',1.4,4.8,'J'); di('g1',1.6,5,'K')
Q=[];OC=[]
BL={'A':('155','k l m* n*',3142.20),'B':('156','a* D E F G H I h i* j*',4325.23),'C':('194','o* p* q* r*',6201.03),'D':('193/195','s* t* t1 w1 w2 t2 u* v*',6005.72),'E':('172a','W* X* y z',3803.64),'F':('173a','a1* b1* c1 d1',5228.22),'G':('174a','e1* f1* g1* h1 i1',6867.07)}
partes=[]
for b,(mz,s,su) in BL.items():
    v=s.split(); o=[]
    for i,c in enumerate(v):
        if c[-1]!='*': o.append(c); continue
        c=c[:-1]; pr=v[i-1].strip('*'); ne=v[(i+1)%len(v)].strip('*')
        for t,q in ((pr,c+'x'),(ne,c+'y')):
            d=math.dist(Z[c],Z[t]); Z[q]=tuple(Z[c][j]+(Z[t][j]-Z[c][j])*3/d for j in(0,1)); 
        o+= [c+'x',c+'y']; OC.append(f'ochava|Ochava|{c}x {c} {c}y|4.48')
    partes.append(f"lote|Manzana {b}"+f" (Mz. {mz})|{' '.join(o)}|{su}")
partes[3]=partes[3].replace('193/195','195')
partes+=['afectada|Reserva municipal (Mz. D, lotes 8 y 9)|t1 t2 w2 w1|450.95','afectada|Prolongación de la calle F. S. Espil|C a j s v e1 i1 c1 b1 q p m l|3743.6','afectada|Calle N.º 1|n m p o|1078','afectada|Calle N.º 1|j i t s|1146','afectada|Calle N.º 2|r q b1 a1|1078','afectada|Calle N.º 2|v u f1 e1|1146','afectada|Ensanche de la calle Rivadavia|A k n o r a1 d1 M|357.66','afectada|Ensanche de la calle Maipú|h J K g1 f1 u t i|512.8']+OC
p(22,pxs(Z),'k-l 76.85,k-n 40.5,l-m 41.77,n-m 76.99,l-C 40.7,D-E 42.55,E-F 33,F-G 42.55,G-H 11,H-I 42.55,I-h 24,h-i 40.61,j-i 81.83,a-j 82.3,o-p 77.01,p-q 80.47,o-r 81.78,r-q 77.02,s-t 81.9,s-v 80.26,t-u 78.65,v-u 81.85,a1-b1 77.05,a1-d1 61.02,b1-c1 75.45,d1-c1 79.46,e1-f1 81.94,e1-i1 77.85,f1-g1 87.25,h1-g1 35.6,i1-h1 48.2,W-X 76.65,W-z 42.4,X-y 57.38,z-y 79.34','',
'|'.join([]) + ';'.join(['perimetro||A k l C a D E F G H I h J K g1 h1 i1 c1 d1 M|41600']+partes),rot=0,wh=None,
t='Francisco José Culligan',f='26 abr. 1947',y=1947,pr='Agrim. Adolfo Hartkopf',o='Mensura y subdivisión: 7 manzanas, 108 lotes, calles y reserva municipal',l='Entre Rawson, Maipú, 25 de Mayo y Rivadavia, y una manzana sobre San Martín',sup=45481.21,pd=[465],nm='Circ. I Secc. B Mz. 155, 156, 172a, 173a, 174a, 194 y 195',tipo='División',obs='Se dibujaron las manzanas, las calles, las ochavas y la reserva municipal. Los 108 lotes se ven en el plano y en las parcelas de 2024.')
# 23
p(23,'A 500 1230,B 1228 1231,M 1214 1054,N 486 1052,L 935 1053,D 431 512,C 1168 506,c 1171 564,q 1110 506,G 793 508,H 953 508,E 466 885,F 816 884,K 923 884,J 975 884,P 1197 882,O 1190 798,I 971 800',
'A-B 41,A-N 10.01,N-E 9.34,E-D 21.35,D-G 20.35,G-H 8.9,H-q 9.1,q-C 3,C-c 3,F-G 21.192,J-H 21.185,I-H 16.515,J-I 4.67,I-O 12.4,c-O 13.53,P-O 4.67,M-P 9.8,B-M 10,E-F 19.76,F-J 8.9,F-K 5.75,K-J 3.15,J-P 12.484,L-K 9.621,L-M 15.634,N-L 25.461','N-A-B 95 38 40,A-B-M 84 53 50,E-D-G 84 57 30,H-C-O 94 30',
'perimetro||A B M P O c q H G D E N|1668.77;lote|1 (5b)|A B M N|408.83;lote|2 (5a)|L M P O I J K|209.24;lote|3 (4b)|H I O c q|197.42;lote|4 (4a)|F G H I J K|188.24;lote|5 (3a)|N L K F G D E|665.04;ochava|Ochava|c C q|4.49',rot=-5,col='A-N-E-D,B-M-P-O-c-C,D-G-H-q-C,E-F-K-J-P,N-L-M,H-I-J',wh=(2000,1646),
t='Modesto, Catalina y Paulina Lacanette',f='17 abr. 1947',y=1947,pr=CA,o='División en 5 lotes',l='Esquina de Manuel Quintana y Maipú',sup=1673.26,pd=[2588,2590],nm='Circ. I Secc. B Mz. 152 Parc. 3a, 4a, 4b, 5a y 5b',tipo='División',obs='El excedente de 0,61 m sobre el lado oeste (11,77 m²) se dibujó dentro de los lotes 1 y 5.')
p(24,'D 377 579,E 696 583,H 1040 587,q 1383 590,C 1464 591,c 1471 670,A 426 1088,F 746 1088,G 1071 1091,B 1510 1093,v1 371 516,v2 1525 528,v3 1579 1094','D-E 12,E-H 14.1,H-q 11.6,q-C 3,C-c 3,A-D 19.05,F-E 19.05,G-H 18.954,B-c 16.05,A-F 12,F-G 12.25,G-B 16.45,A-B 40.7,D-C 40.7,B-v3 2.6,D-v1 2.6','D-A-F 95 45,A-D-E 84 15,G-B-c 84 15,H-C-c 95 45,E-F-G 95 45,H-G-B 90 10 40,E-D-v1 95 45',
'perimetro||A F G B v3 v2 v1 D|932.73;lote|1 (3c)|G B c q H|289.78;lote|2 (3b)|F G H E|249.71;lote|3 (3a)|A F E D|227.45;ochava|Ochava|q C c|4.48;existente|Vereda|D E H q C c B v3 v2 v1|161.32',rot=-9,col='A-D-v1,D-E-H-q-C,B-c-C,A-F-G-B-v3',wh=(2000,1650),
t='José Manuel Méndez y Álvarez',f='8 mayo 1947',y=1947,pr=CA,o='División en 3 lotes',l='Esquina de Saavedra y 9 de Julio',sup=932.73,pd=[3143],nm='Circ. I Secc. A Mz. 29 Parc. 3a, 3b y 3c',tipo='División',obs='El título incluye la vereda (161,32 m²), que se dibujó aparte.')
p(25,'d 267 507,D 291 507,C 1325 506,a 267 745,A 291 745,E 980 749,I 1322 751,B 1324 751,F 980 855,G 1073 825,H 1323 793,m 1178.3 811.5,n 1213.3 807,q 1209 772,r 1174 776.6','d-D 33.088,d-C 1487,a-A 33.088,a-B 1487,a-d 335.27,A-D 335.33,B-C 338.18,E-I 483.75,F-E 148.5,F-G 138,G-H 356.8,H-I 65.95,I-B 2.55,H-n 156.5,m-n 50,n-q 50,q-r 50,r-m 50','A-a-d 90 05,a-d-D 90 02,D-C-B 89 58,A-B-C 89 55,E-F-G 71 52,G-H-I 96 48,H-I-E 89 38 40,I-E-F 90 11 40,G-n-q 90,H-m-r 90',
'perimetro||a E F G m n H I B C d|547872.64;lote|4a, donado a la Dirección General de Escuelas (1611a)|m n q r|2500;lote|4b (1611b)|A E F G m r q n H I B C D|534278.25;lote|Excedente|a A D d|11094.39',rot=41,col='a-A-E-I-B,d-D-C,G-m-n-H',wh=(2000,1655),
t='Eugenio Rodríguez',f='27 abr. 1947',y=1947,pr=CA,o='División del lote 4 en 2 lotes',l='Rural, sobre el camino general de San Andrés de Giles a Capilla del Señor',sup=547872.64,pd=[3404],nm='Circ. XII Parc. 1611a y 1611b',tipo='División',obs='El lote 4a, de 50 por 50 m, se donó para una escuela.')
# 26: ejes locales, x sobre A-H
W=math.tan(dg(7,34,30)); T=math.tan(dg(6,39,50)); top=lambda x:1942.59-(x-405)*T; le=lambda y:-y*W
V={'A':(0,0)}
for i,y in enumerate((237.5,475,712.5,950,965,1404.9),1): V[f'f{i}']=(le(y),y)
for i,y in enumerate((0,237.5,475,712.5,950,965,1229.9,1404.9,1554.9,1704.9),0): V[f'g{i}']=(390,y)
V['s2']=(390,top(390)); V['s1']=(390,top(390)-20.6); V['s0']=(405,top(405))
for i,y in enumerate((0,475,950,965,1366.69)): V[f'h{i}']=(405,y)
for i,y in enumerate((0,475,950,965,1366.69)): V[f'i{i}']=(1305,y)
V['i5']=(1305,top(1305))
V['j0']=(2330,0)
for i,y in enumerate((475,950,965,1366.69),1): V[f'j{i}']=(2315,y); V[f'l{i}']=(2330,y)
V['l5']=(2330,top(2330))
for i,y in enumerate((0,950,965)): V[f'm{i}']=(3130,y)
V['m3']=(3130,top(3130)); V['H']=(3700.4,0)
a1=math.radians(72+26/60+50/3600); a2=dg(68,59,20)
V['G']=(3700.4+707.4*math.cos(a1),707.4*math.sin(a1)); V['F']=(V['G'][0]+880.6*math.cos(a2),V['G'][1]+880.6*math.sin(a2))
for k,y in (('n1',950),('n2',965)): V[k]=(V['G'][0]+(y-V['G'][1])/math.tan(a2),y)
V['c1']=(-31.58+263.59-516.33+390+0,950) if 0 else (390-252.74,950); V['c2']=(390-252.74,712.5)
for i,y in enumerate((965,1229.9,1404.9,1554.9,1704.9,1742.45),1): V[f'e{i}']=(6.63,y)
V['B']=(le(1770.4),1770.4)
E=(36.3,top(36.3)); r=math.atan2(E[0]-6.63,E[1]-1742.45); V['E']=E
V['D']=(6.63+152.02*math.sin(r),1742.45+152.02*math.cos(r)); t=dg(6,39,50); V['C']=(V['D'][0]-255.6*math.cos(t),V['D'][1]+255.6*math.sin(t))
V['q0']=(185,1704.9); V['q1']=(185,1742.4)
def cr(p0,r): # cruce con la línea a 15 m de la vía
    f=lambda s:(p0[0]+s*math.sin(r),p0[1]+s*math.cos(r)); a,b=0,400
    for _ in range(60):
        m=(a+b)/2; x,y=f(m); 
        if y<top(x)-20.6: a=m
        else: b=m
    return f(a)
V['q2']=cr(V['q1'],r); V['e7']=cr((6.63,1742.45),r)
print('26: B-C',math.dist(V['B'],V['C']),'E-F',math.dist(V['E'],V['F']))
u=(V['D'][0]-6.2*math.sin(r),V['D'][1]-6.2*math.cos(r)); V['D9']=u; k=6.2/152.7; V['C9']=tuple(V['C'][i]+(V['B'][i]-V['C'][i])*k for i in(0,1))
ln=[('1 (642)','e6 D9 C9 B',36395.62),('2 (643)','e5 q0 q1 q2 e7 D D9 e6',44516),('3 (644)','q0 g9 s1 q2 q1',44689),('4 (645)','f6 e3 e4 e5 e6 B',76210.18),('5 (646)','e4 g8 g9 q0 e5',57505.5),('6 (647)','e3 g7 g8 e4',57505.5),('7 (650)','f5 e1 e2 e3 f6',72231.58),('8 (651)','e2 g6 g7 e3',67089.75),('9 (652)','e1 g5 g6 e2',101554.71),('10 (657)','f3 c2 c1 f4',58850.12),('11 (658)','c2 g3 g4 c1',60025.75),('12 (659)','f2 g2 g3 c2 f3',111975.62),('13 (662)','f1 g1 g2 f2',103875.38),('14 (663)','A g0 g1 f1',96375.12),('15 (648)','h4 i4 i5 s0',470992.5),('16 (653)','h3 i3 i4 h4',361521),('17 (660)','h1 i1 i2 h2',427500),('18 (664)','h0 i0 i1 h1',427500),('19 (649)','i4 j4 l4 l5 i5',420634.37),('20 (654)','i3 j3 j4 i4',405706.96),('21 (661)','i1 j1 j2 i2',479750),('22 (665)','i0 j0 l1 j1 i1',486875),('23 (655)','l3 m2 m3 l5 l4',563964),('24 (666)','j0 m0 m1 l2 l1',760000),('25 (656)','m2 n2 F m3',599673.45),('26 (667)','m0 H G n1 m1',688513.04)]
p(26,pxs(V),'A-H 3700.4,H-G 707.4,G-F 880.6,s0-i5 906.12,m0-H 570.4,i0-j0 1025,h0-i0 900,j0-m0 800,A-g0 390,m1-n1 891.17,m2-n2 896.93,l3-l5 751.69,m2-m3 658.22,h4-s0 575.9,i4-i5 470.75','',
';'.join(['perimetro||A g0 h0 i0 j0 m0 H G n1 n2 F m3 l5 i5 s0 s2 E D C C9 B f6 f5 f4 f3 f2 f1|7194322.2']+[f'lote|{a}|{b}|{s}' for a,b,s in ln]+['afectada|Calle de 15 m|g0 h0 h1 h2 h3 h4 s0 s2 s1 g9 g8 g7 g6 g5 g4 g3 g2 g1|29200','afectada|Calle de 15 m|f4 c1 g4 g5 e1 f5|7760','afectada|Calle de 15 m|h2 i2 j2 l2 m1 n1 n2 m2 l3 j3 i3 h3|54300','afectada|Calle de 15 m|j1 l1 l2 j2|7125','afectada|Calle de 15 m|j3 l3 l4 j4|6025','afectada|Calle junto a la vía|e7 q2 s1 s2 E|7500','afectada|Retiro sobre la calle de la estación|C9 D9 D C|1590']),
rot=-45,wh=None,t='Conaco, Compañía de Comercio S.A.',f='junio 1947',y=1947,pr='Ing. Civil Nicolás J. Pedrosa',o='División de las fracciones C, D y E en 26 lotes, con calles',l='Estancia Santa Elena, junto a la estación Azcuénaga y el Ferrocarril Central Argentino',sup=7194322.2,pd=[854],nm='Circ. VI Parc. 642 a 667',tipo='División')
p(27,'A 178 1385,D 176 1139,C 635 1167,B 637 1412,U 633 961,R 640 1599','D-C 31.3,A-B 31.3,A-D 16.64,B-C 16.64,C-U 40.3,B-R 28.55','A-D-C 86 10,D-C-B 93 50,C-B-A 86 10,B-A-D 93 50','perimetro|5|A B C D|519.68',rot=-8,col='R-B-C-U',wh=(1154,1999),
t='María Fernández de Campos, Florencio Fernández, Patrocinio Fernández de Rodríguez, Inés Fernández de Carbone, Cleto, Zenón Ángel y Antonio Héctor Fernández y Carmen Fernández de Osorio',f='mayo 1947',y=1947,pr='Ing. Civil Julio César Juanilla Gogna',o='Plano aclaratorio por posesión treintañal',l='Maipú, a 40,30 m de Urquiza y 28,55 m de Rawson',sup=519.68,pd=[3314],nm='Circ. I Secc. B Mz. 144 Parc. 5',tipo='Otra')
ob='El mismo terreno y las mismas medidas están en los planos 94-28-1947 y 94-31-1947.'
p(28,'D 457 743,C 792 739,B 802 1555,A 468 1560','D-C 10.825,A-B 10.825,A-D 25.98,B-C 25.98','A-D-C 90,D-C-B 90','perimetro|10|A B C D|281.23',rot=79,wh=(1249,2000),
t='Juana Olivera de Balmaceda',f='11 mar. 1947',y=1947,pr=RE,o='Mensura por posesión treintañal',l='9 de Julio, a 10,825 m de Sarmiento y 62,72 m de Saavedra',sup=281.23,nm='Circ. I Secc. A Mz. 30 Parc. 10',tipo='Otra',obs=ob)
p(31,'D 420 790,C 754 784,B 774 1599,A 437 1604','D-C 10.825,A-B 10.825,A-D 25.98,B-C 25.98','A-D-C 90,D-C-B 90','perimetro|10|A B C D|281.23',rot=87,wh=(1308,2000),
t='Juana Olivera de Balmaceda',f='11 mar. 1947',y=1947,pr=RE,o='Mensura por posesión treintañal',l='9 de Julio, a 10,825 m de Sarmiento y 62,72 m de Saavedra',sup=281.23,nm='Circ. I Secc. A Mz. 30 Parc. 10',tipo='Otra',obs=ob)
p(30,'D 331 566,q 530 566,C 568 566,c 568 602,b 574 1595,B 575 1632,r 539 1631,A 334 1632','D-q 16.15,q-C 3,C-c 3,c-b 79.6,b-B 3,B-r 3,A-r 16.15,A-D 85.6','A-D-q 90,D-C-c 90,D-A-r 90',
'perimetro|6a|A r b c q D|1630.24;ochava|Ochava|q C c|4.5;ochava|Ochava|b B r|4.5',rot=-7,col='D-q-C,C-c-b-B,A-r-B',wh=(1292,2000),
t='Juana Paula Rivarola de Quevedo',f='19 jun. 1947',y=1947,pr=RE,o='Mensura por posesión treintañal',l='Cecilio Manchi entre Moreno y Belgrano',sup=1630.24,nm='Circ. I Secc. C Mz. 209 Parc. 6a',tipo='Otra')
p(32,"A 360 507,H 1036 503,B 1625 498,G 362 630,K 364 771,E 370 1251,d 1615 1253,D 1632 1253,j 1608 535,J 1624 531",'A-H 479.09,H-B 418.21,G-A 89.78,K-G 101.61,E-K 345.3,K-J 911.83,K-j 901.385,G-H 486.79,J-B 23.34,d-j 511.72,D-J 513.57,E-d 887,E-D 897.28,d-D 10.28','G-A-H 89 34 35,A-H-G 10 37 40,E-K-j 100 12 15,K-E-d 90 26 15,E-d-j 89 34,K-j-d 79 47 30',
'perimetro||A H B J D d E K G|481650;lote|1 (482c)|A H G|21506;lote|2 (483a)|E K j d|380081.41;existente|Ruta 7|G H B J j K|74792.59;afectada|Calle al sudeste|d j J D|5270',rot=-47,col='A-G-K-E,A-H-B,K-j-J,B-J-D,E-d-D',wh=(2000,1744),
t='Héctor Roberto Espil',f='18 jun. 1947',y=1947,pr=CA,o='División en 2 lotes',l='Rural, atravesado por la Ruta 7',sup=481650,pd=[228,233],nm='Circ. V Parc. 482c y 483a',tipo='División')

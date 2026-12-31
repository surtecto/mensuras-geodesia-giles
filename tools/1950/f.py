from leer import *; P,p=nuevo()
ov='Agrim. Oscar V. Caminos'; mb='Agrim. Mario B. Bouilly'; hf='Ing. Héctor J. Franco'
p(57,'I 197 1765,II 203 1345,III 204 1311,IV 221 578,V 672 588,VI 690 591,XIII 1058 598,VII 1104 599,VIII 1099 964,IX 905 1139,X 866 1180,XII 677 931,XI 523 1084,XIV 662 910,XV 501 1066',
'I-II 705.3,II-III 60.24,III-IV 1241.38,IV-V 764,V-VI 26.64,VI-XIII 624.91,XIII-VII 77.62,VII-VIII 620.6,VIII-IX 443.9,IX-X 96,X-I 1502.79,II-XI 687.63,XI-XII 368.89,XII-VII 916.67,III-XV 660.87,XV-XIV 371.51,XIV-XIII 851.79',
'II-I-X 48 19 20,I-II-XI 130 04 40,IV-III-XV 49 56 20,III-IV-V 90 05 10,III-II-XI 56 07 30,II-III-XV 123 59 30,VI-XIII-XIV 39 52,XII-VII-VIII 51 33,VII-VIII-IX 133 41 10,II-XI-XII 174 24 40,XI-XII-VII 174 29,III-XV-XIV 173 45 40,VIII-IX-X 178 53 30,IX-X-I 177 18',
'perimetro||I II III IV V VI XIII VII VIII IX X|1997539.58;lote|409a|III IV V VI XIII XIV XV|874047.2;lote|410a|I II XI XII VII VIII IX X|1031217.38;afectada|Calle a donar|II III XV XIV XIII VII XII XI|92275',rot=-50,col='VI-XIII-VII',wh=(1895,1960),
t='Fernando Teófilo Pérez y Peláez',f='16 oct. 1950',y=1950,pr=mb,o='Mensura y división en 2 fracciones, con calle a donar',l='Junto al ferrocarril Urquiza, cerca de la estación Km 108',sup=1997539.58,pd=[],nm='Circ. V Parc. 409a y 410a',tipo='División',obs='La medida da 5,08 ha menos que el título.')
p(58,'P 487 724,t1 684 714,t2 882 702,t3 1084 689,Q 1369 668,g 1084 777,h 1371 775,S2 1371 854,S 1370 891,S1 1332 891,b3 1084 892,b2 884 893,b1 685 893,R1 510 893,R 476 893,R2 478 857',
'P-t1 16.49,t1-t2 16.03,t2-t3 16.13,t3-Q 23.05,R-R1 3,R1-b1 14.2,b1-b2 16,b2-b3 16.1,b3-S1 20,S1-S 3,S-S2 3,S2-h 6.5,h-Q 8.67,P-R2 10.64,R2-R 3,R1-R2 4.13,S1-S2 4.24,t1-b1 14.67,t2-b2 15.69,t3-g 7.21,g-b3 9.5,g-h 23','P-R-b1 86 54 20,b3-S-S2 90,R2-P-t1 96 43 50,t3-Q-h 86 21 50',
'perimetro||P t1 t2 t3 Q h S2 S S1 b3 b2 b1 R1 R R2|1142.6;lote|1 (4e)|P t1 b1 R1 R2|233.36;lote|2 (4d)|t1 t2 b2 b1|242.85;lote|3 (4c)|t2 t3 g b3 b2|260.8;lote|4 (4b)|g h S2 S1 b3|214;lote|5 (4a)|t3 Q h g|182.6;afectada|Ochava oeste|R1 R R2|4.49;afectada|Ochava este|S1 S S2|4.5',rot=-45,col='P-t1-t2-t3-Q,R-R1-b1-b2-b3-S1-S,Q-h-S2-S,P-R2-R,t3-g-b3',wh=(2000,1575),
t='Juan Luis Alvis',f='feb. 1950',y=1950,pr='Agrim. Germán F. Morales',o='Mensura y subdivisión en 5 lotes',l='Francisco Suero, entre Rivadavia y Espil (antes 25 de Mayo)',sup=1142.6,pd=[],nm='Circ. I Secc. A Mz. 3 Parc. 4a, Parc. 4b, Parc. 4c, Parc. 4d y Parc. 4e',tipo='División')
# 59: tres manzanas. Cada fila es una linea de puntos entre dos extremos en pixeles
V={};S=[];A=[];L=[];C=[]
def fila(pre,a,b,ds,med=True):
    k=[f'{pre}{i}' for i in range(len(ds)+1)]; T=sum(ds); s=0
    for i,n in enumerate(k): V[n]=(a[0]+(b[0]-a[0])*s/T,a[1]+(b[1]-a[1])*s/T); s+=ds[i] if i<len(ds) else 0
    for i,d in enumerate(ds): S.append(f'{k[i]}-{k[i+1]} {d}')
    C.append('-'.join(k)); return k
def sd(*z):
    for t in z: S.append(t)
def lt(m,n,v,s): L.append(f'lote|{n} (Mz. {m})|{v}|{s}')
def oc(m,q,v,s): L.append(f'afectada|Ochava {q} (Mz. {m})|{v}|{s}')
# 212
fila('a',(178,652),(592,651),[3,13.1,16,13,13,13,10,3]); fila('b',(192,797),(601,797),[15.47,16,13,13,13,13]); fila('c',(197,856),(605,856),[41.22,42]); fila('d',(202,915),(609,915),[10.97,12,12,12,12,12,12]); fila('e',(213,1057),(617,1057),[3,7.36,12,12.01,12.01,12.01,12.01,9.01,3])
V['cc']=(395,797); V['w1']=(179,667); V['w2']=(212,1042); V['z1']=(593,666); V['z2']=(616,1042); V['dd']=(405,915)
sd('a0-w1 3','w1-b0 27.05','b0-c0 12.02','c0-d0 12.02','d0-w2 26.31','w2-e0 3','a8-z1 3','z1-b6 27','b6-c2 12','c2-d7 12','d7-z2 26.95','z2-e9 3','b0-cc 41.47','cc-b6 42','cc-c1 12','c1-dd 12','d0-dd 40.97','dd-d7 42','d3-dd 6','d4-dd 6')
for i in range(2,7): sd(f'a{i}-b{i-1} 30')
for i,d in enumerate((29.36,29.46,29.55,29.65,29.75,29.85)): sd(f'd{i+1}-e{i+2} {d}')
V.pop('dd') and None
S=[x for x in S if 'dd' not in x]+['c1-d3 13.4']; S.pop()
A+=['a1-a0-w1 85 08','a7-a8-z1 93 40','e1-e0-w2 95 20','e8-e9-z2 85 52','w1-b0-b1 94 52']
C+=['a0-w1-b0-c0-d0-w2-e0','a8-z1-b6-c2-d7-z2-e9','b0-cc-b6']
L.append('perimetro|Manzana 212|a0 a1 a2 a3 a4 a5 a6 a7 a8 z1 b6 c2 d7 z2 e9 e8 e7 e6 e5 e4 e3 e2 e1 e0 w2 d0 c0 b0 w1|6944.04')
lt(212,1,'a1 a2 b1 b0 w1',468.12)
for i,s in ((2,479.02),(3,389.2),(4,389.2),(5,389.2)): lt(212,i,f'a{i} a{i+1} b{i} b{i-1}',s)
lt(212,6,'a6 a7 z1 b6 b5',384.71); lt(212,7,'cc b6 c2 c1',502.97); lt(212,17,'b0 cc c1 c0',495.12)
# el lote 8 y el 16 se separan en el punto x, sobre la linea de fondo de los lotes 9 a 15
V['x']=(405,915); sd('c1-x 12','d3-x 6','x-d4 6'); C.append('d3-x-d4')
lt(212,8,'c1 c2 d7 d6 d5 d4 x',502.97); lt(212,16,'c0 c1 x d3 d2 d1 d0',492.11)
lt(212,15,'d0 d1 e2 e1 w2',307.34)
for i,(n,s) in enumerate(((14,352.14),(13,353.33),(12,354.51),(11,355.7),(10,356.88))): lt(212,n,f'd{i+1} d{i+2} e{i+3} e{i+2}',s)
lt(212,9,'d6 d7 z2 e8 e7',353.58)
oc(212,'noroeste','a0 a1 w1',4.48); oc(212,'noreste','a7 a8 z1',4.49); oc(212,'sudoeste','e0 e1 w2',4.48); oc(212,'sudeste','e8 e9 z2',4.49)
# 213
fila('f',(661,651),(1074,650),[3,9,12,12,12,12,12,8.6,3]); fila('g',(670,797),(846,797),[12,12,12]); fila('h',(674,856),(1086,855),[36,12,12,12,11.64]); fila('i',(677,915),(854,915),[12,12,12]); fila('j',(688,1060),(1098,1060),[3,9,12.01,12.01,12.01,12.01,12.01,8.68,3])
V['q1']=(662,666); V['q2']=(687,1045); V['r1']=(1075,665); V['r2']=(1097,1045)
sd('f0-q1 3','q1-g0 27','g0-h0 12','h0-i0 12','i0-q2 27.2','q2-j0 3','f9-r1 3','r1-h5 39','h5-r2 39.6','r2-j9 3','f2-g1 30','f3-g2 30','f4-g3 30','g3-h1 12','f5-h2 42','f6-h3 42','f7-h4 42','h1-i3 12','i1-j2 30.26','i2-j3 30.31','i3-j4 30.37','h2-j5 42.42','h3-j6 42.48','h4-j7 42.54')
A+=['f1-f0-q1 86 20','f8-f9-r1 93 43','j1-j0-q2 93 56','j8-j9-r2 86 01']
C+=['f0-q1-g0-h0-i0-q2-j0','f9-r1-h5-r2-j9','f4-g3-h1-i3-j4']
L.append('perimetro|Manzana 213|f0 f1 f2 f3 f4 f5 f6 f7 f8 f9 r1 h5 r2 j9 j8 j7 j6 j5 j4 j3 j2 j1 j0 q2 i0 h0 g0 q1|7044.33')
lt(213,1,'f1 f2 g1 g0 q1',354.77); lt(213,2,'f2 f3 g2 g1',359.26); lt(213,3,'f3 f4 g3 g2',359.26); lt(213,4,'f4 f5 h2 h1 g3',502.97); lt(213,5,'f5 f6 h3 h2',502.97); lt(213,6,'f6 f7 h4 h3',502.97); lt(213,7,'f7 f8 r1 h5 h4',482.55)
lt(213,8,'h4 h5 r2 j8 j7',490.75); lt(213,9,'h3 h4 j7 j6',509.05); lt(213,10,'h2 h3 j6 j5',508.38); lt(213,11,'h1 h2 j5 j4 i3',507.71); lt(213,12,'i2 i3 j4 j3',363.33); lt(213,13,'i1 i2 j3 j2',362.66); lt(213,14,'i0 i1 j2 j1 q2',357.5); lt(213,15,'h0 h1 i3 i2 i1 i0',431.12); lt(213,16,'g0 g1 g2 g3 h1 h0',431.12)
oc(213,'noroeste','f0 f1 q1',4.49); oc(213,'noreste','f8 f9 r1',4.49); oc(213,'sudoeste','j0 j1 q2',4.49); oc(213,'sudeste','j8 j9 r2',4.49)
# 208
fila('k',(1105,171),(1490,171),[3,12.28,12.99,12.99,12.99,12.99,8.96,3]); fila('l',(1118,376),(1510,379),[15.3,13,13,13,13,12.99]); fila('m',(1132,584),(1533,586),[3,12.3,13,13,13,13,11,3])
V['n1']=(1106,186); V['n2']=(1131,569); V['o1']=(1491,186); V['o2']=(1532,571)
sd('k0-n1 3','n1-l0 38.9','l0-n2 39.5','n2-m0 3','k8-o1 3','o1-l6 39.95','l6-o2 39.55','o2-m8 3')
for i,d in enumerate((42.07,42.22,42.37,42.52,42.67)): sd(f'k{i+2}-l{i+1} {d}',f'l{i+1}-m{i+2} 42.5')
A+=['k1-k0-n1 85 43','k7-k8-o1 95 38','m1-m0-n2 94 56','m7-m8-o2 83 43']
C+=['k0-n1-l0-n2-m0','k8-o1-l6-o2-m8']
L.append('perimetro|Manzana 208|k0 k1 k2 k3 k4 k5 k6 k7 k8 o1 l6 o2 m8 m7 m6 m5 m4 m3 m2 m1 m0 n2 l0 n1|6787.59')
lt(208,1,'k1 k2 l1 l0 n1',635.53)
for i,s in ((2,545.89),(3,547.81),(4,549.73),(5,551.64)): lt(208,i,f'k{i} k{i+1} l{i} l{i-1}',s)
lt(208,6,'k6 k7 o1 l6 l5',527.29); lt(208,7,'l5 l6 o2 m7 m6',566.62)
for i,n in enumerate((11,10,9,8)): lt(208,n,f'l{i+1} l{i+2} m{i+3} m{i+2}',550.45)
lt(208,12,'l0 l1 m2 m1 n2',643.36)
oc(208,'noroeste','k0 k1 n1',4.49); oc(208,'noreste','k7 k8 o1',4.48); oc(208,'sudoeste','m0 m1 n2',4.48); oc(208,'sudeste','m7 m8 o2',4.47)
# calles de 14 m y 13,70 m que separan las manzanas (los puntos se toman del dibujo)
sd('a8-f0 14','e9-j0 14','f9-m0 18.6','f9-m8 94.5')
L.sort(key=lambda x:x.split('|')[0]!='perimetro')
p(59,','.join(f'{k} {x:.1f} {y:.1f}' for k,(x,y) in V.items()),','.join(S),','.join(A),';'.join(L),rot=-8,col=','.join(C),wh=(2000,1215),
t='José Manuel Méndez y Álvarez',f='oct. 1950',y=1950,pr=hf,o='Mensura y división de las manzanas 208, 212 y 213 en 45 lotes, con ochavas',l='Entre Moreno, Belgrano, General Mitre, Ituzaingó, Leandro N. Alem, Intendente Guevara y Nicolás Méndez',sup=20775.96,pd=[2750,2751],nm='Circ. I Secc. C Mz. 208, Mz. 212 y Mz. 213',tipo='División',obs='La medida da 2.134,04 m² menos que el título.')
p(60,'D 354 831,C 1031 849,B1 1038 937,B 1037 962,B2 1011 962,A2 380 939,A 354 938,A1 354 914','D-C 81.4,A2-B2 75.4,A1-D 9.2,B1-C 10.5,A-A1 3,A-A2 3,B-B1 3,B-B2 3,A1-A2 4.415,B1-B2 4.082','C-D-A1 86 11 30,D-C-B1 93 24,A1-A-A2 94 43 30,B1-B-B2 85 41',
'perimetro||D C B1 B B2 A2 A A1|1043.35;lote|4b|D C B1 B2 A2 A1|1034.379;afectada|Ochava oeste|A2 A A1|4.485;afectada|Ochava este|B1 B B2|4.486',rot=-5,col='D-A1-A,C-B1-B,A-A2-B2-B',wh=(1274,1999),
t='Gerardo Fermín Martinese',f='3 nov. 1950',y=1950,pr=ov,o='Mensura de la fracción A',l='Avenida 25 de Mayo, entre Nicolás Méndez y Cecilio Manchi, junto a la Ruta 7',sup=1043.35,pd=[4160],nm='Circ. I Secc. C Mz. 291 Parc. 4b',tipo='Otra',obs='Anula al plano 94-18-1949. La medida da 187,65 m² menos que el título.')
p(61,'a 176 640,b 468 641,c 791 1079,cc 800 1095,d 1002 1382,e 174 1382,f 176 1079,g 176 1011,h 385 1079,h2 385 1095,i 530 1095,j 752 1095,h3 385 1382,i2 530 1382,j2 752 1382',
'a-b 277.65,a-g 360.33,g-f 67.43,f-e 292.57,f-h 205.32,h-h3 292.57,h-h2 15,h2-i 144.11,i-j 216.16,j-cc 43.5,i-i2 277.57,j-j2 277.57,e-h3 204.82,h3-i2 144.11,i2-j2 216.16,j2-d 244.71,b-c 527.39,c-cc 18.53,cc-d 342.83,h-c 392.9','g-a-b 91 38 50,a-b-c 126 03 40,a-g-f 178 08,f-e-h3 90 05 50,j2-d-cc 54 03 40',
'perimetro||a b c cc d j2 i2 h3 e f g|393450;lote|A (71b)|j cc d j2|40000;lote|B (71c)|i j j2 i2|60000;lote|C (71d)|h2 i i2 h3|40000;lote|D (71e)|f h h2 h3 e|60000;lote|E (71a)|a b c h f g|187475;afectada|Calle a ceder|h c cc j i h2|5975',rot=49,col='b-c-cc-d,f-h-c,h2-i-j-cc,e-h3-i2-j2-d,g-f-e,h-h2-h3',wh=(1283,2000),
t='Antonio María Blanco',f='5 nov. 1950',y=1950,pr=hf,o='Mensura y división en 5 lotes, con calle a ceder',l='Camino general a Ruiz, junto al ferrocarril Urquiza, a 2 km de Giles; lotes de chacra 16, 17 y 18',sup=393450,pd=[],nm='Circ. II Parc. 71a, 71b, 71c, 71d y 71e',tipo='División')

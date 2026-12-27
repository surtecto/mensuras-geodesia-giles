from leer import *; P,p=nuevo()
import math
R7='Ruta 7'; G1='Tramo San Andrés de Giles a Carmen de Areco'
p(36,'A 379 579,H 1064 576,L 1228 576,B 1480 574,G 386 742,K 388 779,E 394 911,C 1492 907','A-H 565.17,H-L 131.32,L-B 203.03,A-G 131.23,G-K 30.6,A-E 268.34,B-C 268.38,E-C 897.12,G-H 573.76,K-L 707.08','B-A-G 87 07 30,A-G-H 79 40 10,A-H-G 13 12 20,E-K-L 100 19 50,K-L-B 166 47 40',
'perimetro|Franja remanente|G H L K|19212.6;contexto|Lote 4|A B C E|;afectada|Ruta 7|G H L K|19212.6',rot=-33.5,col='A-H-L-B,A-G-K-E',wh=(2000,1622),
t='Ana María Susana Vila de Saccone',f='ago. 1946',y=1946,pr=CT,o='Mensura de afectación vial, Ruta 7',l='Cuartel 4º, lote 4; '+G1,sup=19212.6,tipo='Afectación vial',obs='El resto del lote 4 ya estaba vendido (lotes 4A y 4B, plano 94-37-1946). Geodesia no dio nomenclatura por ser fracción de camino.')
p(37,'A 376 588,O 851 583,H 1060 581,L 1217 580,N 1377 580,B 1472 578,P 381 699,G 384 747,K 386 784,M 388 821,E 392 912,C 1485 906','A-O 390.07,O-H 175.1,H-L 131.32,L-N 131.32,N-B 71.71,A-B 899.52,A-P 90.58,P-G 40.65,G-K 30.5,K-M 30.5,A-E 268.34,B-C 268.38,E-C 897.12,P-O 396,G-H 573.76,K-L 707.08,M-N 840.4','B-A-P 87 07 30,A-P-O 79 40 10,A-O-P 13 12 20,E-M-N 100 19 50,M-N-B 166 47 40',
'perimetro|4A (482a)|A G H|;perimetro|4B (482b)|K L B C E|;lote|4A, restante|A P O|;lote|4B, restante|M N B C E|;afectada|Ruta 7, lote 4A|P O H G|19395.2;afectada|Ruta 7, lote 4B|K L N M|23212.2;existente|Franja de Vila de Saccone (94-36-1946)|G H L K|19212.6',rot=-33.5,col='A-O-H-L-N-B,A-P-G-K-M-E',wh=(2000,1659),
t='Héctor Roberto Espil',f='ago. 1946',y=1946,pr=CT,o='Mensura de afectación vial, Ruta 7',l='Cuartel 4º, lotes 4A y 4B; '+G1,sup=223641,obs='Las superficies del título (4A 31.695 m², 4B 191.946 m²) no coinciden con las medidas de campo del mismo plano; se dibujan las medidas de campo.',pd=[233],nm='Circ. V Parc. 482a y 482b',tipo='Afectación vial')
p(38,'C 983 1269,D 1370 917,E 1370 1006,B 1080 1270,A 1365 1272','C-D 804.71,B-E 604.45,E-D 135.93,C-B 147.33,B-A 444.67,C-A 592,A-E 410.28,A-D 546.21','D-C-A 42 44 50,A-E-B 47 21 50,E-A-B 89 53 20',
'perimetro|Franja del camino|C D E B|70458;afectada|Ruta 7|C D E B|70458;contexto||C D A|',rot=-55,col='C-B-A,A-E-D',wh=(2000,1628),solo=1,
t='Dominga Bergerot de Busso',f='sep. 1946',y=1946,pr=CT,o='Mensura de afectación vial, Ruta 7',l=G1,sup=70458,nm='Circ. V Parc. 457a',tipo='Afectación vial',obs='El campo entero tiene 168 ha 88 a 78 ca según título; el plano solo mide la franja del camino.')
p(39,'F 1113 590,G 1134 590,A 1183 590,B 1878 590,C 1882 1204,D 518 1217,H 477 1217,E 448 1217','F-G 14.733,G-A 29.467,A-B 432.67,F-B 476.87,B-C 380.7,E-H 14.773,H-D 29.547,D-C 847.6,E-C 891.92,E-F 564.16,H-G 564.11,D-A 564','F-E-C 42 36 14,A-B-C 90 06 40,B-C-D 90 01 56,D-A-B 137 15 10',
'perimetro|Lote 1 (465a)|E F B C|260000;lote|Restante|D A B C|243077.53;afectada|Ruta 7, faja de 10 m|F G H E|5641.37;afectada|Ruta 7, faja de 20 m|G A D H|11281.1',rot=-57,col='F-G-A-B,E-H-D-C',wh=(2000,1663),
t='Enrique Enoc Juan Ekstrom',f='sep. 1946',y=1946,pr=CT,o='Mensura de afectación vial, Ruta 7',l='Lote 1; '+G1,sup=260000,pd=[4140],nm='Circ. V Parc. 465a',tipo='Afectación vial')
p(40,'A 374 809,B 1278 802,H 1285 952,G 1291 1053,C 1292 1073,F 1214 1073,E 777 1077,D 388 1081','H-E 517,E-F 437.74,F-C 71.71,D-C 899.52,C-G 16.64,G-H 101.62,B-C 268.43,A-D 268.42,A-B 896.81,F-G 72.77','E-H-C 79 45 32,H-E-C 13 12 20,B-C-D 87 02 08,G-F-C 13 12 20',
'perimetro|Lote 3 (480a)|A B C D|240711;lote|Restante|A B H E D|;lote|Restante, triángulo sur|F G C|;afectada|Ruta 7|E H G F|29488.5',rot=-33.5,col='D-E-F-C,B-H-G-C',wh=(2000,1699),
t='Ventura López',f='ago. 1946',y=1946,pr=CT,o='Mensura de afectación vial, Ruta 7',l='Cuartel 4º, lote 3; '+G1,sup=240711,pd=[227],nm='Circ. V Parc. 480a',tipo='Afectación vial')
# 41: trama regular a los lados de la Ruta 8
t0=math.radians(109+19/60+50/3600); u=(math.cos(t0),math.sin(t0)); w=(u[1],-u[0]); X0=962.826
pt=lambda v,s:(X0+s*u[0]+v*w[0],s*u[1]+v*w[1])
aa=math.radians(89+36/60+20/3600); lab=lambda d:(d*math.cos(aa),d*math.sin(aa)); B_=lab(1926.47)
gb=aa-math.radians(180-(90+30/3600)); bg=lambda d:(B_[0]+d*math.cos(gb),B_[1]+d*math.sin(gb))
H_=(2216.845,0); G_=bg(1928.807+2.98) if 0 else bg(711.03+33.95+107.84+319.107+756.883)
hg=lambda d:(H_[0]+(G_[0]-H_[0])*d/1933.16,G_[1]*d/1933.16)
Q={'A':(0,0),'B':B_,'C':bg(711.03),'F':bg(744.98),'M':bg(852.82),'N':bg(1171.927),'G':G_,'H':H_,'a1':lab(370),'a2':lab(740),'a3':lab(999.788),'g1':hg(1088.1),
'w0':pt(0,0),'wa':pt(0,230),'w1':pt(0,392.096),'w2':pt(0,784.192),'w9':pt(0,1260),'E':pt(415,-145.58),'I':pt(445.066,-156.13),'e0':pt(845.066,-296.45)}
S=[30,230,245,445,645,845,1045,1245,1260,1460]
for s in S:
    if s>=245 and s<=1245: Q[f'p{s}']=pt(15,s)
    if s>=230 and s<=1260: Q[f'q{s}']=pt(415,s)
    Q[f'r{s}']=pt(445.066,s); Q[f's{s}']=pt(845.066,s)
Q['g0']=pt(845.066,1183.14 if 0 else 844.94)
Q['J']=pt(445.066,1644.03); Q['K']=pt(445.066,1867.566); Q['D']=pt(415,1865.95); Q['L']=(Q['J'][0]+80,Q['J'][1]+68)
f=1159/2216.845
V=','.join(f'{k} {268+x*f*1.0:.1f} {1470-yy*f*1.0-x*f*.0103:.1f}' for k,(x,yy) in Q.items())
si='A-w0 962.826,w0-E 439.794,E-I 31.858,I-e0 423.897,e0-H 358.47,A-H 2216.845,A-B 1926.47,A-a1 370,a1-a2 370,a2-a3 259.788,a3-B 926.682,B-C 711.03,C-F 33.95,F-M 107.84,M-N 319.107,N-G 756.883,G-H 1933.16,g1-H 1088.1,g1-g0 581.699,a1-w1 830.488,a2-w2 698.152,a3-w9 570.911,a3-q1260 985.911,w0-wa 230,w0-w1 392.096,w1-w2 392.096,w2-w9 475.808,E-q230 375.58,q230-q245 15,wa-q230 415,w9-q1260 415,I-r30 186.13,e0-s30 326.39,D-q1260 605.95,C-D 26.75,F-K 13.45,J-K 223.536,r1460-J 184.03,J-L 104.84,L-M 167.85,s1460-N 276.89,e0-g0 1141.39'
for a,b in zip(S,S[1:]):
    si+=f',r{a}-r{b} {b-a},s{a}-s{b} {b-a}'
    if 245<=a and b<=1245: si+=f',p{a}-p{b} {b-a}'
    if 245<=a and b<=1260: si+=f',q{a}-q{b} {b-a}'
for s in S:
    si+=f',r{s}-s{s} 400'
    if 245<=s<=1245: si+=f',p{s}-q{s} 400'
an='B-A-H 89 36 20,A-B-G 90 00 30,w9-w0-H 109 19 50,A-H-G 81 49 55,w0-wa-q230 90,B-G-H 98 33 15,s30-r30-I 90,J-L-M 108 11 04,N-M-L 70 17,r1460-J-L 108 11 04,w9-w0-E 109 19 50,N-e0-H 109 19 50'
L=['perimetro|Fracciones A y B|A B C F M N G H e0 I E w0|3979061.72','lote|1 (1518)|I r30 s30 e0|102502','lote|2|r30 r230 s230 s30|80000']
for k,(a,b) in enumerate(((245,445),(445,645),(645,845),(845,1045),(1045,1245)),3): L.append(f'lote|{k}|r{a} r{b} s{b} s{a}|80000')
L+=['lote|8|r1260 r1460 s1460 s1260|80000','lote|9|r1460 J L M N s1460|119295.94','lote|10|g1 g0 N G|561034.27','lote|11|e0 g0 g1 H|506300.75','lote|12|w0 wa q230 E|125657.85']
for k,(a,b) in enumerate(((245,445),(445,645),(645,845),(845,1045),(1045,1245)),13): L.append(f'lote|{k}|p{a} p{b} q{b} q{a}|80000')
L+=['lote|18|a3 B C D q1260 w9|642436.5','lote|19|a2 a3 w9 w2|226469.28','lote|20|a1 a2 w2 w1|282791.15','lote|21|A a1 w1 wa w0|331722.83',
'existente|Ruta 8 y bosque (vendidos a Vialidad Nacional)|E q230 q1260 D C F M L J r1460 r30 I|81401.15','afectada|Calle nueva|r230 r245 s245 s230|6000','afectada|Calle nueva|r1245 r1260 s1260 s1245|6000','afectada|Calle nueva|wa w9 q1260 q1245 p1245 p245 q245 q230|27450']
co='A-w0-E-I-e0-H,A-a1-a2-a3-B,B-C-F-M-N-G,H-g1-G,w0-wa-w1-w2-w9,a3-w9-q1260,E-q230-q245-q445-q645-q845-q1045-q1245-q1260-D,I-r30-r230-r245-r445-r645-r845-r1045-r1245-r1260-r1460-J-K,e0-s30-s230-s245-s445-s645-s845-g0-s1045-s1245-s1260-s1460-N,p245-p445-p645-p845-p1045-p1245,wa-q230-r230-s230,q1260-r1260-s1260,w9-q1260-r1260'
p(41,V,si,an,';'.join(L),rot=55,col=co,wh=(2000,1712),
t='Juan Maguire',f='jun. 1946',y=1946,pr='Ing. Santiago Lucas Ordóñez',o='Subdivisión en 21 lotes',l='Cuartel 11º, a los dos lados de la Ruta 8 (km 94 y 95)',sup=3979061.72,pd=[1000],nm='Circ. XII Parc. 1517a a h y 1518a a n',tipo='División')
p(42,'A 99.6 631.7,B 94.7 265.8,C 514.9 295,Q 530.2 322,K 606.2 426.3,L 607.5 424.5,S 616 436,G 618 439.2,F 625.7 450,D 749.4 622.7,E 461 627.5,H 443 627,T 436.5 627.5,I 419.6 628,O 342.5 628.6,P 386.6 580,J 462.7 580,R 98.2 546,N 98.9 596.6,M 541.3 338.8',
'A-B 830.4,R-B 639.43,N-R 114.45,B-C 973.8,R-Q 1127.12,N-M 1186.08,Q-M 45,M-K 250,K-L 6.1,C-L 370.15,C-G 410.8,L-S 30.5,S-G 10.16,G-F 30.5,F-D 485,A-D 1503.54,E-D 671,H-E 42.04,T-H 14.02,I-T 42.04,O-I 177,A-O 556.91,O-P 149.5,P-J 174.46,I-J 149,J-L 490.13,T-S 604.21,H-G 592.57,E-F 557.64','J-L-S 79 40 10,E-F-G 100 19 50,L-I-T 45 31 40,O-E-F 134 28 20,I-O-P 44 20 14,O-P-J 136 16 20',
'perimetro|Título (A B C D)|A B C D|970406;lote|b, restante|R B C L K Q|355379.05;afectada|Ruta 7, camino abierto|H G F E|17253;afectada|Ruta 7, ensanche primitivo|T S G H|5984;afectada|Ruta 7, ensanche nuevo|I J L S T|18650;afectada|Laguna artificial|O P J I|18424.56',rot=-62,col='A-O-I-T-H-E-D,C-L-S-G-F-D,A-N-R-B,I-J-K-L',wh=(2000,705),
t='Elena Belson y Killimet',f='sep. 1946',y=1946,pr=CT,o='Mensura de afectación vial, Ruta 7',l='Cuartel 4º; '+G1,sup=415362.45,pd=[1206],nm='Circ. V Parc. 481e y 481f',tipo='Afectación vial',obs='El perímetro es el del título original; parte ya estaba vendida (555.043,55 m²). La superficie indicada es la del remanente.')
ca='Camino San Andrés de Giles a San Antonio de Areco'
p(43,'H 119 203,I 511 203,E 511 236,F 511 505,J 511 765,G 302 763,A 187 762,B 117 617,C 117 585,D 222 591','H-I 138.8,I-E 11.18,F-E 95.34,J-F 91.83,G-J 73.43,A-G 42.15,G-F 117.16,D-E 162.68,C-D 38.19,C-B 11.15,A-B 56.35,C-H 135.44','F-E-D 39,B-C-D 87 50,A-B-C 152 57,B-A-G 116 43,A-G-F 128 26,G-F-E 141,C-D-E 234 04',
f'perimetro|94a|H I E F J G A B C|26980;lote|Remanente norte|H I E D C|;lote|Remanente sur|F J G|;afectada|{ca}|A B C D E F G|10952.52',rot=45,col='I-E-F-J,A-G-J,B-C-H',
t='María Bugatto y Ricardo',f='jun. 1946',y=1946,pr=DV,o='Desmembramiento para camino',l=ca,sup=26980,pd=[3922],nm='Circ. II Parc. 94a',tipo='Afectación vial')
p(44,'F 163 248,G 397 299,B 397 735,C 397 760,D 264 760,E 163 680,A 163 539,H 163 760','A-F 159.4,E-A 77.18,H-E 44.63,F-G 133.09,B-G 236.14,B-C 16.56,D-C 74.72,H-D 55.28,A-B 167.65,E-D 71.15','E-A-B 51 01,A-E-D 128 59,E-D-C 141 08,D-C-B 90,A-B-C 128 52',
f'perimetro|90a|F G B C D H E A|34703;lote|Remanente norte|F G B A|;lote|Remanente sur|E D H|;afectada|{ca}|A B C D E|7782.31',rot=-45,col='F-A-E-H,G-B-C,H-D-C',
t='Catalina Bugatto y Ricardo',f='jul. 1946',y=1946,pr=DV,o='Desmembramiento para camino',l=ca,sup=34703,pd=[1451],nm='Circ. II Parc. 90a',tipo='Afectación vial')
p(45,'F 82 225,A 243 225,B 460 224,C 460 398,D 462 824,E 84 825','F-A 55.28,A-B 74.72,C-B 60.23,A-C 95.97,C-D 148.05,E-F 206.79,E-D 130.01','A-B-C 90,B-A-C 38 52',
f'perimetro|92a|F A B C D E|26980;lote|Remanente|F A C D E|24729.81;afectada|{ca}|A B C|2250.19',rot=-45,col='F-A-B,B-C-D',
t='Nicolás Enrique, Ramón Enrique y Adela Virginia Boveri y Bugatto',f='2 jul. 1946',y=1946,pr=DV,o='Desmembramiento para camino',l=ca,sup=26980,pd=[3919],nm='Circ. II Parc. 92a',tipo='Afectación vial')
p(46,'D 128 513,C 502 432,F 502 524,G 502 570,B 502 846,A 128 747,H 128 614,E 128 568','D-C 82.55,F-C 20.2,B-G 59.529,B-C 89.6,A-B 83.4,A-D 50.35,A-H 28.677,E-D 11.8,E-F 81.153,H-G 81.174','A-D-C 102 45,D-A-B 104 36 30,B-C-D 77 22 10,E-F-G 83 10 10',
'perimetro||D C B A|5640.5;lote|1 (2a)|D C F E|1288.9;lote|Excedente (2b)|E F G H|795.49;lote|2 (3a)|H G B A|3556.11',rot=-7,col='D-E-H-A,C-F-G-B',
t='Benigno Dionisio Castro y Sosa',f='1946',y=1946,pr=CA,o='División de los lotes 43, 44, 32 y otra fracción',l='Entre dos calles, junto al Ferrocarril Compañía General',sup=5640.5,pd=[2139],nm='Circ. I Secc. D Qta. 2 Parc. 2a, 2b y 3a',tipo='División')

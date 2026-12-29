from leer import *; import math; P,p=nuevo()
from t1948.a import pxs,ent,pol,az
VN='Administración General de Vialidad Nacional'; OV='Afectación para la Ruta 7, tramo Luján - San Andrés de Giles'; R7='Ruta 7'
p(32,'B 685 470,C 1219 468,D 1219 612,E 1193 1233,F 1180 1539,M 744 1525,L 729 1222','B-C 20.45,C-D 5.5,D-E 24.14,D-F 35.95,E-F 11.807,B-L 28.972,L-M 11.828,B-M 40.8,M-F 16.6,L-E 17.825','D-C-B 90 23,B-M-F 93 57 10,B-L-E 93 57 10,C-D-E 178 35 50',
'perimetro||B C D E F M L|768.33;lote|1 (3a)|B C D E L|565.22;lote|2|L E F M|203.11',rot=-96.4,col='D-E-F,B-L-M',wh=(2000,1632),
t='Amalia Germana, Erminda Baldomera y Antonia Aída Testoni y Roncoroni',f='30 abr. 1948',y=1948,pr=CA,o='División en 2 lotes',l='Rivadavia, a pocos metros de General Mitre',sup=768.33,pd=[3244],nm='Circ. I Secc. A Mz. 81 Parc. 3a',tipo='División',obs='El lote 2 se anexa a la parcela 5a y forma la 5b.')
# 33: arroyo por ordenadas desde la poligonal F-E-D-c-B
V=dict(A=(0,0),B=(427,0)); g=121+34/60+20/3600; V['H']=pol((0,0),125,g); V['G']=pol((0,0),377,g); V['J']=(96.326,0)
V['I']=pol(V['J'],134.684,g); V['F']=(V['G'][0]+593.15,V['G'][1]); r=180-(95+57/60+40/3600)
V['c']=pol(V['B'],126.6,180-(95+57/60+40/3600)); r=r-(200+30/60+40/3600-180); V['D']=pol(V['c'],118.5,r); r=r+180-94-5/60; V['E']=pol(V['D'],69,r); r=r-26-50/60
print('33 cierre F',math.dist(pol(V['E'],70.2,r),V['F']),'H-I',math.dist(V['H'],V['I']),91.656)
def of(a,b,s,o):
    a,b=V[a],V[b]; d=math.dist(a,b); u=((b[0]-a[0])/d,(b[1]-a[1])/d); return (a[0]+u[0]*s-u[1]*o,a[1]+u[1]*s+u[0]*o)
V['F1']=(V['F'][0]+10,V['F'][1]); V['q1']=of('F','E',30,8); V['q2']=of('F','E',70.2,12); V['q3']=of('E','D',30,11.4); V['q4']=(V['D'][0]+4.7,V['D'][1])
for i,(s,o) in enumerate(((25,11),(50,10.5),(75,4),(100,2.7),(118.5,6.7)),5): V[f'q{i}']=of('D','c',s,o)
for i,(s,o) in enumerate(((25,4.5),(50,4),(75,0),(100,18)),10): V[f'q{i}']=of('c','B',s,o)
V['B1']=(457.6,0); arr=['F1']+[f'q{i}' for i in range(1,14)]+['B1']
p(33,pxs(V),ent(V,'G-H,H-A,A-J,J-I,H-I,G-F,F-F1,J-B,B-B1,'+','.join(f'{a}-{b}' for a,b in zip(arr,arr[1:]))),'','perimetro||G F '+' '.join(arr)+' B J A H|179393.5;lote|1 (66b)|H I J A|10653.4;lote|2 (66a)|G F '+' '.join(arr)+' B J I H|168740.1',rot=-36.5,col='G-H-A,A-J-B',wh=None,
t='Armando Feliciano Alvis',f='14 jun. 1948',y=1948,pr=CA,o='División en 2 lotes',l='Camino general a San Antonio de Areco, frente al cementerio, con fondo al arroyo de Giles',sup=179393.5,pd=[308],nm='Circ. II Parc. 66a y 66b',tipo='División')
p(34,'A 538 990,a 570 990,b 540 955,E 811 991,F 811 829,G 1137 830,H 1136 992,c 1416 993,B 1452 994,d 1455 960,C 1497 550,D 585 549','A-E 24.8,E-H 30,H-B 29.5,A-B 84.3,A-D 41,B-C 41,D-C 84.3,E-F 15,F-G 30,H-G 15,A-a 3,A-b 3,B-c 3,B-d 3','A-D-C 95 45 10,D-C-B 84 14 50,F-E-H 90 07 30',
'perimetro|1|a E F G H c d C D b|2979.95;ochava|Ochava|A a b|4.48;ochava|Ochava|B c d|4.48',rot=-98.8,col='A-a-E-H-c-B,A-b-D,B-d-C',wh=(2000,1692),
t='Catalina Croce de Croce y Luisa Nélida, José Juan, María Ester, Humberto Eugenio, Magdalena Hilda, Pablo Carlos y Pedro Horacio Croce',f='30 abr. 1948',y=1948,pr=CA,o='Mensura',l='Chacabuco, entre 17 de Octubre y J. S. Etcheverry',sup=2988.9,pd=[2287],nm='Circ. I Secc. B Mz. 158 Parc. 1',tipo='Otra',obs='Excluye un lote de 15 por 30 m sobre Chacabuco, vendido en 1913.')
p(35,'A 135 718,P 887 718,Q 1167 718,B 1728 717,R 1225 1286,C 1060 1471,S 752 1221,T 586 1087,U 910 1030','A-P 1534.1,P-Q 561.9,Q-B 1149.8,A-T 1186.1,T-S 434.4,S-C 795.2,C-R 507.5,R-B 1552.8,P-T 972.7,Q-U 822.1,U-S 507,U-R 818.3','B-A-C 39 21 10,A-B-C 48 01 40,A-C-B 92 37 10',
'perimetro||A P Q B R C S T|2485900;lote|1 (2050b)|Q B R U|1000000;lote|2 (2050c)|U R C S|409000;lote|3 (2049c)|P Q U S T|500000;lote|4 (2049b)|A P T|576900',rot=0,col='A-P-Q-B,A-T-S-C,C-R-B,Q-U-S',wh=(2000,1622),
t='Juan Manuel Durañona y Genoud y Horacio Durañona',f='24 may. 1948',y=1948,pr='Ing. Civil David M. Pérez',o='Unificación, mensura y división en 4 lotes',l='Junto a las vías del Ferrocarril Compañía General',sup=2485900,nm='Circ. XVI Parc. 2049b, 2049c, 2050b y 2050c',tipo='División')
p(36,'D 201 558,C 417 558,a 404 558,b 417 571,B 417 644,A 201 643','D-C 50,A-B 50,A-D 20,C-B 20,C-a 3,C-b 3','A-D-C 90 ,D-A-B 90 ',
'perimetro|6|D a b B A|995.5;ochava|Ochava|C a b|4.5',rot=35.7,col='D-a-C,C-b-B',wh=(710,1045),
t='Doroteo Velásquez (hijo)',f='14 jun. 1948',y=1948,pr=CA,o='Mensura del lote 6 de la manzana 8',l='Estación Franklin',sup=1000,nm='Circ. XVI Secc. A Mz. 8',tipo='Otra')
p(37,'D 273 329,a 286 329,b 273 342,C 359 329,E 273 544,F 361 544,A 273 752,c 286 752,d 273 740,B 362 752','D-C 20,A-B 20,A-E 50,E-D 50,B-F 50,F-C 50,E-F 20,D-a 3,D-b 3,A-c 3,A-d 3','D-A-B 90 ,A-D-C 90 ',
'perimetro||a C F B c d E b|1991;lote|1|d E F B c|995.5;lote|6 (2)|E b a C F|995.5;ochava|Ochava|D a b|4.5;ochava|Ochava|A c d|4.5',rot=-55.5,col='D-b-E-d-A,D-a-C,A-c-B,C-F-B',wh=(721,1027),
t='Juan de la Cruz González',f='14 jun. 1948',y=1948,pr=CA,o='Mensura por posesión treintañal',l='Estación Franklin, lotes 1 y 6 de la manzana 9',sup=2000,nm='Circ. XVI Secc. A Mz. 1 Parc. 1 y 2',tipo='Otra')
p(38,'D 215 407,C 421 407,e 215 491,f 421 491,g 216 574,h 422 574,i 216 657,j 422 657,A 217 743,B 423 742,a 411 742,b 423 729','D-C 50,A-B 50,D-e 20,e-g 20,g-i 20,i-A 20,C-f 20,f-h 20,h-j 20,j-B 20,e-f 50,g-h 50,i-j 50,B-a 3,B-b 3','A-D-C 90 ,D-A-B 90 ',
'perimetro||D C f h j b a A i g e|3995.5;lote|7|D C f e|1000;lote|8|e f h g|1000;lote|9|g h j i|1000;lote|10|i j b a A|995.5;ochava|Ochava|B a b|4.5',rot=34.5,col='D-e-g-i-A,C-f-h-j-b-B,A-a-B',wh=(726,1004),
t='Lorenza Rivero de Velásquez',f='14 jun. 1948',y=1948,pr=CA,o='Mensura de los lotes 7, 8, 9 y 10 de la manzana 8',l='Estación Franklin',sup=4000,nm='Circ. XVI Secc. A Mz. 8',tipo='Otra')
p(39,'A 242 378,B 816 155,H 830 193,L 835 205,I 849 239,J 865 278,N 873 295,C 1168 1012,D 507 1015,M 336 606,G 329 588,F 312 550,R 298 518,E 258 416','A-B 449.9,E-H 449.9,A-E 30.02,B-H 30.02,R-L 457.02,F-I 457.02,G-J 457.02,M-N 457.02,H-L 10.24,L-I 25.16,I-J 30.19,J-N 15.09,N-C 561.1,D-M 320.45,M-G 15.09,G-F 30.19,F-R 25.16,R-E 79.09,D-C 487.5','B-A-D 87 42 50,A-B-C 92 17 10,A-D-C 112 49 20,B-C-D 67 10 40',
'perimetro||A B H L I J N C D M G F R E|263594;existente|Avenida 25 de Mayo|A B H E|13497;lote|Entre la avenida y la ruta|E H L R|20282.48;afectada|Ruta 7, ensanche 1|R L I F|11425.5;afectada|Ruta 7, apertura de traza|F I J G|13710.6;afectada|Ruta 7, ensanche 2|G J N M|6855.3;lote|Remanente|M N C D|197823.12',rot=-40.9,col='A-E-R-F-G-M-D,B-H-L-I-J-N-C',wh=(2000,1147),
t='Pascual Schittino y Victorio Eduardo Schittino y Macri',f='jun. 1948',y=1948,pr=VN,o=OV,l='Entre la avenida 25 de Mayo, la Ruta 7 y el camino a Mercedes',sup=263594,nm='Circ. II Parc. 122a',tipo='Afectación vial')
p(40,'A 354 789,E 1447 796,F 1566 796,B 1637 797,C 1622 1137,G 1548 1136,H 1429 1136,D 343 1120','A-E 157.27,E-F 17.37,F-B 10.76,A-D 48.65,B-C 48.65,F-G 48.67,E-H 48.66,D-H 156.81,H-G 17.29,G-C 11.3','F-E-H 92 34 42,E-F-G 87 19 32,A-B-C 87 58,B-C-D 92 02',
'perimetro|2a|A E F B C G H D|9018.16;afectada|Ruta 7, apertura|F B C G|536.28;afectada|Ruta 7, ensanche|E F G H|842.58;lote|Remanente|A E H D|7639.3',rot=75.4,col='A-E-F-B,D-H-G-C',wh=(2000,1719),
t='María Albina Teodora Buzetti de Di Cecco',f='1948',y=1948,pr=VN,o=OV,l='Ruta 7, frente a la propiedad de Armando Alvis',sup=9018.16,nm='Circ. I Secc. D Qta. 11 Parc. 2a',tipo='Afectación vial')
p(41,'a 318 361,b 423 362,B 421 444,A 326 451,E 329 504,D 330 510,F 465 486,C 480 501','a-b 18,b-B 13.384,A-B 16.536,a-A 15.229,A-E 9.19,E-D .81,A-D 10,D-C 25.488,B-F 10.833,F-C 2.62,B-C 13.453,E-F 23.77','A-D-C 90 ,D-C-B 48 12 30',
'perimetro||a b B F C D E A|456.49;lote|1|a b B A|246.37;lote|16, remanente|A B F E|175.62;afectada|Ruta 7|E F C D|34.5',rot=-16,col='a-A-E-D,B-F-C',wh=(715,981),
t='Anastasia Cruz Ferreyra',f='ago. 1948',y=1948,pr=VN,o=OV,l='Calle F. Espil, entre Juan Pérez Ovide y la Ruta 7',sup=456.49,nm='Circ. I Secc. B Mz. 188 Parc. 1 y 16',tipo='Afectación vial')
p(42,'A 268 806,F 448 906,H 655 1021,B 858 1134,C 824 1638,D 248 1314,I 258 1021,G 262 907','A-F 26.48,F-H 31.14,H-B 28.98,B-C 64.95,D-C 86.6,D-I 37.03,I-G 15.1,G-A 12.9,G-F 23.65,I-H 51.44','G-A-F 63 08,G-I-H 87 48 41,I-H-F 29 03 04',
'perimetro||A F H B C D I G|5424.67;afectada|Ruta 7, apertura|A F G|152.36;afectada|Ruta 7, ensanche|G F H I|567.24;lote|Remanente|I H B C D|4705.07',rot=-10.9,col='A-F-H-B,A-G-I-D',wh=(1988,1875),
t='Ángel Gastaldo',f='1948',y=1948,pr=VN,o=OV,l='Ruta 7 y prolongación de la calle San Martín',sup=5424.67,pd=[765],nm='Circ. II Parc. 120',tipo='Afectación vial',obs='Dibujado con los lados y ángulos medidos: da 5.021 m². La superficie de título, 5.424,67 m², es un 7 % mayor.')
# 44: lote J por los rumbos del plano de ubicacion; las franjas por distancias sobre los lados
V={'O0':(0,0)}; b=46+55/60; s=184.99
for k,d in (('K',0),('H',49.86),('g',80.91),('B',110.96),('O',141.59),('r',217.71)): V[k]=az((0,0),s+d,180-b)
V['a']=az(V['r'],64.94,16+19/60); V['D']=az(V['a'],12.03,196+19/60); V['N']=az(V['a'],27.26,196+19/60); V['e']=az(V['a'],87.8,180-47-56/60)
V['E']=az(V['a'],25.24,180-47-56/60); V['M']=az(V['a'],56.64,180-47-56/60); c=17+26/60+40/3600
for k,d in (('L',14.96),('A',30.68),('f',45.43),('I',60.98),('J',85.52),('q',182.4)): V[k]=az(V['e'],d,c)
V['s']=az(V['q'],280.3,-74); V['t']=az(V['s'],197.85,17+26.5/60); V['u']=az(V['t'],135.7,-69-34/60)
print('44 cierre',math.dist(az(V['u'],235.5,203+43/60),(0,0)))
for a,b,d in (('K','J',275.51),('H','I',230.46),('g','f',202.39),('B','D',95.43),('O','N',68.04),('E','A',57.03),('M','L',28.39),('D','E',22.79)): print('  ',a,b,round(math.dist(V[a],V[b]),2),d)
V['u']=az(V['u'],0,0)
p(44,pxs(V),ent(V,'O0-K,K-H,H-g,g-B,B-O,O-r,r-N,N-D,D-a,a-E,E-M,M-e,e-L,L-A,A-f,f-I,I-J,J-q,q-s,s-t,t-u,u-O0,K-J,H-I,B-D,O-N,E-A,M-L'),'',
'perimetro||O0 K H g B O r N D a E M e L A f I J q s t u|85020;afectada|Ruta 7, apertura|H g B D a E A f I|5993.74;afectada|Ruta 7, ensanche 2|E A L M|643.43;afectada|Ruta 7, ensanche 3|B D N O|1240.75;afectada|Ruta 7, ensanche 4|K J I H|6217.3;lote|Remanente al sur, junto a San Martín|M L e|211.89;lote|Remanente al sur|O N r|1280.39;lote|Remanente al norte|O0 K J q s t u|',rot=0,col='',wh=None,
t='María Angélica Guevara y Pichetto de Nicholson, María Elena Guevara y Pichetto de Hadcock y Laura Blanca Guevara y Pichetto de Guevara Lynch',f='jun. 1948',y=1948,pr=VN,o=OV,l='Ruta 7 y calle San Martín, lote J',sup=85020,nm='Circ. I Secc. B Fracc. IV Parc. 2a',tipo='Afectación vial',obs='Las franjas de la ruta salen de las medidas del plano. El resto del lote sale del croquis de ubicación, con rumbos y una letra difícil de leer.')
V=dict(T=(0,0)); V['a']=(130.44,0); V['b']=(6.08,0); V['m']=pol((0,0),16.35,-(66+30/60+53/3600)); V['c']=(V['m'][0]+5.65,V['m'][1]); V['x']=(V['m'][0]+150.56,V['m'][1]); V['w']=pol((0,0),34.48,-(66+30/60+53/3600))
q=-(180-150-37/60-12/3600); V['x']=pol(V['a'],30.57,q); V['P']=pol(V['a'],480.18,q); q=q-(180-116-19/60-22/3600); V['Q']=pol(V['P'],138.53,q)
print('45 T3-Q',math.dist(V['w'],V['Q']),629.01,'T1-a',math.dist(V['m'],V['x']),150.56)
p(45,pxs(V),ent(V,'b-a,a-x,x-P,P-Q,Q-w,w-c,c-b,c-x'),'','perimetro||b a x P Q w c|60187.85;afectada|Ruta 7, ensanche|b a x c|2019.53;lote|Remanente|c x P Q w|58168.33',rot=-13.3,col='a-x-P',wh=None,
t='Carlos Vanini y Ciapessoni',f='jun. 1948',y=1948,pr=VN,o=OV,l='Ruta 7 y arroyo de Giles, fracción 3',sup=60187.85,nm='Circ. II Parc. 124b',tipo='Afectación vial')
p(46,'P 321 398,Q 447 398,R 456 570,S 459 650,T 331 650,U 330 570','P-Q 43.3,P-U 60.48,U-T 26.12,Q-R 58.88,R-S 27.72,U-R 43.2,T-S 43.3','T-U-R 87 21 40,U-R-S 92 38 20,U-T-S 94 45,T-S-R 85 15',
'perimetro|2|P Q R S T U|3750;afectada|Ruta 7|U R S T|1161.42;lote|Remanente (2a)|P Q R U|2588.58',rot=0,col='P-U-T,Q-R-S',wh=(676,966),
t='Jorge Manso',f='jun. 1948',y=1948,pr=VN,o=OV,l='Ruta 7, frente a la propiedad de Nicolás Deluca',sup=3750,nm='Circ. I Secc. C Mz. 297 Parc. 2',tipo='Afectación vial')
p(47,'U 431 370,u 470 330,A 526 266,B 605 539,C 764 464,d 767 855,D 770 966,a 505 633,e 506 699,F 780 1114,f 780 1178,G 781 1535,H 511 1671,x 427 366,y 466 326,z 522 262','U-u 26.24,u-A 37.86,A-B 130.35,B-C 80.4,C-d 181.74,d-D 52.06,U-D 318.7,u-d 281,a-e 30.57,a-F 257.36,e-f 257.36,F-f 30.57,f-G 163.43,G-H 140.87,H-e 449.61,U-x 5,u-y 5.2,A-z 5.5,x-y 26.24,y-z 37.86','D-U-A 107 40 50,U-A-B 59 22 24,B-C-D 65 55 35,C-D-U 28 41 50,F-a-e 29 22 48,H-G-F 116 19 22,a-H-G 63 40 38,A-U-x 90 ,U-A-z 90 ',
'perimetro|Fracción 1|x y z A B C d D U|17626.12;perimetro|Fracción 2|a F f G H e|42561.73;afectada|Ruta 7, fracción 1|x y u d D U|7630.07;lote|Fracción 1, remanente|y z A B C d u|9996.05;afectada|Ruta 7, fracción 2|a F f e|3860.4;lote|Fracción 2, remanente|e f G H|38701.33',rot=47.9,col='U-u-A,C-d-D,a-e-H,F-f-G,x-y-z',wh=(2000,1776),
t='Prudencio José Vanini y Ciapessoni',f='jun. 1948',y=1948,pr=VN,o=OV,l='Ruta 7 y arroyo de Giles, fracciones 1 y 2',sup=60187.85,nm='Circ. II Parc. 124a y 124c',tipo='Afectación vial',obs='La posición de una fracción respecto de la otra, separadas por la ruta, sale del dibujo.')
p(48,'A 550 675,B 659 620,C 764 544,Y 789 598,X 570 717,G 748 1101,H 713 1115,I 834 1380,D 1159 1378','A-B 46.2,B-C 47.3,C-Y 20.8,X-Y 93.06,X-A 17.3,X-G 156.9,G-H 14.1,H-I 111.6,I-D 119.4,Y-D 324.1','B-A-X 91 46,B-C-Y 81 05,X-Y-D 86 46 57,Y-X-G 93 15 03',
'perimetro||A B C Y D I H G X|31188.18;afectada|Ruta 7|A B C Y X|1633.04;lote|Remanente|X Y D I H G|29555.14',rot=-34.9,col='A-X-G,C-Y-D',wh=(2000,1767),
t='Miguel César Otamendi',f='jun. 1948',y=1948,pr=VN,o=OV,l='Ruta 7, junto a la propiedad de Di Cecco',sup=31188.18,nm='Circ. I Secc. D Qta. 11 Parc. 3c',tipo='Afectación vial')
p(49,'G 209 331,H 555 352,E 223 567,F 559 567,C 559 650,B 229 674','G-H 86.6,G-E 59.12,H-F 65.92,E-F 86.48,B-C 86.55,E-B 27.48,F-C 20.68','F-E-B 86 29,E-F-C 91 19 40,E-B-C 89 01 35,B-C-F 93 09 25',
'perimetro|1|G H F C B E|7499.01;afectada|Ruta 7|E F C B|2068.55;lote|Remanente|G H F E|5431.45',rot=-17.7,col='G-E-B,H-F-C',wh=(674,981),
t='Armando Feliciano Alvis',f='14 jun. 1948',y=1948,pr=VN,o=OV,l='Ruta 7, frente a la propiedad de Di Cecco',sup=7499.01,nm='Circ. I Secc. C Mz. 298 Parc. 1',tipo='Afectación vial')
p(50,'H 323 376,J 442 380,G 552 383,E 327 483,K 444 483,F 557 481,B 333 619,I 451 624,C 563 628','H-J 20.75,J-G 20.75,H-G 41.5,B-I 20.6,I-C 20.6,E-K 20.37,K-F 20.37,E-B 24.02,K-I 25.02,F-C 26.02,H-E 19.28,G-F 17.68','B-E-K 87 50,E-B-I 94 56 50,I-C-F 84 35 30',
'perimetro||H J G F C I B E|1874.01;afectada|Ruta 7, parcela 4|E K I B|501.88;lote|4, remanente|H J K E|435.13;afectada|Ruta 7, parcela 3|K F C I|522.23;lote|3, remanente|J G F K|414.78',rot=-5.5,col='H-E-B,J-K-I,G-F-C,B-I-C,H-J-G',wh=(697,962),
t='Antonio Dipaola',f='20 ago. 1948',y=1948,pr=VN,o=OV,l='Ruta 7, junto a la propiedad de Jorge Manso',sup=1874.01,nm='Circ. I Secc. C Mz. 297 Parc. 3 y 4',tipo='Afectación vial',obs='El plano da los remanentes según título (frentes de 43,30 m); las medidas tomadas son algo menores y con ellas se dibujó.')
p(51,'J 311 597,E 582 596,B 1152 595,P 313 650,O 586 648,N 1155 645,K 318 891,F 598 887,H 608 1114,C 1190 1344','J-E 88.8,E-B 185.45,P-O 89.06,O-N 185.78,J-P 17.46,E-O 17.47,B-N 17.46,P-K 78.08,O-F 79.49,E-H 167.26,H-C 203.36,N-C 227.49','P-J-E 88 19 58,J-E-O 92 31 22,O-E-B 87 29 38,E-B-N 93 37 42',
'perimetro||J E B N C H F K P|;afectada|Ruta 7, parcela 1|J E O P|1551.83;afectada|Ruta 7, parcela 2|E B N O|3235.26;lote|1, remanente|P O F K|;lote|2, remanente|O N C H F|',rot=-17.5,col='J-P-K,E-O-F-H,B-N-C,J-E-B',wh=(2000,1529),
t='Nicolás Deluca',f='jun. 1948',y=1948,pr=VN,o=OV,l='Ruta 7, frente a las propiedades de Pichetto, Di Paola y Manso',pd=[2268,496],nm='Circ. I Secc. D Fracc. IV Parc. 1 y 2',tipo='Afectación vial',obs='Superficies según el plano: parcela 1, 7.499,56 m² (catastro); parcela 2, 34.110 m² (título, “poco más o menos”). Con las medidas tomadas en el terreno las dos dan más, y con ellas se dibujó.')
p(52,'K 487 528,L 1033 547,D 495 843,C 1044 846,E 506 1167,B 1056 1181','K-L 42.55,D-C 43.25,E-D 25.42,D-K 23.78,C-B 26.43,E-B 43.3','E-D-C 87 51 20,D-C-B 92 08 40,D-E-B 93 29 10,E-B-C 86 30 50,D-K-L 89 30',
'perimetro|3|K L C B E D|;afectada|Ruta 7|D C B E|1120.41;lote|Remanente|K L C D|',rot=-13.6,col='K-D-E,L-C-B',wh=(2000,1704),
t='Zenón Fernández',f='1948',y=1948,pr=VN,o=OV,l='Ruta 7 y calle',nm='Circ. I Secc. C Mz. 294 Parc. 2a',tipo='Afectación vial',obs='Según título el lote tiene 1.875 m² y 43,30 m de fondo. En el terreno el fondo medido fue de 49,20 m, y así se dibujó.')

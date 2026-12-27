from leer import *; P,p=nuevo(); import copy
from t1946.d import P as PD
RE='Agrim. Manuel I. Reyna'; ME='Méndez Hnos., Ruiz y Peláez'
p(81,'B 972 516,F 1120 513,V 1264 512,S 1402 512,W 1538 511,A 1709 511,R 1402 560,N 1538 561,X 759 824,H 1029 831,T 1174 833,Q 1322 836,M 1459 839,G 1614 842,J 985 981,I 1571 991,L 942 1129,K 1528 1140,C 446 1271,E 899 1277,D 1486 1286',
'A-B 143.55,B-F 29,F-V 28,V-S 26.5,S-W 26.65,W-A 33.4,S-R 10,W-N 10,H-F 64.58,T-V 65.38,Q-R 55.8,M-N 56.55,G-A 67.85,X-H 53.956,H-T 27.785,T-Q 29.215,Q-M 26.445,M-G 30.215,H-G 113.66,H-J 30,J-L 30,L-E 30,H-E 90,G-I 30,I-K 30,K-D 30,J-I 113.66,L-K 113.66,E-D 113.66,C-E 89.49,C-D 203.15,X-B 74.303,C-X 104.897,C-B 179.2,D-A 157.85',
'C-B-A 125 32 50,B-A-D 73 34 20,B-C-D 56 02,C-D-A 104 50 50,V-S-R 90,S-W-N 90,B-X-H 56 02',
'perimetro||B F V S W A G I K D E C X|25960.9;lote|1 (927e)|W A G M N|1983.1;lote|2 (927d)|S W N M Q R|1702.45;lote|3 (927c)|V S R Q T|1843.44;lote|4 (927b)|F V T H|1744.7;lote|5a (927a)|B F H X|2560.7;lote|5b|X H J L E C|6238.84;lote|6 (927f)|H G I J|3295.89;lote|7 (927g)|J I K L|3295.89;lote|8 (927h)|L K D E|3295.89',rot=-32,wh=(2000,1667),
col='B-F-V-S-W-A,X-H-T-Q-M-G,H-J-L-E,G-I-K-D,A-G-I,F-H-J,C-E-D,B-X-C',
t='María Ambrune de Robiano',f='1946',y=1946,pr=CA,o='División en 8 lotes',l='Esquina del camino a San Andrés de Giles y un camino vecinal a Ruiz',sup=25960.9,pd=[1465],nm='Circ. IX Parc. 927a a 927h',tipo='División')
p(82,'F 455 553,1 531 553,2 463 628,E 1258 554,D 1473 554,G 480 783,H 1282 781,A 523 1213,B 1324 1195,C 1530 1191','F-D 40.6,1-E 28.85,F-1 3,E-D 8.75,F-2 3,2-G 6.25,G-H 31.85,H-E 9.15,B-H 16.576,B-E 25.726,A-G 17.26,A-F 26.51,A-B 31.811,B-C 8.353,C-D 25.51','F-A-C 94 26 30,A-C-D 86 20 30,F-D-C 95 02,D-F-A 84 11,G-H-B 95 42',
'perimetro||A G 2 1 E D C B|1042.148;lote|1 (1a)|G 2 1 E H|287.0868;lote|2 (10)|A G H B|536.7474;lote|3 (1b)|E D C B H|218.3138;ochava|Ochava|1 F 2|4.477',rot=-4.7,wh=(2000,1652),col='F-1-E-D,F-2-G-A,E-H-B,A-B-C',
t=ME,f='27 sep. 1946',y=1946,pr=CA,o='División en 3 lotes',l='Esquina de Rivadavia y Juan F. Suero',sup=1046.625,pd=[2732],nm='Circ. I Secc. A Mz. 10 Parc. 1a, 1b y 10',tipo='División')
p(83,'D 677 555,C 1354 555,A 729 1230,2 1355 1230,B 1404 1230,1 1401 1178','D-C 40.7,A-D 40.85,1-C 37.7,B-C 40.7,A-2 37.25,A-B 40.25,B-1 3,B-2 3','A-D-C 85 13,D-C-B 94 10,D-A-B 94 37,A-B-C 86','perimetro||A D C 1 2|1640.921;ochava|Ochava|1 B 2|4.489',rot=-6,wh=(1999,1646),col='A-2-B,C-1-B',
t='Matilde Muñiz',f='11 oct. 1946',y=1946,pr=CA,o='Mensura de un lote',l='Esquina de Bartolomé Mitre y Bernardo de Irigoyen',sup=1645.41,pd=[2823],nm='Circ. I Secc. A Mz. 65 Parc. 4',tipo='Otra')
p(84,'A 482 877,B 1684 877,C 1684 1385,D 482 1385,F 490 887,G 1675 887,E 490 1385,H 1675 1385,J 776 887,I 776 1385','A-B 814.89,D-C 814.89,D-A 344.584,C-B 344.584,E-F 338.584,I-J 338.584,H-G 338.584,F-J 199.348,J-G 604.542,E-I 199.348,I-H 604.542,D-E 4,H-C 7','D-E-F 89 55,E-F-G 89 55,F-G-H 90 05,E-H-G 89 55,D-A-B 89 55',
'perimetro||A B C D|280797.33;lote|1 (1598a)|I J G H|204688;lote|2 (1598b)|E F J I|67496;afectada|Calles perimetrales|A B C H G F E D|8613.33',rot=27.95,wh=(1960,1901),col='D-E-I-H-C,F-J-G',
t='Luis Boero e hijos',f='13 oct. 1946',y=1946,pr=RE,o='División en 2 lotes',l='Cuartel 10º',sup=280797.33,pd=[149],nm='Circ. XI Parc. 1598a y 1598b',tipo='División')
# 85: el plano da rumbos; se pasan a angulos
def rum(c): # 'X az Y az Z ...' azimut de avance entre puntos
    q=c.split(); o=[]
    for i in range(2,len(q)-2,2):
        d=abs((float(q[i-1])+180-float(q[i+1])+180)%360-180); o.append(f'{q[i-2]}-{q[i]}-{q[i+2]} {int(d)} {(d%1)*60:.2f}')
    return ','.join(o)
RA=rum('q0 218.45 q1 248.872 q2 201.089 q3 212.056 q4 173.722 q5 206.856 q6 143.756 k3 50.272 k2 46.392 k1 44.114 k0 22.756 a1 312.933 q0 218.45 q1')
RB=rum('L 312.933 A 203.567 b1 224.1 b2 226.944 b3 225.706 O 96.79 K')
g47=132.933
p(85,'q0 229 292,q1 234 369,q2 207 419,q3 226 468,q4 240 543,q5 306 599,q6 340 721,k3 652 785,k2 660 710,k1 674 564,k0 683 346,a1 667 295,A 682 295,L 1298 297,I 1320 298,H 1480 298,J 1291 441,K 1271 454,O 664 895,b1 699 346,b2 693 566,b3 669 787,l 1271 371,i 1291 371,M 1172 534,a 1271 534,B 1291 534,G 1664 533,F 1664 301,E 1497 301,C 1291 452,D 1271 468',
'q0-q1 272.5,q1-q2 198,q2-q3 188,q3-q4 266.6,q4-q5 305.4,q5-q6 451.27,q6-k3 1132,k3-k2 266.7,k2-k1 524.1,k1-k0 777.06,k0-a1 181.23,q0-a1 1562.5,A-L 2209.7,A-H 2846.8,I-H 561.2,A-b1 181.64,b1-b2 780.34,b2-b3 788.02,b3-O 362.7,O-H 3560.1,J-H 826.4,L-l 267.75,l-K 293.2,I-i 280.45,i-J 230.1,M-a 356.432,a-B 70,B-G 1327.505,M-G 1753.938,F-G 828.167,E-F 604.8,M-E 1416.63,M-D 439.35,a-D 256.82,B-C 307.02,C-E 891.63',
RA+','+RB+',i-I-H 112 12,I-i-J 158 16,i-J-H 54 19,M-a-D 90,a-D-M 54 19,M-G-F 90,E-F-G 90',
'perimetro|Fracción A|q0 q1 q2 q3 q4 q5 q6 k3 k2 k1 k0 a1|;perimetro|Fracción B|A L I H J K O b3 b2 b1|2894873;perimetro|Fracción C|M D C E F G B a|976632;lote|B, remanente oeste|A L l K O b3 b2 b1|2706831;lote|B, remanente este|I H J i|150539.5;lote|C, remanente oeste|M D a|45733.79;lote|C, remanente este|E F G B C|911170.81;afectada|Ruta 193|L I i J K l|37502.5;afectada|Ruta 193|D C B a|19727.4',rot=-42.93,wh=(1999,960),
col='A-L-I-H,q0-a1-A,H-E-F,M-a-B-G,M-D-C-E,O-K-J-H,l-K-D,i-J-C-B,a-D-K',
t='Francisco José Culligan',f='1946',y=1946,pr='Agrim. Luis A. Bulano (Vialidad Nacional)',o='Mensura de afectación vial, Ruta 193',l='Cuartel 1º; tramo San Andrés de Giles a Tte. Gral. Uriburu',sup=6283930,nm='Circ. II Parc. 36a',tipo='Afectación vial',obs='Hecho por Vialidad sobre la mensura de Ramón Guevara de 1909. La fracción A se dibuja por la poligonal medida, sin las sobras hasta el arroyo de Giles.')
p(86,'J 301 464,K 473 461,L 697 459,B 1190 454,A 1224 453,C 698 815,D 698 839,E 475 979,F 475 1002,I 301 1081,H 301 1129,R 323 1114,S 431 1014,G 442 1028,M 1063 689,N 1063 710,O 1336 498,P 1336 519,V 1066 1306,Q 1336 1306',
'J-K 84.89,K-L 112.36,L-A 271.25,B-A 16.96,H-J 344,H-I 24.76,F-K 280.17,E-F 12.38,D-L 198.04,D-C 12.38,C-B 314.85,D-A 335.85,E-C 139.13,F-D 139.13,G-F 23.82,S-G 10,S-E 31.12,H-F 108.42,R-G 70,I-S 70.71,M-O 171.75,N-P 171.75,N-M 12.26,O-P 12.26,V-M 626.5,Q-O 728.22,V-Q 138.39','D-A-L 36 08,D-C-B 126 08,F-E-C 126 08,J-H-F 53 52,O-P-N 125 22 56,J-I-S 61 59 48,I-S-E 171 52 12,V-Q-O 90',
'perimetro|Lotes A, B y C|J K L B A D F G R H I|80579.01;perimetro|Lote H|M O P Q V N|93737.6;lote|A (1063a)|J K E S I|25388.97;lote|B (1063b)|K L C E|25468.37;lote|C (1063c)|L B C|23606.17;lote|H (1063f)|N P Q V|92020.1;afectada|Ruta 7, frente al lote A|I S E F G R H|1470.7;afectada|Ruta 7, frente al lote B|E C D F|1391.3;afectada|Ruta 7, frente al lote C|C B A D|3253.5;afectada|Ruta 7, frente al lote H|M O P N|1717.5',rot=-61,wh=(2000,1652),col='J-K-L-B-A,H-R-G-F-D-A,S-E-C-B,J-I-H,K-E-F,L-C-D,M-N-V,O-P-Q',
t='José Rossi y Valli',f='sep. 1946',y=1946,pr=CT,o='Mensura de afectación vial, Ruta 7',l='Tramo San Andrés de Giles a Luján',sup=174316.61,nm='Circ. IX Parc. 1063a, 1063b, 1063c y 1063f',pd=[4709,4708,4503],tipo='Afectación vial')
p(88,'D 270 330,1 511 317,A 537 313,2 537 338,E 268 473,F 535 452,C 256 902,3 508 881,B 534 880,4 534 856','D-A 38.5,D-1 35.5,E-F 38.69,E-D 20.02,F-2 17,F-A 20,A-1 3,A-2 3,C-D 82.3,C-E 62.28,4-F 58,B-A 81,C-B 39.4,C-3 36.4,B-3 3,B-4 3','C-D-A 95 02 40,D-C-B 83 10,D-A-B 85 30,A-B-C 96 17 20',
'perimetro||D 1 2 F 4 3 C E|3155.291;lote|1 (1a)|D 1 2 F E|765.021;lote|2 (1b)|E F 4 3 C|2390.27;ochava|Ochava|1 A 2|4.486;ochava|Ochava|3 B 4|4.473',rot=85,col='D-1-A,A-2-F-4-B,C-3-B,C-E-D',
t='Marcos Teotino Casas',f='23 oct. 1946',y=1946,pr=CA,o='División en 2 lotes',l='Francia, Carlos Pellegrini y Bernardo de Irigoyen',sup=3164.25,nm='Circ. I Secc. B Mz. 115 Parc. 1a y 1b',tipo='División')
p(89,'B 141 262,1 325 262,C 346 262,2 346 279,G 160 553,F 76 553,E 99 846,H 184 846,3 366 844,D 388 843,4 388 821','B-C 28.65,G-B 40.75,F-G 11.68,H-G 41.236,E-F 41.25,E-H 11.68,H-3 25.32,E-D 40,H-B 81.986,D-C 82,4-2 76,3-D 3,4-D 3,1-C 3,2-C 3','F-E-D 94 09 50,E-D-C 86 04 20,E-F-G 86 00 59,G-B-C 86 00 50',
'perimetro||B 1 2 4 3 H E F G|2799.895;lote|2a (5c)|F G H E|479.625;lote|2b (5b)|B 1 2 4 3 H G|2320.27;ochava|Ochava|1 C 2|4.49;ochava|Ochava|3 D 4|4.49',rot=-5.6,col='B-1-C,E-H-3-D,D-4-2-C,H-G-B',
t='Alfredo Juan Messina y Carmela Messina de Laballe',f='26 nov. 1946',y=1946,pr=CA,o='División del lote 2 en 2 lotes',l='Belgrano, avenida España y Gral. Mitre',sup=2808.875,pd=[4998],nm='Circ. I Secc. A Mz. 72 Parc. 5b y 5c',tipo='División')
# 90: mismo campo y medidas que el 41, con la Ruta 8 y el bosquecillo separados
q=copy.deepcopy(PD[41]); q['polys']=[x for x in q['polys'] if x[0] in('perimetro','lote')]+[('afectada','Ruta 8',"E q230 q245 q1260 D C F K J r1460 r1260 r245 r230 r30 I".split(),61262.02),('afectada','Bosquecillo','F M L J K'.split(),20139.13)]
q['ficha']=dict(t='Juan Maguire',f='dic. 1946',y=1946,pr=CT,o='Mensura de afectación vial, Ruta 8',l='Cuartel 11º; tramo arroyo de la Cruz a San Antonio de Areco',sup=3979061.72,pd=[1000],nm='Circ. XII Parc. 1517b a 1517h y 1518a a 1518j',tipo='Afectación vial',obs='Hecho sobre el plano de subdivisión de Lucas Ordóñez (94-41-1946); repite sus medidas.')
q['de']=41; P[90]=q

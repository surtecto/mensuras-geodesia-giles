from leer import *; P,p=nuevo()
ca='Camino San Andrés de Giles a San Antonio de Areco'; RE='Agrim. Manuel I. Reyna'; DM='Dirección de Vialidad (matrícula 2823)'; ME='Méndez Hnos., Ruiz y Peláez'
fc=dict(y=1946,o='Desmembramiento para camino',l=ca,tipo='Afectación vial')
p(70,'C 230 637,B 230 812,F 546 219,G 547 392','C-F 1865.2,B-G 1865.2,B-C 94.6,G-F 94.65','C-B-G 39 20,B-C-F 140 40,C-F-G 39 21,B-G-F 140 39',
f'perimetro|Franja del camino|C F G B|111912;afectada|{ca}|C F G B|111912',rot=45,solo=1,
t='Guillermo Morgan y Mooney',f='ago. 1946',pr=DM,sup=111912,pd=[1178],nm='Circ. VI Parc. 592a',obs='El campo entero tiene 563 ha 25 a 94 ca según título; se dibuja la franja medida en el detalle.',**fc)
p(71,'D 148 543,C 532 542,F 543 647,E 155 650,A 165 795,B 557 786','D-C 32.104,E-F 32.5,A-B 33,E-D 9,A-E 11.8,A-D 20.8,F-C 9,B-F 11.58,B-C 20.58','A-D-C 87 12,D-A-B 92 18 30,A-B-C 85 10',
'perimetro||D C B A|671.83;lote|A (4a)|D C F E|289.92;lote|B (5a)|E F B A|381.91',rot=-10,col='A-E-D,B-F-C',
t='Rosa Pascuzzo de Ceraso y otros',f='31 ago. 1946',y=1946,pr=CA,o='División en 2 lotes',l='Calle Maipú, cerca de Sarmiento',sup=671.83,pd=[3639],nm='Circ. I Secc. A Mz. 45 Parc. 4a y 5a',tipo='División')
p(72,'D 144 480,E 261 480,w 483 480,C 508 480,u 508 504,H 518 701,B 527 844,G 283 842,A 167 841,F 274 703','D-E 13,E-w 24.9,D-C 40.9,w-C 3,C-u 3,w-u 4.384,u-H 22,F-E 25,G-F 15.767,G-E 40.767,F-H 27.709,B-H 15.9,B-C 40.9,A-G 13,G-B 27.7,A-B 40.7,A-D 40.7','A-D-C 85 50,D-A-B 94 28,A-B-C 85 50,D-C-B 93 52',
'perimetro||A D E w u H B G|1655.71;lote|1|D E F G A|528;lote|2|E w u H F|689.71;lote|3|F H B G|438;ochava|Ochava|w C u|4.49',rot=-8,col='D-E-w-C,B-H-u-C,A-G-B,E-F-G',
t=ME,f='29 ago. 1946',y=1946,pr=CA,o='División en 3 lotes',l='Esquina de Belgrano y Bernardo de Irigoyen',sup=1660.2,pd=[2702],nm='Circ. I Secc. A Mz. 65 Parc. 3a, 3b y 3c',tipo='División')
p(73,'A 99 458,B 101 308,C 334 370,D 461 264,G 461 555','A-B 31.29,B-C 49.69,C-D 34.32,G-D 60.6,A-G 77.7','B-A-G 106 29,A-B-C 73 31,B-C-D 125 01,C-D-G 51 30,A-G-D 73 31',
f'perimetro|Franja del camino|A B C D G|2725;afectada|{ca}|A B C D G|2725',solo=1,
t='Filomena Cantarella de Mónico',f='sep. 1946',pr=DM,sup=2725,pd=[4498],nm='Circ. II Parc. 118e',obs='El campo entero tiene 9 ha 87 a 38 ca según título; se dibuja la franja medida en el detalle.',**fc)
p(74,'D 320 492,C 320 512,E 330 508,B 320 606,I 357 606,A 320 780,H 345 783,G 357 772,F 469 683','A-B 352.57,B-I 74.5,G-I 345.25,A-H 49.69,H-G 34.32,C-D 27.7,C-E 17.9,E-D 25.65,B-C 215.51,A-D 595.78,D-F 500,G-F 300.5,E-F 474.35,H-F 334.82','A-B-I 90,B-I-G 90,B-A-H 106 29,A-H-G 125 01,H-G-I 128 30,D-E-C 77 10,E-C-D 64 20',
f'perimetro|118d|A B C D E F G H|97616;lote|Remanente|B C E F G I|70705;afectada|{ca}|A B I G H|26690;afectada|{ca} (triángulo norte)|C D E|221',col='A-B-C-D,D-E-F',
t='Pedro Giraud Billoud',f='ago. 1946',pr=DM,sup=97616,pd=[4496],nm='Circ. II Parc. 118d',**fc)
p(75,'D 80 770,C 278 770,B 509 771,A 557 771,M 443 541,I 478 494,F 412 321,E 407 327,G 429 321,H 435 349','D-C 272.7,C-B 303.38,C-A 371.68,B-A 68.3,B-M 310.81,I-A 381.97,M-I 83.49,C-M 365.07,C-I 448.56,D-E 752.53,E-F 7.56,D-F 760.09,F-G 23.36,G-H 36.57,E-H 48.7,H-I 227.09,G-I 263.66','B-A-I 73 31,A-B-M 106 29,B-M-I 128 19 30,M-I-A 51 40 30,E-F-G 121 22 30,F-E-H 93 29 30,F-G-H 110 16',
f'perimetro|118b y 118c|D C B A I H G F E|207030;lote|Lote 39, remanente|D C M I H E|139278.36;lote|Lote 40, remanente|C B M|44478.45;afectada|{ca}|A B M I|22688.55;afectada|{ca} (extremo norte)|E F G H|584.64',rot=0,col='D-C-B-A,C-M-I,D-E-F,G-H-I',
t='Celestino Freggiaro',f='sep. 1946',pr=DM,sup=207030,pd=[4757],nm='Circ. II Parc. 118b y 118c',**fc)
p(76,'A 141 823,B 141 516,C 325 516,D 325 744,E 325 767,F 325 823,G 278 823,H 262 823','A-B 2571.8,B-C 1791.53,A-F 1791.53,C-D 2059.48,C-F 2572,F-E 417.87,D-E 94.65,G-F 342.55,H-G 77.65,H-D 663.15,G-E 540.65','A-B-C 90,B-A-F 90,D-H-G 50 36,H-G-E 129 24,H-D-E 39 20,D-E-G 140 40',
f'perimetro|1792a|A B C D E F G H|4606026;lote|Remanente norte|A B C D H|;lote|Remanente sur|E F G|;afectada|{ca}|D E G H|36114',rot=45,col='C-D-E-F,A-H-G-F',
t='María Josefa Pérez de Morgan e hijos',f='sep. 1946',pr=DM,sup=4606026,pd=[1180],nm='Circ. XIV Parc. 1792a',**fc)
p(77,'D 79 612,E 201 565,F 286 572,G 286 837,A 79 837,C 79 785,B 79 802,I 121 837,H 138 837,J 86 788','C-J 21.12,J-H 435.85,B-I 336.45,B-C 78.18,I-H 92.2,A-B 218.9,C-D 954.92,A-D 1252,D-E 751,E-F 439,G-F 1472,H-G 816.1,A-G 1165,A-I 256.7','B-C-J 50 38,C-J-H 179 07,C-B-I 130 15,B-I-H 139 24,I-H-J 40 36',
f'perimetro|1807a|A B C D E F G H I|1630000;lote|Remanente norte|C D E F G H J|;lote|Remanente sur|A B I|;afectada|{ca}|B C J H I|23807',rot=-45,col='A-B-C-D,A-I-H-G',
t='Josefina Filomena Morgan de Kenny',f='ago. 1946',pr=DV,sup=1630000,pd=[1174],nm='Circ. XIV Parc. 1807a',obs='El lado B-I dice 386,45 m, pero con los demás lados, los ángulos, el ancho de 60 m y la superficie del propio plano da 336,45 m; se usó ese valor.',**fc)
p(78,'K 353 953,L 349 78,M 753 519,N 779 548,O 790 568,P 1012 799,R 987 799,I 1129 951,J 755 952,E 957 724,F 1026 800,G 1085 800,H 1365 804,D 1164 394,C 1365 520,A 1223 951,B 1366 952,1 1257 951.5,2 1289 951.5,3 1289 913,4 1257 913',
'K-L 1271.4,L-M 872.535,M-N 80.665,N-O 7.76,O-P 474.6,R-I 295.2,R-P 34.3,J-M 630.94,K-J 583.51,J-I 538.99,K-I 1122.5,E-F 150.3,F-G 88.9,G-H 407.067,G-A 295.2,A-B 209.65,B-H 216.8,H-C 407.4,B-C 624.2,D-C 344.6,E-D 562.15,1-2 46,3-4 46,1-4 55,2-3 55,2-B 116.9',
'L-K-J 90 46 20,K-L-M 41 58 40,M-J-I 90 46 20,J-M-N 41 58 40,J-I-R 47 15,E-D-C 90 05 30,D-C-H 122 30 50,D-E-F 105 25 40,E-F-G 133 06,F-G-H 180,A-G-H 47 06,G-A-B 132 45,A-B-H 89 13,G-H-B 90 47,2-1-4 90,1-2-3 90',
'perimetro|Sector sudoeste de la vía|K L M N O P R I J|727683.7;perimetro|Sector nordeste de la vía|E D C H B A G F|311875.65;lote|A (escuela, 867c)|1 2 3 4|2530;lote|B (867b)|A 1 4 3 2 B H G|64314.41;lote|C (867a)|E D C H G F|245031.24;lote|D (870a)|J M N O P R I|172719.95;lote|E (874a)|K L M J|554963.75',rot=48,wh=(2000,1081),col='K-J-I,A-1-2-B,B-H-C',
t=ME,f='17 sep. 1946',y=1946,pr=CA,o='División en 5 lotes',l='Junto a la estación Havy, a los dos lados del ferrocarril',sup=1039764.36,pd=[1062,1064],nm='Circ. VIII Parc. 867a, 867b, 867c, 870a y 874a',tipo='División')
p(79,'G 283 611,F 1279 600,E 1341 699,D 1446 754,C 1373 941,B 1369 1153,J 788 1152,A 616 1152,H 507 974,I 675 975','G-F 593.15,F-E 70.2,E-D 69,D-C 118.5,C-B 126.6,J-B 326.965,A-J 100.035,A-B 427,H-A 125,G-H 252,G-A 377,H-I 100.035,I-J 125','A-G-F 58 54 20,G-F-E 122 08,F-E-D 206 50,E-D-C 94 05,D-C-B 200 30 40,C-B-A 95 57 40,G-A-B 121 34 20',
'perimetro||G F E D C B J A H|179393.5;lote|1 (66a)|H I J A|10653.4;lote|2 (66b)|G F E D C B J I H|168740.1',rot=-37,wh=(2000,1623),col='A-H-G,A-J-B',
t='Armando Feliciano Alvis',f='20 sep. 1946',y=1946,pr=CA,o='División en 2 lotes',l='Camino general a San Antonio de Areco, frente al cementerio',sup=179393.5,pd=[308],nm='Circ. II Parc. 66a y 66b',tipo='División')
p(80,'C 434 197,D 1218 197,H 517 197,B 1050 1430,G 1085 1405,E 1132 1382,A 762 1640,F 768 1648','C-D 639.43,C-H 62.9,H-D 576.53,D-E 973.8,B-C 1127.12,G-H 1095.02,A-B 295,B-G 35,A-G 330,F-E 370.15,A-F 6.1','B-C-D 63 39 05,G-H-D 64 41,C-D-E 85 40 30,D-E-F 129 30 15,G-A-F 100 12 15,A-F-E 79 47 45',
'perimetro||C H D E F A B|355379.05;lote|1 (481i)|C H G B|50622;lote|2 (481j)|H D E F A G|304757.05',rot=46.1,wh=(1579,2000),col='C-H-D,A-B-G',
t='Elena Belson y Killimet',f='14 sep. 1946',y=1946,pr=RE,o='División en 2 lotes',l='Cuartel 4º; resto que dejó la Ruta 7 (94-42-1946)',sup=355379.05,pd=[1206],nm='Circ. V Parc. 481i y 481j',tipo='División')

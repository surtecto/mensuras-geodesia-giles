from leer import *; P,p=nuevo()
ca='Camino San Andrés de Giles a San Antonio de Areco'; G1='Tramo San Andrés de Giles a Carmen de Areco'; RE='Agrim. Manuel I. Reyna'
w1=[8.66]*6+[12.99,12.99,8.66]; w2=[8.66]*10
def fila(k,x0,y0,x1,y1,ws,yf): # linea de frentes con n+1 puntos
    o=[];s=0;T=sum(ws)
    for i in range(len(ws)+1): o.append(f'{k}{i} {x0+(x1-x0)*s/T:.1f} {y0+(y1-y0)*s/T:.1f}'); s+=ws[i] if i<len(ws) else 0
    return o
V=fila('a',588,638,1280,625,w1,0)+fila('b',595,990,1290,970,w1,0)+fila('c',596,1068,1296,1048,w2,0)+fila('d',603,1413,1303,1395,w2,0)
V+=['b0x 619 989','b0y 594 966','b9x 1266 971','b9y 1289.5 946','c0x 620 1067','c0y 597 1092','c10x 1272 1049','c10y 1297 1072']
S=[f'{k}{i}-{k}{i+1} {w}' for k in 'ab' for i,w in enumerate(w1)]+[f'{k}{i}-{k}{i+1} {w}' for k in 'cd' for i,w in enumerate(w2)]
S+=[f'a{i}-b{i} 43.3' for i in range(10)]+[f'c{i}-d{i} 43.3' for i in range(11)]+['a0-a9 86.6','b0-b9 86.6','c0-c10 86.6','d0-d10 86.6','b0-b0x 3','b0-b0y 3','b9-b9x 3','b9-b9y 3','c0-c0x 3','c0-c0y 3','c10-c10x 3','c10-c10y 3']
L=['perimetro|Fracción norte (Mz. 271)|a0 a9 b9y b9x b0x b0y|3740.78','perimetro|Fracción sur (Mz. 283)|c0y c0x c10x c10y d10 d0|3740.78']
nom=[1,2,3,4,5,6,7,9,10]
for i in range(9):
    A=[f'a{i}',f'a{i+1}']+(['b9y','b9x'] if i==8 else [f'b{i+1}'])+(['b0x','b0y'] if i==0 else [f'b{i}']); L.append(f"lote|{nom[i]} (Mz. 271 Parc. {11-i})|{' '.join(A)}|{370.478 if i in(0,8) else round(43.3*w1[i],3)}")
for i in range(10):
    A=(['c0y','c0x'] if i==0 else [f'c{i}'])+(['c10x','c10y'] if i==9 else [f'c{i+1}'])+[f'd{i+1}',f'd{i}']; L.append(f"lote|{20-i} (Mz. 283 Parc. {i+1})|{' '.join(A)}|{370.478 if i in(0,9) else 374.978}")
p(59,','.join(V),','.join(S),'b0-a0-a9 90,d0-c0-c10 90',';'.join(L),rot=-10,wh=(1546,2000),
col='a0-a1-a2-a3-a4-a5-a6-a7-a8-a9,b0-b0x-b1-b2-b3-b4-b5-b6-b7-b8-b9x-b9,c0-c0x-c1-c2-c3-c4-c5-c6-c7-c8-c9-c10x-c10,d0-d1-d2-d3-d4-d5-d6-d7-d8-d9-d10,a0-b0y-b0-c0-c0y-d0,a9-b9y-b9-c10-c10y-d10',
t='Pablo Gaggini',f='27 oct. 1945',y=1945,pr=RE,o='División en 19 lotes',l='A los dos lados de la calle J. S. Etcheverry, entre Rawson y la avenida 25 de Mayo',sup=7499.56,pd=[3798,3799],nm='Circ. I Secc. C Mz. 271 Parc. 3 a 11 y Mz. 283 Parc. 1 a 10',tipo='División',obs='El plano no da el ancho de la calle Etcheverry; las dos fracciones se ubican cada una con su manzana.')
p(60,'A 1168 193,B 337 189,C 340 274,D 305 385,E 305 615,q 342.5 189,r 345.5 274,s 310.5 385,v 310.5 615,F 781 611,P 1046 608,G 795 953,g 795 951,O 1060 950,I 1310 949,J 1310 950.6,H 1575 962,a 1211 385,b 1226 512,c 1267 511,d 1291 568,e 1335 575,f 1381 680',
'A-B 2487.9,q-A 2471.4,B-q 16.5,B-C 254.5,q-r 254.5,C-D 334.6,r-s 334.6,D-E 689.2,s-v 689.2,E-v 16.5,E-F 1416.45,v-F 1399.95,F-P 800,G-F 1010,g-F 1004,g-G 6,P-O 1004.6,g-O 800,O-I 732.5,g-I 1532.5,I-J 4.8,G-H 2245.4,J-H 712.9,A-a 577.6,a-b 380.25,b-c 126.7,c-d 184.75,d-e 135.3,e-f 329.5,f-H 975.4',
'B-A-a 102 48 40,A-a-b 172 21 40,a-b-c 94 34,b-c-d 110 49 20,c-d-e 120 57,e-f-H 171 30,f-H-J 58 40 20,A-q-r 88 26,q-r-s 160 08,r-s-v 161 40,s-v-F 90 04 40,E-F-g 92 46,F-g-O 92 48 40,P-O-I 92 48 30,F-P-O 92 45 50',
'perimetro||A B C D E F G J H f e d c b a|5425706;lote|A (512b)|g F P O|802497.26;lote|B (512a)|A q r s v F P O I J H f e d c b a|4593841;afectada|Camino (oeste)|B q r s v E D C|21091.95;afectada|Camino (sur)|g I J G|8275.5',rot=-59.3,col='A-q-B,E-v-F-P,G-J-H,g-O-I,F-g-G',wh=(1999,1090),
t='Carmen Estela Morgan',f='8 sep. 1946',y=1946,pr=CA,o='División en 2 lotes',l='Contra la cañada de la Cruz, límite con Luján',sup=5457864.55,pd=[1170],nm='Circ. IV Parc. 512a y 512b',tipo='División',obs='Se dibuja la poligonal medida; el plano suma 6 ha 15 a entre la poligonal y la cañada.')
p(61,'G 306 724,A 379 724,B 402 724,H 628 734,M 306 930,K 407 934,D 614 936,F 627 937,E 627 921,C 637 937,I 1540 757,J 1536 950','A-B 92.19,B-C 1287.75,A-D 1289.21,D-C 91.1,D-F 67.5,F-C 23.6,E-F 20.49,E-C 31.1,B-E 1256.65,G-A 279.8,B-H 960.29,G-H 1332.28,M-G 861.25,M-K 419,K-D 835.5,K-F 903,G-I 5066.8,K-J 4677.5,J-I 803.3','D-A-B 40 36,A-B-C 139 24,A-D-C 138 48,B-C-D 41 12',
f'perimetro|1ª fracción (34a)|G H F K M|1124934;perimetro|2ª fracción (35a), hasta la línea I-J|H I J F|;lote|Remanente oeste (34a)|G A D K M|;lote|Remanente este (34a)|B H E|;afectada|{ca}|A B E F D|77067.04;afectada|{ca} (35a)|E C F|241.76',rot=-45,col='G-A-B-H-I,M-K-D-F-C-J,B-E-C,H-E-F',wh=(2000,1594),
t='José Esteban Pichetto',f='ago. 1946',y=1946,pr='Dirección de Vialidad (matrícula 2823)',o='Desmembramiento para camino',l=ca,sup=4378454,pd=[1394],nm='Circ. II Parc. 34a y 35a',tipo='Afectación vial',obs='La segunda fracción llega hasta el arroyo de Giles; acá se corta en la línea I-J que da el plano.')
p(62,'C 163 250,D 187 254,B 165 346,F 588 550,G 588 655,E 588 333','C-D 15.56,C-B 67.79,D-F 347.76,B-G 368.05,F-G 77.19,D-E 277.13,E-F 159.4','C-D-F 153 25,C-B-G 128 51,D-F-G 128 59,F-G-B 51 01',
f'perimetro|Franja del camino|B C D F G|21991;lote|Remanente norte|D E F|;afectada|{ca}|B C D F G|21991',rot=-45,col='C-D-E,E-F-G',solo=1,
t='Gabriel García Eugui',f='ago. 1946',y=1946,pr=DV,o='Desmembramiento para camino',l=ca,sup=21991,pd=[1453],nm='Circ. II Parc. 89a',tipo='Afectación vial',obs='El campo entero tiene 15 ha 9 a 5 ca según título; el remanente sur no tiene medidas en el plano.')
p(63,'A 368 170,S 600 169,N 835 168,D 1070 168,B 353 1457,R 584 1458,M 818 1458,C 1056 1457','A-S 482,S-N 482,N-D 482,B-R 482,R-M 482,M-C 482,A-D 1446,B-C 1446,A-B 2655.6,S-R 2655.6,N-M 2655.6,D-C 2655.6','B-A-D 90 30,A-D-C 89 30,A-B-C 89 30',
'perimetro||A D C B|3839998;lote|A (291a)|A S R B|1279999.33;lote|B (291b)|S N M R|1279999.33;lote|C (291c)|N D C M|1279999.33',rot=-42.8,col='A-S-N-D,B-R-M-C',wh=(2000,1639),
t='Lucía y Federico Eugenio Gahan y Morgan y María Inés Gahan y Morgan de Hogg',f='18 jul. 1946',y=1946,pr='Agrim. Jorge H. Duarte',o='Mensura y división de condominio en 3 lotes',l='Cuartel 3º, sobre la Ruta 8',sup=3839998,pd=[1171],nm='Circ. IV Parc. 291a, 291b y 291c',tipo='División')
p(64,'A 518 662,B 1044 659,C 1074 659,D 1102 659,E 1136 658,L 516 1144,K 1552 1136,J 1581 1135,I 1611 1135,H 1648 1135','A-B 811.42,B-C 43.78,C-D 43.78,D-E 58.38,A-L 737.16,L-K 1600.41,K-J 43.78,J-I 43.78,I-H 58.38,B-K 1077.36,C-J 1077.36,D-I 1077.36,E-H 1077.36','B-A-L 90 20,A-L-K 89 40',
'perimetro|503|A C J L|921213.2;perimetro|Remanente (faja norte)|D E H I|43548.32;lote|Restante|A B K L|888892.4;afectada|Ruta 7, faja sur|B C J K|32320.8;existente|Ruta 7, camino existente|C D I J|32320.8;afectada|Ruta 7, faja norte|D E H I|43094.4',rot=44.6,col='A-B-C-D-E,L-K-J-I-H',wh=(2000,1623),
t='Juan Inda',f='sep. 1946',y=1946,pr=CT,o='Mensura de afectación vial, Ruta 7',l=G1,sup=964761.52,nm='Circ. V Parc. 503',tipo='Afectación vial')
p(65,'A 170 525,B 432 525,C 424 663,D 163 661','A-B 81.9,B-C 43.5,D-C 81.9,A-D 43.5','B-A-D 93 40,A-B-C 86 20,A-D-C 86 20','perimetro||A B C D|3555.36',rot=75,
t='Francisco Antonio Paulino',f='5 abr. 1946',y=1946,pr=RE,o='Plano por posesión treintañal',l='Cuartel 1º; calle vecinal, a 205 m del camino a Luján',sup=3555.36,nm='Circ. I Secc. D Qta. 12 Parc. 13',tipo='Otra')
p(66,'A 264 1214,E 316 1214,D 1054 1206,C 748 772,B 725 741','A-B 557.3,E-C 522.23,A-E 42.18,E-D 628.92,A-D 671,B-C 30.48,C-D 454.52,B-D 485','A-B-D 79 46,B-A-D 45 20,A-D-B 54 54',
'perimetro|481b|A B C D E|133193.5;lote|Restante|E C D|117000.55;afectada|Ruta 7|A B C E|16192.95',rot=-62,col='A-E-D,B-C-D',wh=(2000,1564),
t='Pedro Cloke',f='1946',y=1946,pr=MA,o='Mensura de afectación vial, Ruta 7',l='Cuartel 4º; '+G1,sup=133193.5,pd=[4171],nm='Circ. V Parc. 481b',tipo='Afectación vial',obs='Misma parcela que el plano 94-50-1946; este afecta una franja de 30 m.')
p(67,'B 490 1276,C 977 1275,D 960 1490,A 475 1491','B-C 81.9,C-D 38.2,A-D 81.9,B-A 38.2','A-B-C 93 40,B-C-D 86 20,B-A-D 86 20','perimetro||B C D A|3122.18',rot=75,wh=(1473,2000),
t='Ignacio Morales',f='4 abr. 1946',y=1946,pr=RE,o='Plano por posesión treintañal',l='Cuartel 1º; fondo del terreno de Paulino (94-65-1946)',sup=3122.18,nm='Circ. I Secc. D Qta. 12 Parc. 13a',tipo='Otra')
p(68,'F 303 351,H 444 351,E 506 352,C 492 822,I 432 822,B 290 820','F-H 119.666,H-E 48.574,F-B 494.08,H-I 494.19,E-C 494.27,B-I 119.666,I-C 48.574,B-C 168.24,F-E 168.24','B-F-H 90 53 50,F-B-I 89 10,H-E-C 89 06 10',
'perimetro||F E C B|83129.66;lote|A (1001c)|H E C I|24004.2;lote|B (1001d)|F H I B|59125.46',rot=25,col='F-H-E,B-I-C',
t='Eduardo Pagano',f='8 ago. 1946',y=1946,pr=CA,o='División del lote 1a en 2 lotes',l='Rural, sobre camino; linda con Alberto Espil',sup=83129.66,pd=[315],nm='Circ. IX Parc. 1001c y 1001d',tipo='División')
p(69,'A 176 378,G 389 380,D 477 381,F 169 734,H 380 735,E 468 738','A-G 119.666,G-D 48.574,A-F 200.62,G-H 200.62,D-E 200.62,F-H 119.666,H-E 48.574,A-D 168.24,F-E 168.24','F-A-G 90 53 50,A-F-H 89 10',
'perimetro||A D E F|33748;lote|A (1001e)|G D E H|9743.8;lote|B (1001f)|A G H F|24004.2',rot=25,col='A-G-D,F-H-E',
t='Alberto Espil',f='8 ago. 1946',y=1946,pr=CA,o='División del lote 1b en 2 lotes',l='Rural, detrás del lote 1a de Pagano (94-68-1946)',sup=33748,pd=[4822],nm='Circ. IX Parc. 1001e y 1001f',tipo='División')

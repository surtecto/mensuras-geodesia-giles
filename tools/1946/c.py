from leer import *; P,p=nuevo()
p(23,'A 426 506,B 507 505,C 1136 499,D 1847 1261,E 511 1267,F 429 1267','A-B 40,B-C 1155.9,A-C 1195.9,F-A 368.7,E-B 368.7,D-C 494.1,F-E 40,E-D 1485.2,F-D 1525.2','B-A-F 90,A-F-E 90',
'perimetro||A B C D E F|499624;lote|Restante|B C D E|484876;afectada|Ruta 7|A B E F|14748',rot=55.7,col='A-B-C,F-E-D',wh=(2000,1749),
t='Aquiles Paglieri',f='jul. 1946',y=1946,pr=CT,o='Mensura de afectación vial, Ruta 7',l='Cuartel 7º; tramo San Andrés de Giles a Carmen de Areco, entre la ruta y el ferrocarril',sup=499624,nm='Parc. 880a',tipo='Afectación vial')
p(24,'A 110 444,u 110 459,w 126 444,B 379 444,C 390 714,D 119 714,E 386 648,F 117 650','A-B 41.15,w-B 38.74,A-w 2.41,A-u 2.33,B-C 41.7,A-D 41.7,D-C 41.8,u-F 29.17,F-D 10.2,E-C 10.206,B-E 31.494,F-E 41.64','B-A-D 88 10,A-B-C 92 44 30,B-C-D 87 15 30,A-D-C 91 50',
'perimetro||u w B C D|1724.83;lote|A (1a)|u w B E F|1299.5;lote|B (1b)|F E C D|425.33',rot=-10,col='A-u-F-D,A-w-B,B-E-C',
t='Joaquín García Benítez',f='4 may. 1946',y=1946,pr='Ing. Julio César Juanilla Gogna',o='División del lote 9',l='Esquina de Rawson e Ituzaingó',sup=1727.64,pd=[4044,4045],nm='Circ. I Secc. C Mz. 265 Parc. 1a y 1b',tipo='División')
p(25,'C 652 789,B 1126 787,T 1113 432,Q 675 406,D 653 738','C-B 1332,B-T 972.5,Q-T 1189,C-D 142,D-Q 988','C-B-T 89 12 20,B-C-D 82 55 40,B-T-Q 97 52',
'perimetro|Fracción dentro de San Andrés de Giles|C Q T B|1317109.61',rot=45,col='C-D-Q',wh=(2000,863),
t='Caracoche Hermanos (sociedad)',f='may. 1946',y=1946,pr='Ing. José Luis Burgueño',o='Mensura de campo en dos partidos',l='Arroyo Vagues y Ruta 8; camino de la Ruta 8 a la estación Vagues',sup=1317109.61,nm='Circ. VII Parc. 671',tipo='Otra',obs='El campo entero mide 225 ha 0 a 54 ca, repartidas entre San Antonio de Areco y Giles (también es el plano 95-28-46). Acá va solo la parte de Giles.')
B={'A':(225,86.6,81.6,'315 464 546 459 566 670 336 676',7018.776),'B':(226,81.6,81.6,'579 459 789 457 812 668 602 670',6612.476),'C':(227,81.6,81.6,'824 457 1036 455 1058 666 848 668',6612.476),'D':(228,81.6,81.6,'1068 455 1289 453 1313 664 1092 666',6612.476),
'E':(231,86.6,86.6,'343 718 571 713 595 937 366 940',7450.876),'F':(232,81.6,86.6,'604 712 820 710 844 934 628 937',7018.776),'G':(233,81.6,86.6,'854 709 1067 707 1090 933 879 935',7018.776),'H':(234,81.6,86.6,'1099 706 1318 703 1342 929 1126 932',7018.776),
'I':(239,86.6,81.6,'371 976 599 973 621 1187 394 1190',7018.776),'J':(240,81.6,81.6,'630 972 846 970 868 1182 655 1187',6612.476)}
V=[];L=[];AN=[];PO=[];CO=[]
for k,(mz,a,b,px,s) in B.items():
    q=list(map(int,px.split())); q=[(q[i],q[i+1]) for i in(0,2,4,6)]
    c=[k+str(i) for i in range(1,5)]; V+=[f'{c[i]} {q[i][0]} {q[i][1]}' for i in range(4)]; ring=[]
    for i in range(4):
        j=(i+1)%4; l=(a,b)[i%2]; f=3/l; x,y=c[i]+'p',c[j]+'q'
        V+=[f'{x} {q[i][0]+f*(q[j][0]-q[i][0]):.1f} {q[i][1]+f*(q[j][1]-q[i][1]):.1f}',f'{y} {q[j][0]-f*(q[j][0]-q[i][0]):.1f} {q[j][1]-f*(q[j][1]-q[i][1]):.1f}']
        L+=[f'{c[i]}-{c[j]} {l}',f'{c[i]}-{x} 3',f'{y}-{c[j]} 3']; CO.append(f'{c[i]}-{x}-{y}-{c[j]}'); ring+=[x,y]
    AN+=[f'{c[3]}-{c[0]}-{c[1]} 84 44',f'{c[0]}-{c[1]}-{c[2]} 95 16']; PO.append(f'perimetro|{k} (Mz. {mz})|{" ".join(ring)}|{s}')
for r in('ABCD','EFGH','IJ'):
    for a,b in zip(r,r[1:]): L+=[f'{a}2-{b}1 14',f'{a}3-{b}4 14']
for a,b in('AE','BF','CG','DH','EI','FJ'): L+=[f'{a}4-{b}1 14']
p(26,','.join(V),','.join(L),','.join(AN),';'.join(PO),rot=-10,col=','.join(CO),wh=(1999,1675),
t='Ángela Custodia Biasco',f='28 may. 1946',y=1946,pr=CA,o='Mensura de diez manzanas',l='Entre Avellaneda, San Andrés, Manuel Quintana y Leandro Alem',sup=68993.88,pd=[2076,2079,2083,2082],nm='Circ. I Secc. C Mz. 225 a 228, 231 a 234, 239 y 240',tipo='División')
p(27,'G 84 472,H 106 471,I 548 473,L 548 631,K 222 631,J 196 631','G-H 24.73,G-I 429.12,L-I 144.75,J-K 24.73,J-L 325.07,G-J 179,H-K 179','H-G-J 53 58,G-J-K 126 02,G-I-L 90 30,I-L-J 89 30',
'perimetro||G H I L K J|54586.53;lote|Restante|H I L K|51006.53;afectada|Ruta 7|G H K J|3580',rot=47,col='G-H-I,J-K-L',
t='Berta Aurora Troia y Viero',f='ago. 1946',y=1946,pr=CT,o='Mensura de afectación vial, Ruta 7',l='Lote 5; tramo Luján a San Andrés de Giles',sup=54586.53,nm='Circ. IX Parc. 1057b',tipo='Afectación vial')
p(30,'A 364 1217,B 362 878,C 1649 870,D 1657 1210,b 793 876,c 1221 872,a 795 1213,e 1226 1212','A-B 452.485,B-C 1724.7,A-D 1729.7,D-C 452.485,B-b 575.733,b-c 575.733,c-C 573.234,A-a 575.733,a-e 575.733,e-D 578.234,a-b 452.485,e-c 452.485','B-A-D 90,A-B-C 90,B-C-D 90 38,A-D-C 89 22',
'perimetro||A B C D|781532.09;lote|3 (956a)|A B b a|260510.55;lote|2 (956b)|a b c e|260510.55;lote|1 (956c)|e c C D|260510.99',rot=-61,col='A-a-e-D,B-b-c-C',wh=(1988,1864),
t='Feliciana Rosa, María y Petrona Montoto y Rodríguez',f='24 may. 1946',y=1946,pr='Agrim. Manuel I. Reyna',o='División del campo en 3 lotes',l='Cuartel 8º, en el límite con el partido de Luján',sup=781532.09,nm='Circ. IX Parc. 956a, 956b y 956c',tipo='División')
p(31,'A 267 347,G 398 347,F 544 347,E 494 831,H 407 831,D 312 831,C 314 522,B 264 520','A-G 11.38,G-F 12.42,A-F 23.8,B-A 14.7,B-C 4.15,D-C 26.1,D-H 8.15,H-E 7.4,D-E 15.55,E-F 41.2,H-G 41','C-D-H 89 41,H-E-F 96 36 30,E-F-G 83 44',
'perimetro||A G F E H D C B|788.36;lote|1 (8a)|H E F G|406.02;lote|2 (7a)|A B C D H G|382.35',rot=80,col='A-G-F,D-H-E',
t='Bernardo Francisco Garros',f='17 jun. 1946',y=1946,pr=CA,o='División en 2 lotes',l='Chacabuco, a 27,70 m de Rawson',sup=788.36,pd=[2887,2888],nm='Circ. I Secc. B Mz. 146 Parc. 7a y 8a',tipo='División')
p(32,'A 384 1256,G 597 1254,v 1331 1252,B 1410 1250,w 1414 1177,M 1450 724,N 1457 604,C 1478 337,D 690 337,Q 682 512,E 677 600,F 415 605,H 617 752,I 671 752,J 674 714,K 736 712,L 737 678,S 739 600,P 1014 530,O 1012 583',
'A-G 8.3,G-B 32.55,A-B 40.85,G-v 29.55,B-M 21,w-M 18,M-N 4.9,N-C 10.6,B-C 36.5,D-C 31.7,Q-D 6.95,E-Q 3.55,F-E 10.35,E-S 2.65,L-S 3.25,L-M 28.455,O-N 17.835,Q-P 13.15,O-P 2.15,A-F 26.05,G-H 19.9,H-I 2,J-K 2.7','B-A-F 86 55,A-F-E 93 50 30,B-C-D 85 10,B-G-H 93 05,A-B-C 94 50,D-Q-P 89 41 35,C-N-O 91 40 20',
'perimetro||A v w M N C D Q E F|1394.3;lote|1 (4a)|A G H I J K L S E F|238.75;lote|2 (3c)|G v w M L K J I H|708.03;lote|3 (3b)|M N O P Q E S L|167.51;lote|4 (3a)|N C D Q P O|280',rot=80,col='A-G-v-B,B-w-M-N-C,D-Q-E-J-I,S-L-K',wh=(2000,1653),
t='José Luis Orden',f='14 jun. 1946',y=1946,pr=CA,o='División en 4 lotes',l='Esquina de Felipe Espil y Avellaneda',sup=1398.78,pd=[2859],nm='Circ. I Secc. A Mz. 95 Parc. 3a, 3b, 3c y 4a',tipo='División')
p(33,'A 352 1363,B 1184 1358,C 1002 656,D 364 771','A-B 675.35,B-C 587,D-C 527.85,A-D 481.7','B-A-D 87 53 10,A-B-C 76 28 20,B-C-D 93 47 30,A-D-C 101 51',
'perimetro|654b|A B C D|317104',rot=-60,col='',wh=(1999,1633),
t='Brígida Scully',f='15 jun. 1946',y=1946,pr='Ing. Miguel P. Moreno',o='Mensura de parte de la propiedad',l='Cuartel 6º, junto al camino de Solís a Azcuénaga',sup=317104,pd=[1591],nm='Circ. VII Parc. 654a y 654b',tipo='División',obs='El remanente según título es de 269 ha 88 a 84 ca (654a); no fue medido en este plano.')
p(34,'E 152 274,D 152 291,H 347 432,I 347 448,F 152 232,G 348 231,J 346 746,A 130 747,B 130 672,C 152 672','E-H 1762.3,D-I 1762.1,E-D 77.65,I-H 77.55,F-E 342.56,F-G 1368,H-G 1473.85,J-I 2117.6,A-J 1517,A-B 543,B-C 152,C-D 2722.8,C-F 3143,J-G 3669','D-E-H 50 36,E-H-I 129 18,E-D-I 129 24,D-I-H 50 42',
'perimetro|Lote 9 (1805a)|A B C D E F G H I J|5065000;lote|Remanente norte|E F G H|;lote|Remanente sur|A B C D I J|;afectada|Camino San Andrés de Giles a San Antonio de Areco|D E H I|105732',rot=-45,col='C-D-E-F,J-I-H-G',
t='Pedro Manuel Fernández Montes y Fernández',f='19 jun. 1946',y=1946,pr=DV,o='Desmembramiento para camino',l='Camino San Andrés de Giles a San Antonio de Areco',sup=5065000,pd=[1172],nm='Circ. XIV Parc. 1805a',tipo='Afectación vial')

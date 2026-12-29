from leer import *; import math; P,p=nuevo()
from t1948.a import pxs,ent,pol,az
def lados(pg):
    S=set()
    for q in pg.split(';'):
        v=q.split('|')[2].split(); S|={'-'.join(sorted(t)) for t in zip(v,v[1:]+v[:1])}
    return ','.join(sorted(S))
JG='Ing. Civil Julio César Juanilla Gogna'; ov='Agrim. Oscar V. Caminos'
MOD='Desmembración para el camino San Andrés de Giles - San Antonio de Areco'
# 64: lote de croquis (px) con el detalle medido
W=dict(P=(0,0),A=(298.64,0),M=pol((0,0),215.18,107),C=(344.84,-5.95),B=(344.84,38.31)); q=lambda x,o:(298.64+x,-o); W['r1']=q(20,1.6); W['r2']=q(35.91,4.1)
def ar_(h):
    c=[W['M'],(344.84,h),W['C'],W['r2'],W['r1'],W['A'],W['P']]; return abs(sum(x[0]*y[1]-y[0]*x[1] for x,y in zip(c,c[1:]+c[:1])))/2
lo,hi=40,900
for _ in range(60): h=(lo+hi)/2; lo,hi=(h,hi) if ar_(h)<106743 else (lo,h)
W['N']=(344.84,h); print('64 M-N',math.dist(W['M'],W['N']),'N-C',h)
p(64,pxs(W),'A-B 60.01,B-C 44.26,A-P 298.64,P-M 215.18,A-r1 20.06,r1-r2 16.1,r2-C 10.46','A-B-C 50 20',
'perimetro|Lote 21|M N B C r2 r1 A P|106743;afectada|Camino|A B C r2 r1|1003.4;lote|Remanente|M N B A P|105739.6',rot=31,col='',wh=None,
t='José Petit y Troille',f='26 abr. 1948',y=1948,pr='Agrim. Julián Ruiz (Dirección de Vialidad de Buenos Aires)',o=MOD,l='Camino de Mercedes a San Antonio de Areco y camino federal a Mendoza, lote 21',sup=106743,pd=[4495],nm='Circ. II Parc. 179g',tipo='Afectación vial',obs='Se mide el lote 21, afectado; los lotes 20 y 29 del mismo dueño no se midieron. El plano mide la franja y dos lados del lote (298,64 y 215,18 m); los otros dos salen de la superficie y del croquis.')
p(65,'A 504 1284,H 718 1284,B 1015 1284,F 455 901,G 667 898,E 575 900,I 574 738,D 574 728,J 895 738,C 893 728','A-H 10,H-B 11.3,A-F 18.6,F-E 5.75,E-G 4.25,H-G 18.26,E-I 7.025,I-D 0.626,D-C 14.81,I-J 14.875,J-C 0.63,B-J 25.52','F-A-H 97 48 40,A-F-G 83 41 30,F-G-H 96 12 30,A-H-G 82 17 20,H-B-J 82 33 10,E-I-J 89 40,I-J-B 96 17 50',
'perimetro||A H B J C D I E F|502.4363;lote|B1 (8a)|B J I E G H|313.2125;lote|B2 (8b)|A H G E F|179.93;existente|Excedente|I J C D|9.2938',rot=-12,col='A-H-B,F-E-G,E-I-D,B-J-C',wh=(1120,1999),
t='Ángel Antonio Ferretti',f='7 nov. 1949',y=1949,pr=ov,o='Subdivisión del lote B',l='Saavedra a 19,15 m de Maipú',sup=502.4363,pd=[4260],nm='Circ. I Secc. A Mz. 25 Parc. 8a y 8b',tipo='División',obs='El archivo es de 1948 y la mensura lleva fecha de 1949.')
p(66,'C 243 297,D 486 296,A 486 539,B 243 540','C-D 41.5,A-D 42,A-B 41.5,B-C 42','A-B-C 90,D-A-B 90','perimetro|2a|A B C D|1743',rot=50,wh=(690,990),
t='Martín Isa y Elías Isa',f='25 ago. 1948',y=1948,pr='Agrim. Walter A. Ogando',o='Mensura por posesión treintañal',l='Bernardo de Irigoyen y Rawson',sup=1743,nm='Circ. I Secc. B Mz. 152 Parc. 2a',tipo='Otra')
p(67,'A 821 1172,J 1298 1170,B 1637 1168,D 805 404,C 1610 393,E 806 504,F 1612 492,G 807 564,H 1272 566,I 1298 890','A-J 16.9,J-B 12.15,A-G 21.8,G-E 2.162,E-D 3.588,D-C 29.15,E-F 29.136,F-C 3.588,B-F 24.212,G-H 16.9,H-I 11,I-J 10.7','G-A-J 91 52,A-G-H 87 44 45',
'perimetro||A J B F C D E G|805.06;lote|1 (4b)|G H I J A|371.5377;lote|2 (4a)|E F B J I H G|328.9623;existente|Excedente|D C F E|104.56',rot=-12,col='A-J-B,A-G-E-D,B-F-C',wh=(2000,1758),
t='Bernardo Marino',f='30 abr. 1948',y=1948,pr=ov,o='División en 2 lotes',l='Sarmiento a 31,20 m de avenida España',sup=805.06,pd=[2257],nm='Circ. I Secc. A Mz. 36 Parc. 4a y 4b',tipo='División')
p(68,'A 231 844,D 266 603,E 1116 604,H 1075 839,F 1305 605,G 1265 838,C 1649 605,B 1797 834','D-E 79,E-F 17.912,F-C 32.088,A-H 78.5,H-G 17.912,G-B 49.788,A-D 22.6,H-E 22.7,G-F 22.702,B-C 26.35','A-D-E 98 25 20,D-A-H 81 36 40,B-C-F 121 48 40,C-B-G 58 10 50',
'perimetro||A D E F C B G H|3078.935;lote|1 (7a)|A D E H|1761.48;lote|2 (7b)|G F C B|916.59;afectada|Canal de rectificación del arroyo de Giles|E F G H|400.865',rot=-12,col='D-E-F-C,A-H-G-B',wh=(2000,1690),
t='Luis Parodi',f='30 abr. 1948',y=1948,pr=ov,o='División en 2 lotes, separados por el canal del arroyo',l='Sobre el arroyo de Giles, a 115,20 m de la vía',sup=3078.935,pd=[2059],nm='Circ. I Secc. D Qta. 3 Parc. 7a y 7b',tipo='División')
p(69,"a 516 282,b 528 313,c 459 527,d 477 537,e 531 567,f 610 532,g 962 1472,h 255 1475",'h-c 666.02,c-a 170.6,a-b 23.23,d-b 155.34,b-f 160.27,h-g 483.36,c-d 13.24,d-e 42.66,e-f 57.41','c-h-g 78 17 30,f-g-h 68 21 20,h-c-e 71 03 10,b-f-e 93 55 10,d-e-f 124 29 30',
'perimetro||a b f g h c|197901.4;lote|A (655b)|b f e d|7722.5195;lote|B (655a)|c d e f g h|188137.3;existente|Excedente sobre el camino|a b d c|2041.5805',rot=-61,col='h-c-a,a-b-f,c-d-e',wh=(2000,1687),
t='Brígida Scully',f='24 ago. 1948',y=1948,pr='Ing. Civil Héctor J. Franco',o='División en 2 fracciones',l='Camino de Solís a Azcuénaga, cuartel 6º',sup=197901.4,pd=[4967],nm='Circ. VII Parc. 655a y 655b',tipo='División')
p(70,'B 368 481,e 866 483,f 1328 484,C 1784 485,A 370 1068,h 870 1060,g 1331 1055,D 1786 1047','B-e 1128.405,e-f 1048.394,f-C 1034.031,A-B 1327.5,h-e 1307.844,g-f 1289.546,D-C 1271.5,A-h 1128.287,h-g 1048.287,g-D 1033.926','A-B-e 89 10,f-C-D 90 50,B-A-h 89 50,g-D-C 90 10',
'perimetro||A B e f C D g h|4172028;lote|1 (1896a)|A B e h|1486668;lote|2 (1896b)|h e f g|1361400;lote|3 (1896c)|g f C D|1323960',rot=-59,col='B-e-f-C,A-h-g-D',wh=(2000,1390),
t='Lilian Eusebia, María Elena Rosario, Catalina Ana, Margarita Josefina y Lucía Dowling y Kiernan',f='7 may. 1947',y=1947,pr='Agrim. Manuel I. Reyna',o='División en 3 lotes',l='Cuartel 14',sup=4172028,pd=[553],nm='Circ. XV Parc. 1896a, 1896b y 1896c',tipo='División')
# 71 en metros: base de cerco sobre el camino en x
V={}; T=[0,145.982,321.146,550.973,708.401,873.661,1043.35]
for i,x in enumerate(T): V[f't{i}']=(x,0)
dn=lambda q,d,g=-88.935:pol(q,d,g)
V['2']=dn(V['t0'],393.8); V['11']=pol(V['2'],145.986,.434); V['12']=pol(V['2'],244.675,.434); V['3']=pol(V['2'],281.15,.434)
V['14']=dn(V['t2'],243.561); V['17']=dn(V['t3'],243.561); V['13']=(V['17'][0]-306.302,V['17'][1])
V['33']=dn(V['3'],38.52); V['18']=dn(V['17'],188.579); V['21']=dn(V['33'],217.861); V['26']=dn(V['18'],217.861)
V['4']=dn(V['21'],207.619); V['22']=dn(V['26'],207.239); V['5']=pol(V['22'],100.679,.1); V['6']=pol(V['5'],380.8,91.065)
V['32']=dn(V['t3'],374.62); V['25']=dn(V['t4'],374.62); V['24']=dn(V['t4'],338.719,-88.803); V['29']=dn(V['t5'],338.719,-88.803); V['24b']=dn(V['t6'],338.719,-88.803)
V['23']=dn(V['24'],167.257,-88.803); V['7']=dn(V['24b'],166.981,-88.803)
V['25']=(V['24'][0]+(V['23'][0]-V['24'][0])*.2147,V['24'][1]+(V['23'][1]-V['24'][1])*.2147)
V['c1']=(281.146,0); V['c2']=(651.556,0); V['n0']=(0,11.5); V['n1']=(281.146,11.68); V['n1b']=(281.146,11.06); V['n2']=(651.556,11.32); V['n3']=(1043.35,8.73)
d=lambda a,b:round(math.dist(V[a],V[b]),2)
print('71: 12-13',d('12','13'),150.08,'33-18',d('33','18'),269.887,'21-26',d('21','26'),'4-22',d('4','22'),269.821,'32-25',d('32','25'),158.3,'6-23',d('6','23'),58.25,'25-23',d('25','23'),131.36,'23-7',d('23','7'),336.97)
pg='perimetro||t0 t1 c1 t2 t3 c2 t4 t5 t6 24b 7 23 6 5 22 4 21 33 3 12 11 2|626471.52;lote|11 (713c)|t0 t1 11 2|57465.61;lote|10 (713d)|t1 c1 t2 14 13 12 11|57465.61;lote|9 (714a)|t2 t3 17 14|55965.61;lote|8 (714c)|13 14 17 18 33 3 12|56346.68;lote|7 (714d)|33 18 26 21|58772.79;lote|6 (714f)|21 26 22 4|55965.61;lote|5 (714e)|32 25 23 6 5 22 26 18|55965.6;lote|4 (714b)|t3 c2 t4 24 25 32 17|59127.18;lote|3 (715a)|t4 t5 29 24|55965.61;lote|1 (715b)|t5 t6 24b 29|57465.61;lote|2 (715c)|24 29 24b 7 23 25|55965.61;existente|Camino existente|t0 n0 n1 c1 t1|3258.48;existente|Camino existente|c1 n1b n2 c2 t3 t2|4133.78;existente|Camino existente|c2 n2 n3 t6 t5 t4|3927.11'
p(71,pxs(V),ent(V,lados(pg)),'',pg,rot=-44.8,col='t0-t1-c1-t2-t3-c2-t4-t5-t6',wh=None,
t='Ángela Cantarella de Borgognone y Catalina Isabel, Rosa, Juan, Santiago, José, Carlos Ramón, Emilia, Lucía Luisa, Margarita, Ángela y María Borgognone y Cantarella',f='set. 1948',y=1948,pr=JG,o='División en 11 lotes',l='Sobre camino existente, frente a Guillermo Morgan',sup=637790.89,pd=[150,3369,4226],nm='Circ. VIII Parc. 713c, 713d, 714a a 714f y 715a a 715c',tipo='División',obs='El título llega a 11.319,37 m² más, ocupados por el camino; se dibujan aparte.')
# 72
V={}; V['C']=(0,0); V['D']=(-2163.38,0); V['G']=pol(V['C'],273.05,-89.153); V['B']=pol(V['C'],1251.8,-89.153)
aD=-89.45; V['E']=pol(V['D'],387.25,-89.45); V['F']=(V['E'][0]+2,V['E'][1]); V['A']=pol(V['F'],866.15,-89.45)
print('72: A-B',math.dist(V['A'],V['B']),2167.3)
x=0;y=0
for i,(a,b) in enumerate(((309.33,309.32),(252.21,252.2),(513.71,513.7),(300.01,300),(300.01,300),(300.01,300),(300.01,300),(200,200))): x+=a;y+=b; V[f'a{i+1}']=pol(V['C'],x,-.075); V[f'b{i+1}']=(V['G'][0]+y,V['G'][1])
V['I']=pol(V['C'],2632.4,-.075); V['H']=(V['G'][0]+2780,V['G'][1]); print('I-H',math.dist(V['I'],V['H']),302.25,'8|9',math.dist(V['a8'],V['b8']),269.753)
f=139.753/269.753; mix=lambda a,b,f:tuple(a[i]+(b[i]-a[i])*f for i in(0,1)); V['m']=mix(V['a8'],V['b8'],f); V['m2']=mix(V['I'],V['H'],f); print('m-m2',math.dist(V['m'],V['m2']),234.22)
V['L']=(V['H'][0]+60,V['H'][1]); V['J']=(V['L'][0]-161,V['L'][1]+283.3); V['K']=(V['J'][0]+305,V['J'][1]); V['M']=(V['L'][0]+173.5,V['L'][1]); V['K2']=(V['K'][0]+17,V['K'][1]); V['M2']=(V['M'][0]+17,V['M'][1])
al=[84370,68697.4,139670.79,81407.65,81289.77,81171.88,81053.99,53970.05]; nm=['C']+[f'a{i}' for i in range(1,9)]; nb=['G']+[f'b{i}' for i in range(1,9)]
pg='perimetro|Fracción A|A F E D C G B|2711555.75;perimetro|Fracción B|'+' '.join(nm)+' I m2 H '+' '.join(reversed(nb))+'|733885.03;perimetro|Fracción C|J K K2 M2 M L|72585.8;lote|Fracción A (86a)|A F E D C G B|2711555.75;'+';'.join(f'lote|B{i+1} (85{"bcdefghi"[i]})|{nm[i]} {nm[i+1]} {nb[i+1]} {nb[i]}|{al[i]}' for i in range(8))+';lote|B9|m m2 H b8|;lote|B10|a8 I m2 m|;lote|Fracción C (85m)|J K K2 M2 M L|72585.8'
pg=pg.replace(' b8 b7',' b8 b7').replace('a8 I m2','a8 I m2')
p(72,pxs(V),ent(V,lados(pg)),'',pg,rot=-25,col='D-C-I,C-G-B',wh=None,
t='Juana Pichetto de Gazzaniga',f='14 set. 1948',y=1948,pr=ov,o='División en 3 fracciones, la B en 10 lotes',l='Entre el camino a San Antonio de Areco y el arroyo de Giles',sup=3518026.58,pd=[783],nm='Circ. II Parc. 85b a 85j, 85m y 86a',tipo='División',obs='La fracción C llega al arroyo; el borde del agua se dibuja simplificado, con la superficie que da el plano.')
p(74,'D 190 390,G 392 391,X 524 390,Y 547 415,C 547 390,H 548 625,B 548 746,A 190 747,E 190 625,F 392 626','D-G 25,G-X 16,X-C 3,C-Y 3,H-Y 25.9,B-H 14.8,A-B 44,A-E 14.8,E-D 28.45,E-F 25,F-H 19,G-F 28.7','E-D-G 89 59',
'perimetro||D G X Y H B A E|1912.71;lote|1 (2a)|D G F E|714.37;lote|2 (1a)|G X Y H F|542.68;lote|3 (10a)|A E F H B|651.16;ochava|Ochava|X C Y|4.5',rot=37,col='D-G-X-C,E-F-H,C-Y-H-B,A-E-D',wh=(704,1050),
t='Agustina Haydée Chanvillard y Burdet',f='30 set. 1948',y=1948,pr=ov,o='División en 3 lotes',l='Villa Ruiz, esquina Bartolomé Mitre y Lorenzo Ruiz',sup=1912.71,pd=[2231],nm='Circ. XIII Secc. A Mz. 51 Parc. 1a, 2a y 10a',tipo='División')
p(75,'P 235 680,Q 237 499,R 238 315,S 263.6 309,T 290 488,U 412.7 467,N 424 466,O 473 464,V 412 393,W 379 247,X 483 193,Y 473 275,Z 499 288,AB 428.5 767','P-Q 459.2,Q-R 468.5,R-S 67,S-T 461.1,Q-T 138.1,T-U 307.7,U-N 39.6,N-O 120.1,N-V 187.8,V-W 380.4,W-X 302.6,X-Y 215,Y-Z 70.2,Z-O 451.81,O-AB 779.19,AB-P 531.45','Q-P-AB 113 01',
'perimetro||P Q R S T U N V W X Y Z O AB|517259.96;lote|B-1 (775c)|Q R S T|47094;lote|B-2 (775a)|N V W X Y Z O|128241;lote|B-3 (775b)|P Q T U N O AB|342014.96',rot=68.6,col='P-Q-R,Q-T-U,Z-O-AB',wh=(697,985),
t='Lorenzo Fagan',f='set. 1948',y=1948,pr=JG,o='División del lote B en 3 parcelas',l='Cuartel 4º',sup=517259.96,pd=[1472],nm='Circ. VIII Parc. 775a, 775b y 775c',tipo='División',obs='Las parcelas B-1 y B-2 se anexan a la fracción lindera. Servidumbre de tránsito de 9 m sobre el lado sur a favor del lote A.')
# 76: abscisas según las progresivas del plano
V={}; V['A']=(0,0); V['I']=(-82.7,0); V['G']=pol(V['I'],75.53,-21.239); V['H']=pol(V['G'],730.09,-24.2); V['B']=pol(V['A'],757.2,-24.2); V['C']=pol(V['B'],726.72,23.65); V['D']=pol(V['C'],20.6,113.65)
V['J']=(-(5840-1399.5),0); V['L']=(V['J'][0],-10); V['W']=(V['J'][0]-510.5,0); V['K']=(V['W'][0],-10)
print('76 D',V['D'],1338.1,'H-B',math.dist(V['H'],V['B']),40.45)
pg='perimetro|Ruta 8|B H G I A|23440.2;perimetro|Ensanche|W J L K|5105;afectada|Ruta 8|B H G I A|23440.2;afectada|Ruta 8, ensanche de 10 m|W J L K|5105;lote|Sobrante entre la ruta y la vía|A B C D|'
p(76,pxs(V),ent(V,lados(pg)),'',pg,rot=-17,col='W-J-I-A-D',wh=None,solo=1,
t='Brígida Scully',f='15 dic. 1948',y=1948,pr='Administración General de Vialidad Nacional',o='Afectación para la Ruta 8, tramo Arroyo de la Cruz - San Antonio de Areco',l='Solís, junto a la estación',sup=28545.2,nm='Circ. VII Parc. 644',tipo='Afectación vial',obs='El campo tiene 171 ha por título; el plano mide solo las franjas de la ruta y el triángulo contra la vía.')
p(77,'B 194 211,C 395 211,D 396 650,A 195 651,E 364 650,F 364 618,G 396 618','B-C 316.337,C-G 643.79,G-D 50,A-B 693.1,A-E 266.337,E-D 50,E-F 50,F-G 50','E-D-G 89 13',
'perimetro|Lote 2|A B C G D E|219362.13;lote|Escuela (1111d)|D E F G|2500;lote|Remanente|A B C G F E|216862.13',rot=-58.9,col='C-G-D,A-E-D',wh=(704,1040),
t='Gabriel Fructuoso Acevedo',f='oct. 1948',y=1948,pr='Agrim. Ricardo Juan Ciapparelli (Dirección General de Escuelas)',o='Donación de 2.500 m² para una escuela',l='Lote 2',sup=219362.13,pd=[1250],nm='Circ. IX Parc. 1111d',tipo='División')
p(78,'C 714 628,B 1344 635,E 1369 878,F 736 891,A 1414 1323,D 772 1319','C-B 23.7,E-B 9.3,A-E 16.8,D-A 24.05,D-F 16.3,F-C 10,F-E 23.768','B-C-F 84 05 20,C-B-E 96 43,F-D-A 95 21,D-A-E 83 50 40',
'perimetro||C B E A D F|622.05;lote|1 (5a)|C B E F|227.9675;lote|2 (5b)|F E A D|394.0825',rot=-12,col='C-F-D,B-E-A',wh=(2000,1697),
t='Juana Ezequiela Acuña de Pando',f='10 set. 1948',y=1948,pr=ov,o='División en 2 lotes',l='Maipú a 32,60 m de Carlos Pellegrini',sup=622.05,pd=[2092],nm='Circ. I Secc. B Mz. 120 Parc. 5a y 5b',tipo='División')
p(80,'a 160 220,b 369 220,c 418 241,d 160 431,e 418 431,f 160 499,g 418 499,h 160 523,i 418 523,j 160 640,k 418 640','a-b 521.4,b-c 147.8,a-d 530.065,d-f 174.6,f-h 58.18,h-j 290.32,c-e 469.913,e-g 174.6,g-i 58.18,i-k 290.32,d-e 652.05,f-g 652.43,h-i 652.55,j-k 653.57','b-a-d 90 01,h-j-k 90 03 30',
'perimetro||a b c e g i k j h f d|683020;lote|A (1775a)|a b c e d|341510;lote|B (1775b)|d e g f|113899.5;lote|C (1775c)|f g i h|37966.5;lote|D (1775d)|h i k j|189644',rot=31.5,col='a-d-f-h-j,c-e-g-i-k',wh=(690,985),
t='Juan Bautista Porta y Carlos Andrés Porta',f='set. 1948',y=1948,pr=JG,o='División en 4 lotes',l='Cuartel 12, camino a Cucullú y vía del FCCBA',sup=683020,pd=[851,4800,4801,4802,4803,4804,4808,4809,4815],nm='Circ. XIII Parc. 1775a a 1775d',tipo='División')

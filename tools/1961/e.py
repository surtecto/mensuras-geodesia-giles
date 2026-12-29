from leer import *; import math; P,p=nuevo()
from t1961.a import MQ,FR,CH,pxs
from t1961.d import CA41
p(30,'F 197 957,H 253 957,A 321 956,C 491 1090,G 491 1149,D 493 1417,E 199 1417','F-H 23.41,H-A 31.87,A-C 95.97,C-G 25.69,G-D 122.36,E-D 130.01,E-F 206.79','A-H-G 38 52,H-A-C 141 08,A-C-G 128 52,C-G-H 51 08',
'perimetro|92|F H A C G D E|24729.81;lote|Remanente 92|F H G D E|22304.81;afectada|Ruta 41, ensanche|G H A C|2425',rot=-44,col='F-H-A,C-G-D',wh=(2000,1711),
t='Nicolás Enrique Boveri, y Ramón Enrique y Adela Virginia Boveri y Bogatto',f='10 abr. 1961',y=1961,pr=CH,o='Mensura y desmembración para camino, Ruta 41',l=f'Próximo a la estación Giles, {CA41}, km 22,306 a 22,323',sup=2425,pd=[3919],nm='Circ. II Parc. 92',tipo='Afectación vial',obs='El plano mide solo la franja del ensanche; el resto de la parcela sale del plano 94-45-1946. El plano anota H-G = 146,48 m, pero con sus otros lados y ángulos da 136,90 m; por eso la franja mide 2.329 m² y no 2.425.')
a=math.radians(128+59/60); bx,by=167.65*math.sin(a),167.65*math.cos(a)
Z={'A':(0,0),'A1':(0,25.73),'F':(0,159.4),'B':(bx,by),'B1':(bx,by+25.69),'G':(bx,by+236.14),'E':(0,-77.2),'E1':(0,-102.93),'H':(0,-121.83),'D1':(23.41,-121.83),'D':(55.28,-121.83),'N':(bx,-121.83)}
p(31,pxs(Z),'A-A1 25.73,A1-F 133.67,F-G 133.09,B1-G 210.45,B-B1 25.69,A-B 167.65,A1-B1 167.72,A-E 77.2,E-D 71.15,E-E1 25.73,E1-H 18.9,H-D1 23.41,D1-D 31.87,E1-D1 30.15',
'A-A1-B1 51 01,A1-A-B 128 59,A1-B1-B 128 52,A-B-B1 51 08,E1-E-D 51 01,E-E1-D1 128 59,E1-D1-D 141 08,D1-D-E 38 52',
'perimetro|90|A1 F G B1 B N D D1 H E1 E A|;lote|Remanente 90, al nordeste|A1 F G B1|;lote|Remanente 90, al sudoeste|E1 D1 H|;afectada|Ruta 41, ensanche|A A1 B1 B|3354;afectada|Ruta 41, ensanche|E1 E D D1|;existente|Ruta 41|A B N D E|',
rot=-47,col='F-A1-A-E-E1-H,G-B1-B-N,H-D1-D-N',wh=None,
t='Catalina Bugatto y Ricardo',f='mar. 1961',y=1961,pr=CH,o='Mensura y desmembración para camino, Ruta 41',l=f'Próximo a la estación Giles, {CA41}, km 22,156 a 22,306',sup=3455,pd=[1451],nm='Circ. II Parc. 90',tipo='Afectación vial',obs='El plano da 1 a 01 ca para la franja del sudoeste, pero con sus medidas resultan 10 a 13 ca. La superficie total anotada, 34 a 55 ca, arrastra esa diferencia. El resto de la parcela sale del plano 94-44-1946.')
p(32,'H 165 828,I 166 667,J 161 655,A 161 380,B 556 380,C1 556 603,C 556 620,D 556 671,D1 556 688,E 556 828,F1 441 828,F 426 828,G 381 828,G1 366 828',
'A-B 706.65,J-A 414.09,I-J 15.48,H-I 285.3,H-G1 363.35,G1-G 26.6,G-F 79.8,F-F1 26.6,F1-E 204.86,G-C 472.5,C-C1 30.35,C1-B 329.35,C-D 91.06,D-D1 30.35,D1-E 233.5,F-D 350.96,F1-D1 310.59',
'G1-C1-C 41 12 50,G-C-C1 138 47 10,G-G1-C1 48 44 50,G1-G-C 131 15 10,F-D-D1 41 12 50,F1-D1-D 138 47 10,F1-F-D 48 44 50,F-F1-D1 131 15 10',
'perimetro|39a y 39b|H I J A B C1 C D D1 E F1 F G G1|;lote|Remanente 39a|H I J A B C1 G1|437938;lote|Remanente 39b|F1 D1 E|23906;afectada|Ruta 41, ensanche|G G1 C1 C|10054;afectada|Ruta 41, ensanche|F D D1 F1|6616;existente|Ruta 41|G C D F|',
rot=48.6,col='H-G1-G-F-F1-E,B-C1-C-D-D1-E',wh=(1999,1725),
t='Fermín Duarte, Ismael Osvaldo Duarte y Fermín Rufino Duarte',f='7 abr. 1961',y=1961,pr=CH,o='Mensura y desmembración para camino, Ruta 41',l=f'Próximo a la estación Giles, {CA41}, km 19,486 a 19,889',sup=16670,pd=[4000],nm='Circ. II Parc. 39a y 39b',tipo='Afectación vial',obs='El plano mide solo las dos franjas del ensanche; el resto de las parcelas sale del plano 94-28-1955. El plano anota 532,89 m para el borde interior de la 39a, pero con sus otros lados y ángulos da 512,87 m; por eso esa franja mide 9.854 m² y no 10.054.')
p(33,'I 177 343,M 680 347,F 718 347,G 266 856,H 175 972,K 175 930,L 244 838','I-M 363.46,M-F 26.54,G-F 490.74,H-G 108.4,H-K 32.15,K-I 422.55,K-L 83.69,L-M 473.76','H-K-L 141 31 50,K-H-G 38 28 10,K-L-M 177 22 30,H-G-F 177 22 30,L-M-F 131 05 40,M-F-G 48 54 20',
'perimetro|43d|H K I M F G|87449.33;lote|Remanente 43d|K I M L|75933.33;afectada|Ruta 41, ensanche|H K L M F G|11516',rot=44,col='I-M-F,H-K-I',wh=(1999,1710),
t='Miguel Ángel Bercaitz',f='4 may. 1961',y=1961,pr=CH,o='Mensura y desmembración para camino, Ruta 41',l=f'Próximo a la estación Giles, {CA41}, km 19,918 a 20,561',sup=11516,pd=[5844],nm='Circ. II Parc. 43d',tipo='Afectación vial',obs='El plano mide solo la franja del ensanche; el resto de la parcela sale del título y del plano 94-30-1951.')

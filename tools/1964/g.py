from leer import *
P,p=nuevo()
from t1961.a import MQ,pxs
from t1962.b import BR
from t1964.b import OR,R7,nr
import math
o7='Mensura y afectación para la Ruta 7';r7='Ruta Nacional 7';CC='Agrim. René P. Cassou (Vialidad Nacional)';CH='Agrim. Jorge L. Chiabrando (Dirección de Vialidad de Buenos Aires)'
pol=lambda a,l,g:(a[0]+l*math.cos(math.radians(g)),a[1]+l*math.sin(math.radians(g)))
tit=lambda m:f'Mide {m} m² menos que el título, por el corrimiento de la línea municipal.'
al='Alto nivel de las rutas 7 y 41';oa='Mensura y desmembramiento para el alto nivel de las rutas 7 y 41'
Z=dict(A=(0,0),B=(232.13,0),C=(232.13,-15),D=(96.57,-15),E=(90.05,-43.47),F=(332.13,0),I=(432.13,0),G=(332.13,-15),H=(432.13,-15))
p(67,pxs(Z),'A-B 232.13,B-C 15,C-D 135.56,D-E 29.20,A-E 100,F-I 100,F-G 15,G-H 100,H-I 15','B-A-E 25 46,A-E-D 77 07',f'perimetro|1 (parte)|A B C D E|4181;perimetro|3 (parte)|F I H G|1500;afectada|{r7} (parc. 1)|A B C D E|4181;afectada|{r7} (parc. 3)|F I H G|1500',rot=-17,wh=None,
t='Victorio Tempesta',f='ene. 1964',y=1964,pr=CC,o=o7,l=R7+'30.130 a 30.562',sup=5681,pd=[8802,8804],nm='Circ. II Secc. A Qta. 3 Parc. 1 y 3 (parte)',tipo='Afectación vial',obs='Los remanentes no se dibujan.')
B=(0,0);A=pol(B,835.35,-90.803);J=pol(A,580.6,-.033);I=pol(J,776.88,-90.078);H=pol(I,651.5,.06);G=pol(H,776.1,89.967);N=pol(G,197.9,-.033);Pp=pol(N,669.4,-.033);F=pol(Pp,259.7,-.033);C=(2660.75,0)
D_=pol(C,818.9,-90.394);E=pol(F,15.95,90);Q=pol(E,243.7,179.967);R=(1228.25+853.7,0)
Z=dict(A=A,B=B,K=(1228.25,0),L=(1248.2,-16),M=(1423.2,-16),O=(2065.9,-16),R=R,C=C,D=D_,E=E,F=F,P=Pp,Q=Q,N=N,G=G,H=H,I=I,J=J)
p(68,pxs(Z),'A-B 835.35,B-K 1228.25,K-R 853.7,R-C 578.8,C-D 818.9,D-E 308.2,Q-R 819,O-P 819.05,M-N 818.6,M-O 642.7,N-P 669.4,A-J 580.6,I-J 776.88,I-H 651.5,G-H 776.1,G-N 197.9','A-B-K 90 48 10',
'perimetro|2076 a 2080a y 2086|A B K R C D E F P N G H I J|2722935;lote|2076a|A B K L M N G H I J|1692121;lote|2078a|M O P N|537094;lote|2079a|R C D E Q|462906;afectada|Calle existente a ceder|K R Q E F P O M L|30814',rot=-44,wh=None,
t="Santiago Carlos Ballesty (o Ballesty y Murphy)",f='5 jul. 1964',y=1964,pr='Agrim. Enrique E. Tillet',o='Mensura, unificación y división en 3 parcelas',l='Cuartel 15º, cerca de la estación Espora, junto al arroyo Seco',sup=2722935,pd=[78,79,80,81,82,406,9276],nm='Circ. XVI Parc. 2076a, 2078a y 2079a (antes 2076, 2077, 2078, 2079, 2080a y 2086)',tipo='División',obs='Plano de referencia: 94-17-1957.')
p(69,'a 488 343,b 636 343,c 803 343,d 798 437,e 784 457,f 775 645,g 473 651,h 478 545,i 630 549','a-b 7.65,b-c 9.10,c-d 5.81,d-e 0.75,e-f 9.87,f-g 15.92,g-h 5.33,h-a 10.50,h-i 7.64,b-i 10.70','h-a-b 94 48 10,b-c-d 83 41,e-f-g 94 03 40,f-g-h 87 04',
'perimetro|12|a b c d e f g h|262.56;lote|12a|a b i h|80.80;lote|12b|b c d e f g h i|181.76',rot=70,col='a-b-c,a-h-g',wh=(2134,1729),
t='Héctor Francisco Felice, José María García y Regino Luis Rosso',f='13 may. 1964',y=1964,pr=MQ,o='Mensura y división en 2 parcelas',l='San Martín, entre Sarmiento y Saavedra',sup=262.56,pd=[9728],nm='Circ. I Secc. A Mz. 31 Parc. 12a y 12b (antes 12)',tipo='División',obs='Plano de origen: 94-46-1960.')
# 70
A=(0,0);B=(0,30);H=(610.45,0);G=(804.65,0);N=(804.65,45.431);J=pol(H,52.459,120);K=pol(H,100,120);Mm=(J[0]+23.1,45.431);L=pol(Mm,57.741,120);Pp=(633.55,0);C=pol(B,545.3,14.333);F=(804.65,135);E=pol(F,74.2,162);Dd=pol(E,110,-157.593);X=pol(L,61.56,112.28)
def b(P0,a,l,h): q=pol(P0,l,a); return pol(q,h,a+90)
Z=dict(A=A,B=B,H=H,G=G,N=N,J=J,K=K,M=Mm,L=L,P=Pp,C=C,F=F,X=X,a1=(0,7.963),h1=(605.85,7.963))
bk=[]
for l,h in((50,12),(100,32),(150,18),(200,16),(250,20),(300,40),(350,44),(400,30),(450,30),(500,26)): Z[f'b{l}']=b(B,14.333,l,h);bk.append(f'b{l}')
Z.update(c1=b(C,-25.2,50,3),c2=b(C,-25.2,100,4.2),d0=pol(Dd,5,88.6),d1=b(Dd,22.407,60,4.4),e0=pol(E,4.48,92.2),e1=b(E,-18,50,4),f0=(804.65,139))
W=' '.join(bk);V='c1 c2 d0 d1 e0 e1 f0'
p(70,pxs(Z),'A-B 30,B-C 545.3,A-H 610.45,C-K 84.73,J-K 47.54,J-H 52.46,F-N 89.57,N-G 45.43,J-M 23.1,M-N 197.33,L-M 57.74,P-G 171.1,H-P 23.1,a1-h1 605.85','A-B-C 104 20',
f'perimetro|380b|A B {W} C {V} F N G P H|104786;lote|380e|a1 B {W} C K J h1|66214;lote|380f|A a1 h1 H|4843;lote|381b (baja por venta)|M L X c1 c2 d0 d1 e0 e1 f0 F N|21796;lote|Sobrante, sin designación|P M N G|8369;afectada|Calle vecinal|H h1 J K C c1 X L M P|3565',rot=30,wh=None,
t='Francisca Contreras',f='nov. 1963',y=1963,pr='Agrim. Gabriel N. Fiorito',o='Mensura de ubicación de baja por venta y determinación del remanente',l='Cuartel 3º, sobre el arroyo del Sauce, cerca de la estación Ruiz',sup=104786,pd=[395],nm='Circ. IV Parc. 380e y 380f (antes 380b)',tipo='Otra',obs='La parte al este de la calle se había vendido en 1908 y se integra a la 381b. El plano reconoce 14.261 m² de sobrante. La orilla del arroyo se dibujó con las distancias del plano.')
S=(0,0);F=(188.28,0);R=(101.76,-142.31);B=(101.56,-144.79);C=(624.44,-259.15);I=(621.87,-243.01);D_=pol(C,75.2,-80.95);E=pol(D_,15.31,-80.95);A=pol(D_,549.65,167.66)
p(71,pxs(dict(S=S,F=F,G=(198.44,-64.75),H=(283.94,-155.51),I=I,C=C,B=B,R=R,A=A,D=D_,E=E)),'R-S 174.95,S-F 188.28,F-G 65.54,G-H 124.69,H-I 349.08,I-C 16.34,B-C 535.24,B-R 2.42,A-D 549.65,A-E 553.57,E-D 15.31','R-S-F 54 26,S-F-G 98 55,B-C-I 68 37,C-B-R 98 03 10',
f'perimetro|124d (parte, norte)|S F G H I C B R|35077;perimetro|124d (parte, sur)|A D E|4122;afectada|{al}|S F G H I C B R|35077;afectada|{al} (sur del camino)|A D E|4122',rot=-46,wh=None,
t='Tristán Hipólito, Gabriel Pedro y Francisco Juan Iribarne',f='oct. 1964',y=1964,pr=CH,o=oa,l='Cruce de la Ruta Nacional 7 con la Ruta Provincial 41',sup=39199,pd=[1785],nm='Circ. II Parc. 124d (parte)',tipo='Afectación vial',obs='El remanente, 344.085 m² sin medir, no se dibuja. Planos de referencia: 94-46-1945 y 94-76-1959.')
# 72
A=(0,0);B=(583.45,0);I=pol(A,240.8,-87.07);H=pol(B,241.05,-86.553);C=(598.95,0);G=pol(C,241.1,-87.56);Dd=(C[0]+854,0);E=pol(Dd,125.1,-61.14);F=pol(E,165.33,-53.23);J=(Dd[0]+8,0);K=pol(F,24,0)
Z=dict(A=A,B=B,I=I,H=H,C=C,G=G,D=Dd,E=E,F=F,J=J,K=K)
for i,(P0,a,l,h) in enumerate(((Dd,-61.14,50,3.3),(Dd,-61.14,100,5.3),(E,-53.23,0,12),(E,-53.23,25,16),(E,-53.23,50,17),(E,-53.23,75,13.7),(E,-53.23,100,12.1),(E,-53.23,125,12.7),(E,-53.23,150,9.4))): Z[f'k{i}']=b(P0,a,l,h)
W=' '.join(f'k{i}' for i in range(9))
p(72,pxs(Z),'A-B 583.45,A-I 240.8,B-H 241.05,H-I 585.65,C-D 854,D-E 125.1,E-F 165.33,F-G 1003.05,C-G 241.1','B-A-I 87 04 12,A-I-H 92 56 18,C-D-E 118 51 21,E-F-G 53 10 15',f'perimetro|347a|A B H I|140612;perimetro|347b|C D J {W} K F G|225466;lote|347a|A B H I|140612;lote|347b|C D J {W} K F G|225466',rot=-58,wh=None,
t='Desiderio Bautista Ferrari y Ferrari',f='oct. 1964',y=1964,pr='Agrim. Juan Adolfo Ojeda',o='Mensura de dos fracciones separadas por camino',l='Camino de Ruiz a Capilla del Señor, junto al arroyo de la Cruz',sup=366078,pd=[629],nm='Circ. IV Parc. 347a y 347b (antes 347)',tipo='Otra',obs='La orilla del arroyo es aproximada.')
C=(0,0);M=(187.48,0);N=pol(M,105.15,-84.06);A=pol(N,315.71,176.41);B=pol(C,150.57,-150.62)
i1=pol(A,10.3,math.degrees(math.atan2(B[1]-A[1],B[0]-A[0])));i2=pol(B,5.65,29.38)
p(73,pxs(dict(C=C,M=M,N=N,A=A,B=B)),'B-C 150.57,C-M 187.48,M-N 105.15,A-N 315.71,A-B 18.15','B-C-M 150 37 10,C-M-N 95 56 20,M-N-A 80 28 20',f'perimetro|124b (parte)|C M N A B|25553;afectada|{al}|C M N A B|25553',rot=-44,wh=None,
t='Balbina Felisa, Ángel Alberto, Francisco Silvano, Enrique Luis, Juana Ángela, Emiliano José, Irma Nélida y Luisa María Vanini y Ferretty',f='oct. 1964',y=1964,pr=CH,o=oa,l='Cruce de la Ruta Nacional 7 con la Ruta Provincial 41',sup=25553,pd=[5054],nm='Circ. II Parc. 124b (parte)',tipo='Afectación vial',obs='El remanente, 32.615 m² sin medir, no se dibuja. Planos de referencia: 94-46-1945 y 94-45-1948.')
Z=dict(A=(0,0),E=(154,0),G=(79,0),D=(154,94.19),B=(79,54.44),F=(79,52.59));Cc=pol(Z['F'],25,33.65);Z['C']=Cc;g=math.degrees(math.atan2(94.19-Cc[1],154-Cc[0]))
for k,(P0,a,l,h) in dict(r1=((0,0),33.65,19.9,1.12),r2=((0,0),33.65,44.9,2.25),r3=((0,0),33.65,69.9,2.35),r4=(Cc,g,10.88,.39),r5=(Cc,g,35.88,.54)).items(): Z[k]=b(P0,a,l,h)
p(74,pxs(Z),'A-G 79,G-E 75,D-E 94.19,B-G 54.44,F-G 52.59,F-C 25,C-D 60.88,A-F 94.9','G-A-F 33 39,C-D-E 62 53','perimetro|2019|A r1 r2 r3 B C r4 r5 D E G|7861.48;lote|2019a|A r1 r2 r3 B G|2233.83;lote|2019b|G B C r4 r5 D E|5627.65',rot=-42,wh=None,
t='Francisco Arzani',f='set. 1964',y=1964,pr='Ing. Toribio J. Mosca',o='Mensura y división en 2 parcelas',l='Camino junto a las vías del Ferrocarril Belgrano, cerca de la estación Espora',sup=7861.48,pd=[1074],nm='Circ. XV Parc. 2019a y 2019b (antes 2019)',tipo='División',obs='Mide 575,52 m² menos que el título; la diferencia se tomó para calle.')
a=(0,0);bb=(10.9,0);c=(18.9,0);d=pol(c,19.42,-82.906);e=pol(bb,19.53,-82.906);f=pol(e,9.99,-82.906);g=pol(f,19.7,.76);h=pol(g,6,-82.25);i=pol(h,19.7,180.76);j=pol(i,6.58,-82.9);k=pol(a,42.35,-82.864)
p(75,pxs(dict(a=a,b=bb,c=c,d=d,e=e,f=f,g=g,h=h,i=i,j=j,k=k)),'a-b 10.90,b-c 8,c-d 19.42,d-e 7.99,e-b 19.53,e-f 9.99,f-g 19.70,g-h 6,h-i 19.70,i-j 6.58,j-k 10.90,k-a 42.35','k-a-b 82 51 50,b-c-d 97 05 40,c-d-e 83 39 20,f-g-h 96 59 10,g-h-i 83 00 50,i-j-k 84 28,j-k-a 95 34 30',
'perimetro|4b|a b c d e f g h i j k|728.51;lote|4c|a b e f g h i j k|573.86;lote|4d|b c d e|154.65',rot=-20,wh=None,
t='Arturo Saturnino Contreras',f='13 may. 1964',y=1964,pr=MQ,o='Mensura y división en 2 parcelas',l='Domingo Hidalgo y Chacabuco, entre Maipú y Chacabuco',sup=728.51,pd=[3304,9665],nm='Circ. I Secc. A Mz. 22 Parc. 4c y 4d (antes 4b)',tipo='División',obs=tit('17,60'))
Z=dict(B=(0,0),C=(20.52,0),A=(-3.556,-15),D=(16.964,-15))
p(76,pxs(Z),'B-C 20.52,A-B 15.42,C-D 15.42,A-D 20.52','A-B-C 103 19 40',f'perimetro|4 (parte)|A B C D|307.80;afectada|{r7}|A B C D|307.80',rot=-47,wh=None,
t='Eduardo A. Espil',f='oct. 1964',y=1964,pr=CC,o=o7,l='Ruta Nacional 7 y Juan Silva, Villa Espil',sup=307.8,pd=[4055],nm='Circ. IX Secc. A Mz. 3 Parc. 4 (parte)',tipo='Afectación vial',obs=nr)
p(77,'A 337 535,o 377 537,B 569 548,C 551 994,D 337 979,n 337 573','o-B 13,B-C 30,C-D 14.6,D-n 27.2,A-n 3,A-o 3,o-n 4.06','n-A-o 85 09 06,o-B-C 92 12 02,B-C-D 88 14 50,C-D-n 94 24 02','perimetro|1|A o B C D n|459.64;lote|1a|o B C D n|455.15;ochava|Ochava|A o n|4.49',rot=-20,col='A-o-B,A-n-D',wh=(1300,1891),
t='Ángel Celestino Ridella (poseedor)',f='30 may. 1964',y=1964,pr=BR,o='Mensura para posesión treintañal',l='Esquina de Francisco Suero y Bernardo de Irigoyen',sup=459.64,pd=[2599],nm='Circ. I Secc. A Mz. 7 Parc. 1a (antes 1)',tipo='Otra')
Z=dict(A=(0,0),B=(20.52,0),D=(-3.556,-15),C=(16.964,-15))
p(78,pxs(Z),'A-B 20.52,B-C 15.42,C-D 20.52,A-D 15.42','D-A-B 103 19 40',f'perimetro|3 (parte)|A B C D|307.80;afectada|{r7}|A B C D|307.80',rot=-47,wh=None,
t='Raquel Buttini de Espil',f='jul. 1964',y=1964,pr=CC,o=o7,l=R7+'21.242 a 21.262, Villa Espil',sup=307.8,pd=[4056],nm='Circ. IX Secc. A Mz. 3 Parc. 3 (parte)',tipo='Afectación vial',obs=nr)
p(79,'A 602 548,B 752 547,C 752 1122,D 604 1021,m 680 548,q 681 1072','A-m 5.25,m-B 4.75,A-D 31.89,B-C 39.13,m-q 35.69,D-q 6.49,q-C 5.86','m-A-D 90 00,A-D-q 125 53 50,q-C-B 54 06 10','perimetro|4|A m B C q D|355.10;lote|4a|A m q D|177.40;lote|4b|m B C q|177.70',rot=-42,col='A-m-B,D-q-C',wh=(1300,1891),
t='José Ricardo Ridella',f='22 ago. 1964',y=1964,pr=BR,o='Mensura, división y anexión',l='Manzana entre las avenidas España y Lucas Scully',sup=355.10,pd=[6644,6646],nm='Circ. I Secc. A Mz. 306 Parc. 4a y 4b (antes 4)',tipo='División',obs='La 4a se anexa a la 3 y forma la 3a; la 4b se anexa a la 5 y forma la 5a. El plano cita la partida 6645. Plano de origen: 94-11-1953.')
p(80,'A 293 619,B 913 627,C 913 897,D 290 1042','A-B 780.5,B-C 340.8,C-D 803.3,A-D 528','B-A-D 89 40,A-B-C 90 37 58,B-C-D 102 50 38,C-D-A 76 51 24','perimetro|703a|A B C D|339504',rot=48,wh=(2000,1251),
t='Hugo Osvaldo Ricciardi',f='28 ago. 1964',y=1964,pr=BR,o='Mensura',l='Camino general a Zárate, a 4 km de la estación Azcuénaga',sup=339504,pd=[284],nm='Circ. VII Parc. 703a (antes 703)',tipo='Otra',obs='Mide 10.496 m² menos que el título. Plano de origen: 18093 de 1910.')
p(81,'A 279 357,o 325 357,B 817 358,C 847 698,D 317 728,n 285 391,m 651 358,q 688 708','o-m 24.92,m-B 12.5,A-o 3,A-n 3,o-n 4.06,n-D 24.98,D-q 28.02,q-C 12.48,B-C 27.04,m-q 27.33','n-A-o 85 05 23,m-B-C 95 13 16,B-C-q 86 06 55,n-D-q 93 34 26','perimetro|1|A o m B C q D n|1109.73;lote|1a|o m q D n|766.79;lote|1b|m B C q|338.45;ochava|Ochava|A o n|4.49',rot=-20,col='A-o-m-B,A-n-D,D-q-C',wh=(2000,1666),
t='Ernesto Oliva',f='16 nov. 1964',y=1964,pr=BR,o='Mensura y división en 2 parcelas',l='Esquina de Carlos Pellegrini y Chacabuco',sup=1109.73,pd=[3265],nm='Circ. I Secc. B Mz. 122 Parc. 1a y 1b (antes 1)',tipo='División',obs=tit('139,28'))
p(82,'a 625 405,b 730 412,c 715 605,d 685 1041,e 576 1039,f 609 598','a-b 10,b-c 18.2,c-d 41.18,d-e 10,e-f 41.18,f-a 18.2,f-c 10','f-a-b 94 47,a-b-c 85 13,c-d-e 94 47','perimetro|2a|a b c d e f|591.73;lote|2g|a b c f|181.37;lote|2f|f c d e|410.36',rot=70,col='b-c-d,a-f-e',wh=(2000,1625),
t='Francisco Antonio Paulino',f='30 oct. 1964',y=1964,pr=MQ,o='Mensura y división en 2 parcelas',l='Guillermo B. Guevara, entre Urquiza y Manuel Quintana',sup=591.73,pd=[2585],nm='Circ. I Secc. C Mz. 246 Parc. 2f y 2g (antes 2a)',tipo='División',obs='La 2g se anexa a la 2e y forma la 2h. Plano de origen: 94-42-1963.')
Z=dict(E=(0,0),M=(106,0),N=(106,15),O=(-5.27,15))
p(83,pxs(Z),'E-M 106,M-N 15,N-O 111.27,O-E 15.9','M-E-O 109 21',f'perimetro|179g (parte)|E M N O|1630;afectada|{al}|E M N O|1630',rot=-12,wh=None,
t='José Petit y Troille',f='nov. 1964',y=1964,pr=CH,o=oa,l='Ruta Nacional 7, cerca de la estación Giles',sup=1630,pd=[8460],nm='Circ. II Parc. 179g (parte)',tipo='Afectación vial',obs='El remanente, 91.813 m² sin medir, no se dibuja. Plano de referencia: 94-60-1961.')
Z=dict(E=(0,0),C=(522.83,0),D=pol((0,0),629.07,-45.483),a=(281.58,0),b=(383.23,0),c=(451.83,0),d=pol((0,0),338.8,-45.483),e=pol((0,0),461.1,-45.483),f=pol((0,0),543.64,-45.483))
p(84,pxs(Z),'E-C 522.83,C-D 455.95,D-E 629.07,a-d 245.56,b-e 334.21,c-f 394.03,E-a 281.58,a-b 101.65,E-d 338.8','C-E-D 45 29','perimetro|481b|E a b c C D f e d|117260;lote|481n|E a d|34012;lote|481p|a b e d|28989;lote|481r|b c f e|24574;lote|481s|c C D f|29685',rot=-22,wh=None,
t='Juan José de la Canal',f='oct. 1964',y=1964,pr='Agrim. Samuel Levy',o='Mensura y división en 4 parcelas',l='Ruta Nacional 7, cuartel 4º',sup=117260,pd=[4171],nm='Circ. V Parc. 481n, 481p, 481r y 481s (antes 481b)',tipo='División',obs='Tiene una restricción al dominio de 20 m sobre la ruta (ley 6312). Plano de origen: 94-66-1946.')

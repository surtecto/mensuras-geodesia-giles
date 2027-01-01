from leer import *
P,p=nuevo()
from t1961.a import MQ,pxs
from t1962.b import BR
from t1963.i import D
from t1964.b import CS,OR,R7,nr
import math
from shapely.geometry import Polygon
o7='Mensura y afectación para la Ruta 7';r7='Ruta Nacional 7'
pol=lambda a,l,g:(a[0]+l*math.cos(math.radians(g)),a[1]+l*math.sin(math.radians(g)))
tit=lambda m:f'Mide {m} m² menos que el título, por el corrimiento de la línea municipal.'
p(52,'P 380 458,Q 662 459,R 634 730,l 355 730,S 603 1153,o 385 1153,c 318 1153,n 322 1080','P-Q 12.65,P-l 11.93,l-n 15.97,n-c 3,c-o 3,n-o 4.08,o-S 9.65,S-R 18.97,R-Q 11.93,l-R 12.65','l-P-Q 94 20,P-Q-R 85 40,n-c-o 85 40,o-S-R 94 20',
'perimetro|11|P Q R S o c n l|389.80;lote|11b|P Q R l|150.53;lote|11a|l R S o n|234.78;ochava|Ochava|n c o|4.49',rot=70,col='P-l-n-c,c-o-S,Q-R-S',wh=(2106,1739),
t='Carmelo Pellegrini y Guerrieri y Angélica Isolina Gastaldi',f='20 jul. 1964',y=1964,pr=MQ,o='Mensura y división en 2 parcelas',l='Esquina de Rawson y 25 de Mayo',sup=389.80,pd=[3525],nm='Circ. I Secc. B Mz. 143 Parc. 11a y 11b (antes 11)',tipo='División',obs=tit('66,39'))
F=(0,0);E=(363.83,0);A=pol(F,100.30,116.7194);b=pol(A,32.87,67.97);B=pol(A,64.93,67.97);C=pol(B,167.6,29.37);D1=pol(C,128.95,20.52);M=pol(F,40,116.7194);J=(200.85,0);I=(255.29,0)
Z=dict(A=A,B=B,C=C,D=D1,E=E,F=F,b=b,G=pol(J,220.44,113.008),H=pol(I,247.26,113.008),M=M,L=pol(M,60,26.7194),K=(67.17,0),J=J,I=I,f5=pol(F,5/math.sin(math.radians(63.28)),116.7194),e5=pol(E,5/math.sin(math.radians(66.99)),113.008))
Z['d']=pol(D1,.17,-67.02)
p(53,pxs(Z),'A-b 32.87,b-B 32.06,B-C 167.60,C-D 128.95,d-E 300.83,F-K 67.17,K-J 133.68,J-I 54.44,I-E 108.54,A-M 60.30,M-F 40,b-G 169.38,G-H 50.16,M-L 60,L-K 70.20,G-J 220.44,H-I 247.26','M-A-b 131 15,b-B-C 141 24,B-C-D 171 09 20,I-E-d 66 59 30,M-F-K 116 43 10',
'perimetro|121b|A b B C D d E I J K F M|75818;lote|121c|A b G J K L M|28524;lote|121d|M L K F|3306;lote|121e|G H I J|11722;lote|121f|H d E I|27379;afectada|Calle colectora|b B C D d H G|4887;afectada|Futuro ensanche de calle|F f5 e5 E I J K|1819',rot=-30,wh=None,
t='Juana Clemencia Eloísa Pérez y Peláez de Acevedo',f='1964',y=1964,pr='Ing. Ángel Di Palma',o='Mensura y división en 4 parcelas',l='Ruta Nacional 7 y prolongación de avenida Rivadavia',sup=75818,pd=[9],nm='Circ. II Parc. 121c, 121d, 121e y 121f (antes 121b)',tipo='División',obs='Plano de origen: 94-44-1955. La franja para el futuro ensanche del camino vecinal queda dentro de las parcelas.')
Z=dict(A=(0,0),B=(82.08,0),D=(-3.556,-15),C=(78.524,-15))
p(54,pxs(Z),'A-B 82.08,B-C 15.42,C-D 82.08,A-D 15.42','D-A-B 103 19 40',f'perimetro|1 a 4 (parte)|A B C D|1231.20;afectada|{r7}|A B C D|1231.20',rot=-47,wh=None,
t='Rosa Peláez de Espil',f='mar. 1964',y=1964,pr=CS,o=o7,l=R7+'21.318 a 21.400, Villa Espil',sup=1231.2,pd=[4041],nm='Circ. IX Secc. A Mz. 2 Parc. 1 a 4 (parte)',tipo='Afectación vial',obs=nr)
p(55,'B 394 558,o 722 558,A 768 558,n 772 603,a 783 743,b 796 893,c 808 1041,D 821 1191,C 414 1196,f 410 1047,e 405 898,d 401 748','B-o 22.6,o-A 3,A-n 3,o-n 4.40,n-a 9.9,a-b 10,b-c 10,c-D 10,C-D 27.5,C-f 9.97,f-e 9.97,e-d 9.97,d-B 12.69,d-a 26.17,e-b 26.61,f-c 27.05','d-B-o 88 11 02,o-A-n 94 20 36,f-C-D 92 13 46,c-D-C 85 14 36',
'perimetro|2|B o A n a b c D C f e d|1132.58;lote|2a|B o n a d|326.09;lote|2b|d a b e|263;lote|2c|e b c f|267.28;lote|2d|f c D C|271.72;ochava|Ochava|o A n|4.49',rot=-20,col='B-o-A,A-n-a-b-c-D,B-d-e-f-C',wh=(1300,1891),
t='Juan José, Roberto Ángel, Raúl Oscar y Angélica Catalina De Francisco',f='28 jul. 1964',y=1964,pr=BR,o='Mensura y división en 4 parcelas',l='Esquina de Manuel Quintana y 9 de Julio',sup=1132.58,pd=[3728],nm='Circ. I Secc. B Mz. 128 Parc. 2a, 2b, 2c y 2d (antes 2)',tipo='División',obs=tit('17,62'))
p(56,'A 305 345,o 334 347,m 645 363,B 816 374,C 804 756,k 634 747,D 302 733,q 303 605,n 304 367,r 636 618','A-o 3,o-m 16.2,m-B 10,B-C 21.65,C-k 10,k-D 18.8,D-q 8,q-n 10.65,n-A 3,o-n 4.16,q-r 18.89,m-r 13.65,r-k 8','n-A-o 87 52 32,q-D-k 92 08 48,B-C-k 88 54 44,m-B-C 91 03 56',
'perimetro|1a|A o m B C k D q n|626.69;lote|1c|o m r q n|255.16;lote|1d|m B C k r|216.40;lote|1e|q r k D|150.64;ochava|Ochava|A o n|4.49',rot=-20,col='A-o-m-B,C-k-D,D-q-n-A,m-r-k',wh=(2000,1631),
t='Jesús Sotero Ignacio Gambra y Oscar Jesús Gambra',f='15 jul. 1964',y=1964,pr=BR,o='Mensura y división en 3 parcelas',l='Esquina de avenida Lucas Scully y Rivadavia',sup=626.69,pd=[2473],nm='Circ. I Secc. A Mz. 3 Parc. 1c, 1d y 1e (antes 1a)',tipo='División')
p(57,'A 300 282,o 334 281,a 478 283,b 610 281,c 738 281,B 845 281,C 887 812,D 343 813,l 334 684,r 876 683,d 506 683,e 636 683,g 763 683,n 302 308','A-o 3,o-a 10.8,a-b 10,b-c 10,c-B 8,A-n 3,o-n 4.08,n-l 28.6,l-D 10,D-C 41.94,C-r 10,r-B 31.06,l-d 13.78,d-e 9.98,e-g 9.98,g-r 8.16,a-d 31.42,b-e 31.29,c-g 31.16','n-A-o 85 51 06,c-B-r 94 23 46,l-D-C 93 24 20,D-C-r 86 20 48',
'perimetro|1|A o a b c B r C D l n|1725.98;lote|1a|o a d l n|428.80;lote|1b|a b e d|312.47;lote|1c|b c g e|311.22;lote|1d|c B r g|250.63;lote|15|l d e g r C D|418.40;ochava|Ochava|A o n|4.46',rot=-20,col='A-o-a-b-c-B,A-n-l-D,B-r-C,l-d-e-g-r',wh=(2000,1622),
t='Tomás Dércole y Di Mille',f='21 ago. 1964',y=1964,pr=BR,o='Mensura y división en 5 parcelas',l='Esquina de Belgrano e Italia',sup=1725.98,pd=[2274],nm='Circ. I Secc. A Mz. 75 Parc. 1a, 1b, 1c, 1d y 15 (antes 1)',tipo='División',obs=tit('148,91'))
p(58,'D 620 336,C 869 325,r 915 685,n 957 998,B 963 1053,o 911 1051,A 695 1049,l 657 691','C-D 14.2,C-r 20.7,r-n 17.7,n-B 3,B-o 3,o-n 3.96,o-A 11.9,A-l 20.14,l-D 20.66,l-r 14.53','l-D-C 85 46 16,D-C-r 95 07 32,l-A-o 96 19 36,n-B-o 82 46 36',
'perimetro|5|D C r n B o A l|594.80;lote|5a|D C r l|296.02;lote|5b|l r n o A|294.33;ochava|Ochava|n B o|4.45',rot=-20,col='C-r-n-B,B-o-A,A-l-D',wh=(2000,1685),
t='Ángela María Briatore de Albeverio',f='12 set. 1964',y=1964,pr=BR,o='Mensura y división en 2 parcelas',l='Esquina de avenida España y Alsina',sup=594.80,pd=[2014],nm='Circ. I Secc. A Mz. 98 Parc. 5a y 5b (antes 5)',tipo='División',obs=tit('154,20'))
p(59,'B 537 257,C 717 257,r 686 715,D 651 1200,A 488 1199,l 516 715','B-C 16.15,C-r 40,r-D 42.7,A-D 14.15,A-l 42.56,l-B 39.94,l-r 15.18','l-B-C 92 43 48,B-C-r 85 53 20,l-A-D 87 33 54,A-D-r 93 48 54',
'perimetro|3|B C r D A l|1248.45;lote|3b|B C r l|624.74;lote|3a|l r D A|623.71',rot=70,col='C-r-D,A-l-B',wh=(2070,1776),
t='Rafael Domingo, Lucía Candelaria, Antonio Higinio y José Faustino Puyella y Stabile y Amalia Gervasia Stabile de Puyella',f='15 ago. 1964',y=1964,pr=BR,o='Mensura y división en 2 parcelas',l='Francia y Bernardo de Irigoyen, entre Quintana y Pellegrini',sup=1248.45,pd=[4546],nm='Circ. I Secc. B Mz. 115 Parc. 3a y 3b (antes 3)',tipo='División')
cro='Margarita Gallo de Crosetti y María, Margarita Juana, Ana Teresa, Gerónimo José, Guillermo Félix, Josefa Aurora y Francisco Bartolomé Crosetti y Gallo'
p(60,'C 275 126,o 903 128,B 977 129,n 984 205,a 999 373,b 1026 653,A 1050 908,D 360 930,e 333 672,d 304 392','C-o 27.08,o-B 3,B-n 3,o-n 4.45,n-a 6.26,a-b 10.65,b-A 10.25,A-D 29.8,D-e 10,e-d 10.7,d-C 10.2,d-a 29.94,e-b 29.85','d-C-o 83 50 35,o-B-n 95 45 51,e-D-A 94 47 14,b-A-D 85 36 20',
'perimetro|4|C o B n a b A D e d|910.26;lote|4a|C o n a d|286.34;lote|4b|d a b e|318.33;lote|4c|e b A D|301.12;ochava|Ochava|o B n|4.47',rot=-20,col='C-o-B,B-n-a-b-A,D-e-d-C',wh=(2000,1648),
t=cro,f='14 jul. 1964',y=1964,pr=BR,o='Mensura, unificación y división en 3 parcelas',l='Esquina de Francisco Suero y San Martín',sup=910.26,pd=[2207],nm='Circ. I Secc. A Mz. 8 Parc. 4a, 4b y 4c (antes 4)',tipo='División',obs=tit('171,74'))
p(61,'D 395 637,m 624 637,C 836 637,B 879 1286,k 647 1286,A 426 1286','D-m 9.79,m-C 9.11,B-C 27.75,k-B 9.85,A-k 9.35,A-D 27.7,m-k 27.75','A-D-m 87 12,m-C-B 93 25,D-A-k 92 39,k-B-C 86 44',
'perimetro|7|D m C B k A|527.66;lote|7b|D m k A|264.98;lote|7a|m C B k|262.68',rot=-20,col='D-m-C,A-k-B',wh=(1300,1891),
t=cro,f='10 ago. 1964',y=1964,pr=BR,o='Mensura y división en 2 parcelas',l='Francisco Suero, entre 9 de Julio y San Martín',sup=527.66,pd=[2210],nm='Circ. I Secc. A Mz. 1 Parc. 7a y 7b (antes 7)',tipo='División')
# 62: poligonal por ángulos (a'=a, F'=F)
a=(0,0);M=(187.47,0);N=pol(M,5.76,85.94);O=pol(N,126.24,62.66);Q=pol(O,17.1,29.38);F=pol(a,257.35,29.38)
p(62,pxs(dict(a=a,M=M,N=N,O=O,P=Q,F=F)),'a-F 257.35,F-P 35.5,N-O 126.24,a-M 187.47,O-P 17.1,M-N 5.76','M-a-F 29 22 50,a-M-N 94 03 40,a-F-P 150 37 10','perimetro|124a (parte)|a M N O P F|13239;afectada|Alto nivel de las rutas 7 y 41|a M N O P F|13239',rot=-45,wh=None,
t='Prudencio José Vanini y Ciapessoni',f='oct. 1964',y=1964,pr='Agrim. Jorge L. Chiabrando (Dirección de Vialidad de Buenos Aires)',o='Mensura y desmembramiento para el alto nivel de las rutas 7 y 41',l='Cruce de la Ruta Nacional 7 con la Ruta Provincial 41',sup=13239,pd=[5053],nm='Circ. II Parc. 124a (parte)',tipo='Afectación vial',obs='El remanente, 25.462 m² sin medir, no se dibuja. Planos de referencia: 94-46-1945 y 94-47-1948.')
# 63
G=(0,0);N=(315.71,0)
def sol(L):
    M=pol(N,L,180+98.3611); g=180+98.3611-180+(81.9194); d=180+98.3611+180+81.9194  # rumbo M->S
    dx,dy=math.cos(math.radians(d)),math.sin(math.radians(d)); sx,sy=math.cos(math.radians(-33.8778)),math.sin(math.radians(-33.8778))
    k=(M[0]*sy-M[1]*sx)/(dy*sx-dx*sy); S=(M[0]+k*dx,M[1]+k*dy); return M,S
L0,L1=80,110
for _ in range(50):
    m=(L0+L1)/2; M,S=sol(m)
    if Polygon([G,N,M,S]).area<23719: L0=m
    else: L1=m
LN=m
if __name__=='__main__': print('63: MN',LN,'SM',math.dist(S,M),'GS',math.dist(G,S))
k=.1967;c=lambda x,y:((x-140)*k,(110-y)*k)
Z=dict(G=G,N=N,M=M,S=S,r1=c(150,205),r2=c(210,290),r3=c(330,372),r4=c(430,470),r5=c(530,570),r6=(S[0]-52,S[1]-.2))
p(63,pxs(Z),f'G-N 315.71,S-M {math.dist(S,M):.2f},M-N {LN:.2f}','S-G-N 33 52 40,G-N-M 98 21 40','perimetro|124c (parte)|G N M S r6 r5 r4 r3 r2 r1|26415;afectada|Alto nivel de las rutas 7 y 41|G N M S r6 r5 r4 r3 r2 r1|26415',rot=-45,wh=None,
t='Carlos Vanini y Ciapessoni',f='oct. 1964',y=1964,pr='Agrim. Jorge L. Chiabrando (Dirección de Vialidad de Buenos Aires)',o='Mensura y desmembramiento para el alto nivel de las rutas 7 y 41',l='Cruce de la Ruta Nacional 7 con la Ruta Provincial 41, sobre el arroyo Giles',sup=26415,pd=[5055],nm='Circ. II Parc. 124c (parte)',tipo='Afectación vial',obs='El remanente, 35.773 m² sin medir, no se dibuja. La orilla del arroyo es aproximada. Plano de referencia: 94-46-1945.')
# 64
A=(0,0);B=(485.36,0);D0=pol(A,522.14,116.2392);C=pol(B,467.31,89.75);u=116.2392
A1=(16,0);D2=(D0[0]+16,D0[1]-.02);C1=pol(B,459.81,89.75);D1=pol(A1,522.11-7.5/math.sin(math.radians(63.68)),u)
q=pol(A1,281.77,u);r=pol(B,252.73,89.75);al=lambda P,Q,l:(P[0]+(Q[0]-P[0])*l/math.dist(P,Q),P[1]+(Q[1]-P[1])*l/math.dist(P,Q))
s=al(q,r,270.93);t=al(D1,C1,374.81)
p(64,pxs(dict(A=A,B=B,C=C,D=D0,a=A1,e=D2,c=C1,d=D1,q=q,r=r,s=s,t=t)),'A-B 485.36,B-C 467.31,C-D 718.26,A-D 522.14,a-B 469.36,a-q 281.77,q-d 232.84,d-t 374.81,t-c 324.11,t-s 207.91,q-s 270.93,s-r 324.12,B-r 252.73,r-c 207.08,d-c 698.92','D-A-B 116 14 21,A-B-C 90 15,s-t-d 89 53 47',
'perimetro|600 y 601|A a B r c C e D|281497;lote|600a|d t s q|67252;lote|600d|t c r s|67252;lote|600e|q s r B a|134505;afectada|Calle existente a ceder|A a q d e D|7490;afectada|Media calle a ceder|d t c C e|4981',rot=-43,wh=None,
t='José Ambrosio, Ángela Rosa, María Francisca y Agustín Juan Ceriani y Alpiggiani y José Ambrosio Ceriani y Checchi',f='16 may. 1964',y=1964,pr=BR,o='Mensura, unificación y división en 3 parcelas',l='Cuartel 5º, camino de San Andrés de Giles a Vagues',sup=281497,pd=[3596,3736],nm='Circ. VI Parc. 600a, 600d y 600e (antes 600 y 601)',tipo='División',obs='La 600d se forma con las parcelas provisorias 600b y 601a, y la 600e con la 600c y la 601b.')
# 65: x a lo largo de la ruta (por progresivas), y=0 borde sur
Z=dict(F=(0,0),E=(212.1,0),H=(236,-15),G=(-9.41,-15),B=(30.46,30),A=(222.9,30),D=(238.59,55),C=(46.15,55),I=(344.5,0),J=(384.6,0),K=(415.67,-15),L=(337.51,-15))
p(65,pxs(Z),'A-B 192.44,B-C 29.52,C-D 192.44,A-D 29.52,F-E 212.10,E-H 28.22,G-H 245.41,F-G 17.71,I-J 40.10,J-K 34.50,K-L 78.16,I-L 16.55','C-B-A 57 53 15,F-E-H 147 53 15,I-J-K 154 14,L-I-J 114 58 06',
f'perimetro|13a (parte)|A B C D|4811;perimetro|13b (parte)|F E H G|3431;perimetro|15c (parte)|I J K L|887;afectada|{r7} (parc. 13a)|A B C D|4811;afectada|{r7} (parc. 13b)|F E H G|3431;afectada|{r7} (parc. 15c)|I J K L|887',rot=-12,wh=None,
t='Magdalena María Dandolo y Livanowsky de Barcas',f='abr. 1964',y=1964,pr='Agrim. René P. Cassou (Vialidad Nacional)',o=o7,l=R7+'30.627 a 31.012',sup=9129,pd=[196,1554,7802],nm='Circ. I Secc. D Qta. 8 Parc. 13a, 13b y 15c (parte)',tipo='Afectación vial',obs='Los remanentes no se dibujan. Plano antecedente: 94-1-1958.')
p(66,'A 321 1167,B 911 1170,C 918 1299,D 899 1318,E 352 1318,F 326 1293','A-B 86.6,B-C 18.53,C-D 4.13,D-E 80.6,E-F 4.35,A-F 18.53','F-A-B 87 00,A-B-C 93 00,B-C-D 133 30,C-D-E 133 30,D-E-F 136 30',f'perimetro|Manzana 296 (parte)|A B C D E F|1852.91;afectada|{r7}|A B C D E F|1852.91',rot=-20,wh=(2000,1603),
t='Pedro Lázaro',f='ene. 1964',y=1964,pr='Agrim. René P. Cassou (Vialidad Nacional)',o=o7,l='Ruta Nacional 7, al sur de J. B. Etcheverry',sup=1852.91,pd=[5604],nm='Circ. I Secc. C Mz. 296 (parte)',tipo='Afectación vial',obs='El remanente, 5.618,51 m² según título, no se dibuja.')

from leer import *
P,p=nuevo()
from t1961.a import MQ,pxs
from t1962.b import BR
from t1963.i import D
from t1963.j import CS,OR
R7='Ruta Nacional 7, tramo Luján a San Andrés de Giles, prog. '
nr='El remanente no se dibuja.'
p(7,'F 421 606,E 1127 600,D 1130 668,C 1092 680,B 1097 952,A 509 957','A-B 790.4,B-C 365.4,C-D 50.7,D-E 89.6,E-F 946.6,A-F 488.6','F-A-B 103 14 46,A-F-E 76 23 45,F-E-D 91 19 40,C-D-E 105 53 52,B-C-D 106 25 52,A-B-C 89 33 49',
'perimetro|692a|F E D C B A|403835;lote|692a|F E D C B A|403835',rot=-45,wh=(2110,1736),
t='Ezequiel García Moreno',f='26 ago. 1963',y=1963,pr=BR,o='Mensura parcial',l='Cuartel 6º, camino a San Antonio de Areco',sup=403835,pd=[65],nm='Circ. VII Parc. 692a (antes 692, parte)',tipo='Otra',obs='El remanente (692b), de 51 ha 76 a hasta el arroyo Giles, no se midió y no se dibuja.')
p(8,'A 270 124,B 688 128,C 686 275,h 628 440,D 430 1075,E 259 1077,g 258 440,F 258 330,G 270 328','A-B 525.67,C-h 219.2,D-h 834.72,D-E 213.64,E-g 793.01,g-F 146.12,F-G 3.8,A-G 249.8,g-h 463.82','G-A-B 89 57 10,F-g-h 89 14 00,g-h-D 71 47 40,D-E-g 89 14 00,E-D-h 108 12 20,C-B-A 90 04 50',
'perimetro|589a|A B C h D E g F G|468592;lote|589b|A B C h g F G|200000;lote|589c|g h D E|268592',rot=-28,col='C-h-D,E-g-F',wh=(2000,1580),
t='Pedro Introini y María Luisa Bianchi de Introini',f='20 dic. 1963',y=1963,pr=BR,o='Mensura y subdivisión en 2 parcelas',l='Cuartel 2º, camino a Capilla del Señor',sup=468592,pd=[1484],nm='Circ. VI Parc. 589b y 589c (antes 589a)',tipo='División',obs='Plano de origen: 94-17-1955.')
p(9,'a 570 282,t 737 282,b 903 282,c 870 909,d 882 911,e 881 1009,j 712 1009,g 517 1009,w 713 918,v 703 893,u 707 672','a-t 8.1,t-b 10.9,b-c 35.28,c-d 0.8,d-e 5.48,e-j 9.52,j-g 11.48,g-a 41.4,t-u 21.77,u-v 12.8,v-w 1.1,w-j 5.48','g-a-t 92 48,t-b-c 88 23,a-g-j 85 28,u-t-b 90 11',
'perimetro|5|a t b c d e j g|803.03;lote|5a|t b c d e j w v u|417.36;lote|5b|a t u v w j g|385.67',rot=70,col='a-t-b,e-j-g',wh=(2000,1631),
t='Víctor Esteban, Juan Carlos, Felipe Neri, Pedro Pascual, María Esther y Angélica Elvira Valli y Rossi',f='1 oct. 1963',y=1963,pr=MQ,o='Mensura y división en 2 parcelas',l='San Martín, entre Alsina y Avellaneda',sup=803.03,pd=[2990],nm='Circ. I Secc. A Mz. 93 Parc. 5a y 5b (antes 5)',tipo='División',obs='La mensura da 262,15 m² menos que el título, por el corrimiento de la línea municipal.')
Z={'G':(0,0),'F':(97,0),'C':(181,0),'B':(249.84,0),'A':(264.84,15),'D':(181,15),'E':(97,15),'H':(0,15),'P':(-316.32,0),'O':(-252.02,0),'N':(-237.02,15),'Q':(-316.32,15)}
p(10,pxs(Z),'G-F 97,F-C 84,C-B 68.84,A-B 21.21,A-D 83.84,D-E 84,E-H 97,G-H 15,P-O 64.3,N-O 21.21,N-Q 79.3,P-Q 15,O-G 252.02','A-B-C 135 00,N-O-P 135 00',
'perimetro|Chacra 8, parc. 7, 8 y 9 (parte)|G F C B A D E H|3860;perimetro|Chacra 7, parc. 9 (parte)|P O N Q|1077;afectada|Ruta Nacional 7 (ch. 8, parc. 9)|G F E H|1455;afectada|Ruta Nacional 7 (ch. 8, parc. 8)|F C D E|1260;afectada|Ruta Nacional 7 (ch. 8, parc. 7)|C B A D|1145;afectada|Ruta Nacional 7 (ch. 7, parc. 9)|P O N Q|1077',rot=-58,wh=None,
t='José Gastaldi',f='feb. 1964',y=1964,pr=CS,o='Mensura y afectación para la Ruta 7',l=R7+'27.124 a 27.690',sup=4937,pd=[],nm='Circ. IX Secc. C Ch. 8 Parc. 7, 8 y 9, y Ch. 7 Parc. 9 (parte)',tipo='Afectación vial',obs='Los remanentes no se dibujan. El plano no trae fecha de mensura; se toma la de dibujo.')
Z={'A':(0,15),'B':(100,15),'C':(207.5,15),'F':(0,0),'E':(100,0),'D':(207.5,0)}
p(11,pxs(Z),'A-B 100,B-C 107.5,C-D 15,D-E 107.5,E-F 100,A-F 15,B-E 15','F-A-B 90 00',
'perimetro|3 y 4 (parte)|A B C D E F|3112;afectada|Ruta Nacional 7 (parc. 3)|A B E F|1500;afectada|Ruta Nacional 7 (parc. 4)|B C D E|1612',rot=-19,wh=None,
t='Amelia López de Gallo',f='ene. 1963',y=1963,pr=CS,o='Mensura y afectación para la Ruta 7',l=R7+'28.992 a 29.199',sup=3112,pd=[],nm='Circ. II Secc. A Qta. 5 Parc. 3 y 4 (parte)',tipo='Afectación vial',obs='Los remanentes no se dibujan.')
k=.176; Z={'D':(0,0),'C':(35,0),'B':(70,0),'A':(105,0),'E':(k,15),'F':(35+k,15),'G':(70+k,15),'H':(105+k,15)}
p(12,pxs(Z),'D-C 35,C-B 35,B-A 35,A-H 15,G-H 35,F-G 35,E-F 35,D-E 15,C-F 15,B-G 15','',
'perimetro|1050h, 1050i y 1050j (parte)|D C B A H G F E|1575;afectada|Ruta Nacional 7 (1050j)|D C F E|525;afectada|Ruta Nacional 7 (1050i)|C B G F|525;afectada|Ruta Nacional 7 (1050h)|B A H G|525',rot=-50,wh=None,
t='José Gastaldi',f='feb. 1964',y=1964,pr=CS,o='Mensura y afectación para la Ruta 7',l=R7+'27.693 a 27.798',sup=1575,pd=[5819,5820,5821],nm='Circ. IX Parc. 1050h, 1050i y 1050j (parte)',tipo='Afectación vial',obs='Los remanentes no se dibujan. El plano no trae fecha de mensura; se toma la de dibujo.')
p(13,pxs({'A':(0,0),'B':(0,25),'C':(100,25),'D':(100,0)}),'A-B 25,B-C 100,C-D 25,A-D 100','A-B-C 90 00',
'perimetro|7 (parte)|A B C D|2500;afectada|Ruta Nacional 7|A B C D|2500',rot=-20,wh=None,
t='José Russo',f='ene. 1963',y=1963,pr=OR,o='Mensura y afectación para la Ruta 7',l=R7+'29.099 a 29.199',sup=2500,pd=[5039],nm='Circ. II Secc. A Qta. 2 Parc. 7 (parte)',tipo='Afectación vial',obs=nr)
p(14,'K 746 107,J 1298 108,I 1264 226,H 1031 228,g 988 380,G 944 531,F 826 531,e 870 380,E 878 349,D 750 313,C 778 213,B 697 182,A 718 130','J-K 775.21,I-J 171.58,H-I 325.54,H-g 220.66,g-G 220.95,F-G 165.12,F-e 221,e-E 44.8,D-E 186.05,C-D 147.06,B-C 121.26,A-B 78.43,A-K 50.01,e-g 164.96','K-J-I 73 30 30,J-I-H 106 31 10,F-G-g 106 18 10,G-F-e 73 39 30,C-D-E 90 02 10,A-B-C 84 20 00,A-K-J 138 27 50,K-A-B 153 33 50',
'perimetro|958b, 959 y 960a|K J I H g G F e E D C B A|224746;lote|958c|K J I H g e E D C B A|189776;lote|960d|e g G F|35000',rot=-45,col='H-g-G,F-e-E',wh=(2000,1107),
t='Pascual Rumbula',f='14 jul. 1961',y=1961,pr=MQ,o='Mensura, unificación y subdivisión en 2 parcelas',l='Al sur de la estación Cucullú, entre las vías y el camino a la Ruta 7',sup=224746,pd=[6428,3620,9047],nm='Circ. IX Parc. 958c y 960d (antes 958b, 959 y 960a)',tipo='División')
p(15,'a 273 97,A 392 97,q 443 98,B 862 100,C 983 350,D 920 399,r 610 455,E 463 480,i 315 506','a-A 25.6,A-q 9.47,q-B 89.12,B-C 59.65,C-D 16.53,D-r 66.67,r-E 31.77,A-E 82.39,q-r 83.77,a-i 87.2,i-E 31.86','q-B-C 115 57,B-C-D 101 06 40,C-D-r 153 10 20,r-E-A 90 00,A-a-i 84 09 10,a-i-E 85 36 50',
'perimetro|2|A q B C D r E|7674;lote|2b|A q r E|1666.09;lote|2c|q B C D r|6007.91;existente|2a, ocupado sin título|a A E i|2422.66',rot=-40,col='a-A-q-B,D-r-E-i',wh=(2000,1078),
t='Juan Máximo Alejandro Basso',f='8 jun. 1957',y=1957,pr=MQ,o='Mensura y división en 2 parcelas',l='Prolongación de San Martín, junto a las vías',sup=7674,pd=[2994],nm='Circ. I Secc. A Fr. IX Parc. 2a, 2b y 2c (antes 2)',tipo='División',obs='La 2a figura ocupada sin título y no entra en la superficie de la mensura.')
p(16,'A 682 142,x 915 142,B 937 143,C 941 1084,y 920 1084,D 678 1084,c 681 332,s 915 333,d 681 515,u 917 516,e 680 805,v 918 806','A-x 205.18,x-B 7.5,B-C 728.55,C-y 7.5,D-y 205.18,A-c 141.07,c-d 141.07,d-e 223,e-D 222.94,x-s 141.07,s-u 141.07,u-v 223,v-y 223.39,c-s 205.18,d-u 205.18,e-v 205.18','x-A-c 89 11 55,e-D-y 90 39 30,B-C-y 89 04 10,x-B-C 90 48 05',
'perimetro|525c|A x B C y D e d c|154884;lote|525e|A x s c|28942;lote|525f|c s u d|28942;lote|525g|d u v e|45751;lote|525h|e v y D|45751;afectada|Media calle a ceder|x B C y v u s|5464',rot=47,col='A-x-B,A-c-d-e-D,x-s-u-v-y,C-y-D',wh=(2000,1609),
t='María Aquina Frías y Bravo',f='25 feb. 1964',y=1964,pr=MQ,o='Mensura y división en 4 parcelas',l='Cuartel 4º, cerca de la estación Espora',sup=154884,pd=[8521],nm='Circ. V Parc. 525e, 525f, 525g y 525h (antes 525c)',tipo='División',obs='Un agregado de 1965 corrige la designación de las parcelas. Plano de origen: 94-40-1955.')

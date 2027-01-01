from leer import *
P,p=nuevo()
from t1961.a import MQ,pxs
from t1962.b import BR
from t1963.i import D
from t1964.b import CS,OR,R7,nr
import math
o7='Mensura y afectación para la Ruta 7';r7='Ruta Nacional 7'
Z=dict(B=(0,0),A=(594.6,0),D=(150,17.99),C=(-15.76,4.17))
p(37,pxs(Z),'A-B 594.6,B-C 16.3,C-D 166.34,A-D 444.96','B-A-D 2 19,A-B-C 165 11 30,B-C-D 19 34 30,C-D-A 172 55',f'perimetro|1016a (parte)|A B C D|5803;afectada|{r7}|A B C D|5803',rot=-51,wh=None,
t='Beatriz María Bonetti y Colombo',f='ene. 1964',y=1964,pr=CS,o=o7,l=R7+'22.131 a 22.726',sup=5803,pd=[174],nm='Circ. IX Parc. 1016a (parte)',tipo='Afectación vial',obs=nr+' Plano antecedente: 94-8-1953.')
T=1333.5;Z=dict(A=(0,T),B=(347.5,T),C=(347.5,1.7),D=(0,0),a=(7.5,T),d=(7.5,.04))
L='cdefghjkmnpr';g=[]
for i in range(1,12): Z[f'i{i}']=(7.5,T-111.05*i);Z[f'e{i}']=(347.5,T-111.05*i)
Z.update(u1=(7.5,T-666.3+7.5),v1=(347.5,T-666.3+7.5),u2=(7.5,T-666.3-7.5),v2=(347.5,T-666.3-7.5),w1=(7.5,7.54),w2=(347.5,9.2))
N=['a']+[f'i{i}' for i in range(1,12)]+['d'];M=['B']+[f'e{i}' for i in range(1,12)]+['C']
p(38,pxs(Z),'A-B 347.5,B-C 1331.8,C-D 347.5,A-D 1333.5,a-B 340,a-i1 111.05,i11-d 111.91,e11-C 110.25','A-D-C 89 43 10',
';'.join(['perimetro|1795b|A a '+' '.join(['B']+M[1:])+' d D|463095']+[f'lote|1795{c}|{N[i]} {M[i]} {M[i+1]} {N[i+1]}|{37767 if c=="r" else 37757}' for i,c in enumerate(L)]+['afectada|Media calle a ceder|A a '+' '.join(N[1:])+' D|10001','afectada|Reserva para futura calle|u1 v1 v2 u2|5100','afectada|Reserva para futura media calle|w1 w2 C d|2550']),rot=-29,wh=None,
t='Ángel Pruzzo',f='20 mar. 1964',y=1964,pr=MQ,o='Mensura y división en 12 parcelas',l='Camino entre el arroyo del Sauce y el límite del partido, al oeste de San Andrés de Giles',sup=463095,pd=[3982],nm='Circ. XIV Parc. 1795c a 1795r (antes 1795b)',tipo='División',obs='Las dos reservas para futuras calles quedan dentro de las parcelas h, j y r.')
Z=dict(C=(0,0),B=(185.9,0),A=(186.32,35))
p(39,pxs(Z),'A-B 35,B-C 185.9,A-C 189.58','A-B-C 90 41 30,C-A-B 78 40 10',f'perimetro|1049 (parte)|A B C|3253;afectada|{r7}|A B C|3253',rot=-50,wh=None,
t='Saturnino Miguel Carrega y Freggiaro',f='ene. 1963',y=1963,pr=CS,o=o7,l='Ruta Nacional 7, tramo Luján a San Andrés de Giles',sup=3253,pd=[269],nm='Circ. IX Parc. 1049 (parte)',tipo='Afectación vial',obs=nr)
p(40,'P 313 577,Q 690 580,R 818 577,S 806 834,T 682 834,o 345 835,c 310 835,n 310 797','P-Q 28.23,Q-R 10.01,R-S 20.25,S-T 10.01,T-o 25.71,o-c 3,c-n 3,n-P 17.41,n-o 4.09,Q-T 20.28','n-P-Q 93 58,Q-R-S 87 22,R-S-T 92 50',
'perimetro|7|P Q R S T o c n|780.96;lote|7b|P Q T o n|573.82;lote|7a|Q R S T|202.65;ochava|Ochava|o c n|4.49',rot=70,col='P-Q-R,S-T-o-c,c-n-P',wh=(2000,1605),
t='Enriqueta Tambutti de Bava',f='1 mar. 1964',y=1964,pr=MQ,o='Mensura y división en 2 parcelas',l='Esquina de Moreno y Chacabuco',sup=780.96,pd=[2449],nm='Circ. I Secc. A Mz. 46 Parc. 7a y 7b (antes 7)',tipo='División',obs='Mide 62 m² menos que el título, por el corrimiento de la línea municipal.')
p(41,'J 656 319,N 672 323,I 1128 509,H 1203 525,E 1203 1130,F 1008 1135,G 804 860,M 692 737,K 680 727,A 675 722,a 676 755,m 694 772,r1 733 819,r2 772 845,r3 819 905,r4 836 939,r5 862 978,r6 888 1017,r7 931 1068,r8 965 1116,r9 989 1137','J-N 8.25,N-I 390.12,H-I 59.8,E-H 464.04,E-F 154,F-G 264.8,G-M 158.17,J-A 306.64,N-M 310.22,A-K 2.73,K-M 7.7,A-a 27.82,M-m 29.43','A-J-N 65 25',
'perimetro|1440|J N I H E F r9 r8 r7 r6 r5 r4 r3 G r2 r1 m a A|183907.5;lote|1440 (nuevo remanente)|N I H E F r9 r8 r7 r6 r5 r4 r3 G r2 r1 m M|181379.5;afectada|Media calle a ceder|J N M m a A|2528',rot=-51,col='J-N-I,J-A-a,N-M-m',wh=(2000,1254),
t='Pedro Wynne y Heavy',f='abr. 1964',y=1964,pr='Ing. Toribio J. Mosca',o='Mensura para ceder media calle',l='Ruta Provincial 41, km 7,151, junto al arroyo Orrego',sup=183907.5,pd=[3894],nm='Circ. XI Parc. 1440',tipo='Otra',obs='Solo se midió la media calle; el remanente está calculado sobre el plano 94-24-1963. La media calle da salida a la Ruta 41 a la parcela del otro lado del arroyo. La orilla es aproximada.')
Z=dict(A=(0,15),B=(100,15),E=(200,15),D=(0,0),C=(100,0),F=(200,0))
p(42,pxs(Z),'A-B 100,B-E 100,E-F 15,C-F 100,C-D 100,A-D 15,B-C 15','D-A-B 90 00',f'perimetro|1 y 2 (parte)|A B E F C D|3000;afectada|{r7} (parc. 1)|A B C D|1500;afectada|{r7} (parc. 2)|B E F C|1500',rot=-20,wh=None,
t='Luis Antonio García',f='jun. 1964',y=1964,pr=OR,o=o7,l=R7+'29.199 a 29.399',sup=3000,pd=[8821],nm='Circ. II Secc. A Qta. 5 Parc. 1 y 2 (parte)',tipo='Afectación vial',obs='Los remanentes no se dibujan. El plano cita las partidas 8821 y 8832.')
Z=dict(A=(0,0),B=(0,25),C=(100,25),D=(100,0))
p(43,pxs(Z),'A-B 25,B-C 100,C-D 25,A-D 100','A-B-C 90 00',f'perimetro|5 (parte)|A B C D|2500;afectada|{r7}|A B C D|2500',rot=-20,wh=None,
t='Isabel Catalina Vispo de Souhilar, Elsa Raquel y Marta Isabel Souhilar y Vispo',f='dic. 1963',y=1963,pr=CS,o=o7,l=R7+'29.729 a 29.829',sup=2500,pd=[8849],nm='Circ. II Secc. A Fr. V Parc. 5 (parte)',tipo='Afectación vial',obs=nr)
Z=dict(A=(0,0),D=(200,0),B=(0,-15),C=(200,-15),E=(215,0),H=(315,0),I=(415,0),F=(215,-25),G=(315,-25),J=(415,-25))
p(44,pxs(Z),'A-D 200,A-B 15,C-D 15,B-C 200,D-E 15,E-H 100,H-I 100,E-F 25,F-G 100,G-J 100,I-J 25,G-H 25','D-A-B 90 00',f'perimetro|Quinta 3, parc. 6 (parte)|A D C B|3000;perimetro|Quinta 4, parc. 1 y 2 (parte)|E H I J G F|5000;afectada|{r7} (qta. 3, parc. 6)|A D C B|3000;afectada|{r7} (qta. 4, parc. 1)|E H G F|2500;afectada|{r7} (qta. 4, parc. 2)|H I J G|2500',rot=-20,wh=None,
t='Ernesto, Leonardo y Emilio Oliva',f='dic. 1963',y=1963,pr=CS,o=o7,l=R7+'29.514 a 29.929',sup=8000,pd=[8807,5040,8812],nm='Circ. II Secc. A Qta. 3 Parc. 6 y Qta. 4 Parc. 1 y 2 (parte)',tipo='Afectación vial',obs='Los remanentes no se dibujan.')
p(45,'A 195 1405,h 321 1405,F 453 1405,f 453 1247,E 457 418,D 425 418,C 407 74,B 206 78,a 197 1247,g 321 1247','A-h 122.89,h-F 122.89,F-f 150,f-E 783.07,D-E 32.5,C-D 326,B-C 193.12,A-a 150,a-B 1106.84,a-g 122.89,g-f 122.89,g-h 150','B-A-F 89 00,A-B-C 91 31 11,B-C-D 92 01 52,D-E-F 88 38 26',
'perimetro|1050u|A h F f E D C B a|295244;lote|1050x|A h g a|18431;lote|1050w|h F f g|18431;lote|1050v|a g f E D C B|258382',rot=-58,col='A-h-F,a-g-f,A-a-B,F-f-E',wh=(1999,1612),
t='José Carlos Carrega y Freggiaro',f='4 may. 1964',y=1964,pr=BR,o='Mensura y división en 3 parcelas',l='Ruta Nacional 7, km 97, calle colectora',sup=295244,pd=[5818],nm='Circ. IX Parc. 1050v, 1050w y 1050x (antes 1050u)',tipo='División',obs='Plano de origen: 94-2-1964.')
p(46,'D 405 150,A 978 155,B 807 742,C 234 742,d 355 327,a 928 327,e 295 534,b 866 540','A-D 325.54,A-a 103.44,a-b 123,b-B 123.11,B-C 324.06,C-e 123.38,e-d 122.87,d-D 102.4,a-d 324.89,b-e 324.42','C-D-A 106 18 40,D-A-B 73 28 50,A-B-C 106 25 50,B-C-D 73 46 40',
'perimetro|960b|A a b B C e d D|108792;lote|960e|D A a d|32119;lote|960f|d a b e|38316;lote|960g|e b B C|38357',rot=-56,col='D-d-e-C,A-a-b-B',wh=(2000,1640),
t='Domingo Emilio, Silverio Eleuterio y Héctor Segundo Busca',f='4 jul. 1964',y=1964,pr=MQ,o='Mensura y división en 3 parcelas',l='Camino de la Ruta 7 a la estación Cucullú, a 1.200 m de la estación',sup=108792,pd=[268],nm='Circ. IX Parc. 960e, 960f y 960g (antes 960b)',tipo='División',obs='Plano de origen: 94-28-1957. Linda con el 94-14-1964.')
p(47,'P 563 256,o 805 256,c 826 256,q 824 277,r 859 729,l 598 729,S 606 864,u 847 869,k 867 870,v 866 848','P-o 37.8,o-c 3,c-q 3,o-q 4.38,q-r 64.72,r-v 17,v-k 3,k-u 3,u-v 4.03,u-S 37,S-l 20.02,l-P 66.38,l-r 40.21','l-P-o 85 45 40,o-c-q 93 38 30,l-S-u 96 13 10,u-k-v 84 22 40',
'perimetro|2|P o c q r v k u S l|3503.37;lote|2a|P o q r l|2700.79;lote|2b|l r v u S|793.61;ochava|Ochava noreste|o c q|4.49;ochava|Ochava sudeste|v k u|4.48',rot=-20,col='P-o-c,c-q-r-v-k,S-u-k,P-l-S',wh=(2000,1608),
t='Elsa Beatriz Gobetti de Chimente',f='13 may. 1964',y=1964,pr=MQ,o='Mensura y división en 2 parcelas',l='José Pichetto, San Lorenzo y avenida 25 de Mayo',sup=3503.37,pd=[3059],nm='Circ. I Secc. B Mz. 177 Parc. 2a y 2b (antes 2)',tipo='División',obs='Mide 246 m² menos que el título, por el corrimiento de la línea municipal.')
p(48,'P 778 464,Q 934 459,R 967 853,S 810 852,v 979 983,k 982 1023,u 941 1023,T 824 1023','P-Q 12,Q-R 30.05,R-v 10.05,v-k 3,k-u 3,u-v 4.09,T-u 9,S-T 13.06,P-S 29.59,R-S 12.1','S-P-Q 91 26 40,P-Q-R 88 07 40,S-T-u 95 27,u-k-v 84 58 40',
'perimetro|4|P Q R v k u T S|513.22;lote|4a|P Q R S|356.57;lote|4b|S R v u T|152.16;ochava|Ochava|v k u|4.49',rot=-20,col='Q-R-v-k,k-u-T,T-S-P',wh=(2000,1613),
t='Juan Andrés Duche',f='20 jul. 1964',y=1964,pr=MQ,o='Mensura y división en 2 parcelas',l='Esquina de avenida España y J. B. Etcheverry',sup=513.22,pd=[3614],nm='Circ. I Secc. B Mz. 158 Parc. 4a y 4b (antes 4)',tipo='División',obs='Mide 424 m² menos que el título, por el corrimiento de la línea municipal.')
p(49,'A 680 687,b 1056 686,B 1084 686,C 1083 1308,c 1060 1308,k 806 1308,D 680 1308,e 680 703,g 806 703,f 1056 703','A-b 323.1,b-B 7,B-C 542.94,C-c 7,c-k 218.72,k-D 104.38,D-e 532.66,A-e 7.5,e-g 104.38,g-f 218.72,g-k 533.55,f-c 535.44,b-f 7.5','A-D-k 90 30,C-c-f 90 30',
'perimetro|1377|A b B C c k D e|178776;lote|1377a|e g k D|55645;lote|1377b|g f c k|116905;afectada|Media calle a ceder|A b f g e|2424;afectada|Calle existente a ceder|b B C c f|3802',rot=-56,col='A-b-B,e-g-f,D-k-c-C,A-e-D,b-f-c',wh=(2000,1411),
t='Domingo Emilio, Antonio Guillermo y Amadeo Luis Moavro',f='jul. 1964',y=1964,pr='Ing. Toribio J. Mosca',o='Mensura y división en 2 parcelas',l='Cerca de Villa Espil, en el límite con Mercedes',sup=178776,pd=[1136],nm='Circ. XI Parc. 1377a y 1377b (antes 1377)',tipo='División',obs='La 1377a se anexa a la 1376 y forma la 1376a. El plano anota como origen la parcela 1376.')
p(50,'F 352 578,E 1012 577,D 1014 637,C 981 647,q 981 757,B 981 904,A 433 904,p 397 760','E-F 946.6,D-E 89.6,C-D 50.7,C-q 156.6,q-B 208.8,A-B 790.4,A-p 214.5,p-F 274.1,p-q 837.96','A-F-E 76 23 45,F-A-B 103 14 46,A-B-C 89 33 49',
'perimetro|692a|F E D C q B A p|403835;lote|692c|F E D C q p|233835;lote|692d|p q B A|170000',rot=-49,col='C-q-B,A-p-F',wh=(2000,1631),
t='Ezequiel García Moreno',f='8 may. 1964',y=1964,pr=BR,o='Mensura y división en 2 parcelas',l='Cuartel 6º, camino a San Antonio de Areco, a 6 km de Azcuénaga',sup=403835,pd=[65],nm='Circ. VII Parc. 692c y 692d (antes 692a)',tipo='División',obs='Plano de origen: 94-7-1964.')
p(51,'P 514 437,Q 761 437,R 798 1028,S 548 1025,a 530 608,b 562 608,c 563 634,d 745 632,e 763 1027','P-Q 12,Q-R 27.7,R-e 1.5,e-S 10.5,S-a 20,a-P 7.7,a-b 2,b-c 1.5,c-d 8.5,d-e 18.5','P-Q-R 94 20,Q-R-e 85 40,a-S-e 94 20',
'perimetro|13|P Q R e S a|331.45;lote|13a|P Q R e d c b a|134.76;lote|13b|a b c d e S|196.69',rot=-20,col='S-e-R,P-a-S',wh=(2000,1625),
t='Rosa Bianchini de Ferretti',f='13 may. 1964',y=1964,pr=MQ,o='Mensura y división en 2 parcelas',l='Rawson, entre Rivadavia y 25 de Mayo',sup=331.45,pd=[2848],nm='Circ. I Secc. B Mz. 143 Parc. 13a y 13b (antes 13)',tipo='División')

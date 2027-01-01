from leer import *
P,p=nuevo()
from t1961.a import pxs
from t1962.b import BR
from t1963.i import D
from t1964.b import CS,OR,R7,nr
import math
s,c=math.sin(math.radians(53.367)),math.cos(math.radians(53.367))
H=(0,664.21);U=lambda d:(H[0]+d*s,H[1]+d*c)
Z=dict(M=(-5,0),N=(0,0),O=(2.5,0),R=(375.9,0),H=H,C=(-5,664.21),P=(2.5,666.07),J=U(44.57),G=U(49.29),I=U(69.49),F=(0,687.45),T=(-5,674.41),K=(-10,685.88),j=(-10,674.41))
Z['E']=(76.61,699.4);Z['Q']=(375.9,609.66);Z['S']=(375.9,588.78)
for i in range(1,5): Z[f'a{i}']=(2.5,118.13*i);Z[f'b{i}']=(375.9,118.13*i)
Z['x']=(150.95,472.52);Z['y']=(150.95,656.2)
p(27,pxs(Z),'M-N 5,N-O 2.5,O-R 373.4,H-N 664.21,O-P 666.07,P-J 41.45,J-S 355.15,Q-S 20.88,R-S 588.78,E-Q 312.5,F-H 23.24,C-T 10.2,F-K 10.12,K-j 11.46,E-G 37.6,F-G 39.94,H-P 3.12,G-J 4.72,J-y 120.28,x-y 183.67,a4-x 148.45,a4-P 193.57,S-b4 116.28,a1-b1 373.4','P-J-S 126 38,J-S-R 106 44',
';'.join(['perimetro|1462 y 1445d (remanentes)|M C T j K F G E Q S b4 b3 b2 b1 R O N|252790','lote|1445e|a4 P J y x|30000','lote|1445f|x y S b4|33737','lote|1462a|a3 a4 x b4 b3|44108','lote|1462b|a2 a3 b3 b2|44108','lote|1462c|a1 a2 b2 b1|44108','lote|1462d|O a1 b1 R|44108',
'afectada|Calle existente a ceder|M N H C|3321','afectada|Ensanche de calle|N O P H|1663','afectada|Triángulo de visibilidad|H F G|460','afectada|Triángulo de visibilidad (uso público)|C H F K j T|173','afectada|Calle colectora|J G E Q S|6545']),rot=-59,wh=None,
t='Pedro Echenique y Rosario Josefa Falabella de Echenique',f='15 ene. 1964',y=1964,pr='Ing. Raúl A. Fernández',o='Mensura, unificación y división en 6 parcelas',l='Cuartel X, camino a Mercedes',sup=252790,pd=[7138,3904],nm='Circ. XI Parc. 1445e, 1445f y 1462a a 1462d (antes 1462 y 1445d)',tipo='División',obs='Cede la calle existente, su ensanche, el triángulo de visibilidad y la calle colectora: 12.621 m². El triángulo de la esquina ya desmembrado por el plano 94-35-1963 no se dibuja. El plano anota 919 m² al triángulo de visibilidad, el doble de lo que dan sus medidas (460 m²).')
p(28,'A 452 1057,f 629 1057,r 1028 1060,B 1069 1060,s 1066 1026,C 1050 806,g 616 802,D 450 799','A-f 11.6,f-r 27.33,r-B 3,B-s 3,s-r 4.04,s-C 14.53,C-g 29.32,g-D 11.6,A-D 17.22,f-g 17.28','A-D-g 88 27 32,D-A-f 91 52 56,f-B-s 84 50 30',
'perimetro|7|A f r B s C g D|718.22;lote|7b|A f g D|200;lote|7a|f r s C g|513.76;ochava|Ochava|r B s|4.46',rot=-20,col='A-f-r-B,D-g-C,C-s-B',wh=(1300,1891),
t='Pedro Crinigan',f='30 abr. 1964',y=1964,pr=BR,o='Mensura y división en 2 parcelas',l='Esquina de Rawson y San Martín',sup=718.22,pd=[3631],nm='Circ. I Secc. B Mz. 141 Parc. 7a y 7b (antes 7)',tipo='División',obs='Mide 166,36 m² menos que el título, por la modificación de la línea municipal.')
p(29,'A 484 523,m 633 535,B 811 546,C 811 815,D 633 806,E 633 1131,F 484 1120','A-m 10,m-B 12,B-C 18.15,C-D 12,D-m 18.5,D-E 22,E-F 10,A-F 40.45','m-A-F 85 11 12,A-F-E 94 58 02,F-E-D 85 02 20',
'perimetro|5|A m B C D E F|622.58;lote|5a|A m D E F|403.32;lote|5b|m B C D|219.26',rot=-20,col='A-m-B,m-D-E',wh=(1300,1891),
t='Roberto Oscar Ferreyra',f='18 abr. 1964',y=1964,pr=BR,o='Mensura y división en 2 parcelas',l='Domingo Hidalgo, entre Bernardo de Irigoyen y 9 de Julio',sup=622.58,pd=[2333],nm='Circ. I Secc. A Mz. 17 Parc. 5a y 5b (antes 5)',tipo='División')
def V(n,Z,L,G,nm,sup,**k):
    v=' '.join(k.pop('v').split()); par=k.pop('par')
    p(n,pxs(Z),L,G,f'perimetro|{par} (parte)|{v}|{sup};afectada|Ruta Nacional 7|{v}|{sup}',wh=None,o='Mensura y afectación para la Ruta 7',sup=sup,nm=nm,tipo='Afectación vial',**k)
r=lambda a,b,cc,d,w,h:({a:(w,0),b:(0,0),cc:(0,h),d:(w,h)},f'{a}-{b} {w},{b}-{cc} {h},{cc}-{d} {w},{a}-{d} {h}',f'{a}-{b}-{cc} 90 00')
V(30,*r('A','B','C','D',100,25),'Circ. II Secc. A Qta. 1 Parc. 6 (parte)',2500,v='A B C D',par='6',rot=-20,t='Héctor Elvesio Guillet',f='jun. 1963',y=1963,pr=CS,l=R7+'29.414 a 29.514',pd=[8784],obs=nr)
V(31,*r('D','A','B','C',100,25),'Circ. II Secc. A Qta. 4 Parc. 3 (parte)',2500,v='A B C D',par='3',rot=-20,t='Joaquín Condesse',f='may. 1963',y=1963,pr=CS,l=R7+'29.414 a 29.514',pd=[8813],obs=nr+' El plano cita la partida 5040.')
V(32,*r('D','A','B','C',100,25),'Circ. II Secc. A Fr. V Parc. 6 (parte)',2500,v='A B C D',par='6',rot=-20,t='Eduardo Faustino Rodríguez',f='may. 1963',y=1963,pr=CS,l=R7+'29.829 a 29.929',pd=[8850],obs=nr+' El plano cita la partida 5039.')
V(33,dict(A=(0,0),B=(0,40.27),C=(140.21,49.91),D=(141.86,48.41),E=(97.9,0)),'A-B 40.27,B-C 140.53,C-D 2.23,D-E 65.39,A-E 97.9','E-A-B 90 00,A-B-C 93 53,B-C-D 133 52 20,A-E-D 132 14 40','Circ. II Secc. A Fr. VI Parc. 6 (parte)',5339,v='A B C D E',par='6',rot=-15,t='Armando Feliciano Alvis',f='dic. 1963',y=1963,pr=OR,l=R7+'28.776 a 28.874',pd=[8858],obs=nr)
Z=dict(B=(0,0),A=(27.77,0));Z['E']=D(Z['A'],115.8,485.47);Z['D']=(Z['E'][0]-20.08,Z['E'][1]);Z['C']=D(Z['D'],-89.68,16)
V(34,Z,'A-B 27.77,B-C 467.5,C-D 16,D-E 20.08,A-E 485.47','A-B-C 115 48,D-E-A 115 27,C-D-E 90 19','Circ. II Parc. 83a (parte)',12087,v='A B C D E',par='83a',rot=48,t='Laura Blanca Guevara y Pichetto de Guevara Lynch',f='dic. 1963',y=1963,pr=CS,l=R7+'30.161 a 30.628',pd=[5038],obs=nr)
V(35,dict(A=(0,0),B=(-49.81,0),C=(-64.81,15),D=(0,15)),'A-B 49.81,B-C 21.21,C-D 64.81,A-D 15','A-B-C 135 00','Circ. IX Secc. C Ch. 8 Parc. 11 (parte)',860,v='A B C D',par='11',rot=-58,t='Rodolfo Oscar Malvicini, Miguel Miano, Horacio José Spalla y José Manuel González',f='jun. 1963',y=1963,pr=CS,l=R7+'27.460 a 27.510',pd=[9178],obs=nr)
V(36,*r('A','B','C','D',97,15),'Circ. IX Secc. C Ch. 8 Parc. 10 (parte)',1455,v='A B C D',par='10',rot=-58,t='José Gastaldi',f='ene. 1963',y=1963,pr=CS,l=R7+'27.373 a 27.470',pd=[9177],obs=nr)

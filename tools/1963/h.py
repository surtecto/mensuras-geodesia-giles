import math
from leer import *; P,p=nuevo()
from t1961.a import MQ,FR,CH,pxs
from t1962.b import BR
r=math.radians
def cuad(ab,ad,dc,ta,td):
    Y={'A':(0,0),'D':(ad,0)}
    Y['B']=(ab*math.cos(r(ta)),ab*math.sin(r(ta))); Y['C']=(ad-dc*math.cos(r(td)),dc*math.sin(r(td)))
    Y['m']=(-7.5,0); Y['n']=(Y['B'][0]-7.5,Y['B'][1]); return Y
ob='La calle a librar, de 7,50 m, queda fuera de la superficie mensurada.'
p(58,pxs(cuad(460.67,721.8,460.74,90.4958,88.8333)),'A-B 460.67,B-C 716.41,C-D 460.74,A-D 721.8,m-n 460.67','B-A-D 90 29 45,A-B-C 89 30 15,A-D-C 88 50','perimetro|631a (parte)|A B C D|331254;lote|631z|A B C D|331254;afectada|Calle a librar al uso público|m n B A|3455',rot=45,wh=None,
t='Agustín Antonio Lanzoni (poseedor)',f='ago. 1963',y=1963,pr=BR,o='Mensura para posesión treintañal',l='Cuartel 5º, camino a Vagues',sup=331254,pd=[8216],nm='Circ. VI Parc. 631z (antes 631a, parte)',tipo='Otra',obs=ob)
p(59,pxs(cuad(371.02,716.41,371.08,90.4958,88.8333)),'A-B 371.02,B-C 712.06,C-D 371.08,A-D 716.41,m-n 371.02','B-A-D 90 29 45,A-B-C 89 30 15,A-D-C 88 50','perimetro|631a (parte)|A B C D|264984;lote|631aa|A B C D|264984;afectada|Calle a librar al uso público|m n B A|2783',rot=45,wh=None,
t='Ángel Pedro Lanzoni (poseedor)',f='ago. 1963',y=1963,pr=BR,o='Mensura para posesión treintañal',l='Cuartel 5º',sup=264984,pd=[8216],nm='Circ. VI Parc. 631aa (antes 631a, parte)',tipo='Otra',obs=ob)
p(60,'A 495 165,x 587 164,H 855 162,G 859 832,y 591 836,F 500 838,E 499 856,D 266 858,C 265 353,B 495 346','A-x 45.43,x-H 130.87,H-G 325.9,G-y 130.87,y-F 45.43,E-F 9.1,D-E 113,C-D 245.4,B-C 113.6,A-B 87.2,x-y 324.41','C-D-E 89 51 04,B-C-D 90 21 02,x-H-G 89 34 06,H-G-y 89 46 52,A-x-y 89 34 06','perimetro|1822 y 1837|A x H G y F E D C B|85104;lote|1837a|A x y F E D C B|42552;lote|1822a|x H G y|42552',rot=35,col='A-x-H,F-y-G',wh=(2000,1636),
t='Ramón Ciriaco y Martín Horacio Casas y Casas',f='jul. 1963',y=1963,pr=BR,o='Mensura, unificación y subdivisión en 2 parcelas',l='Cuartel 5º',sup=85104,pd=[306,304],nm='Circ. XIV Parc. 1822a y 1837a (antes 1822 y 1837)',tipo='División')
V={'A':(0,0),'B':(86.6,0)}
V['D']=(84.7*math.cos(r(89.8317)),84.7*math.sin(r(89.8317))); V['C']=(86.6-85.4*math.cos(r(90.165)),85.4*math.sin(r(90.165)))
def en(a,b,d):
    a,b=V[a],V[b]; L=math.dist(a,b); return (a[0]+(b[0]-a[0])*d/L,a[1]+(b[1]-a[1])*d/L)
for k,d in (('a0',3),('l1',32.95),('l2',42.95),('l3',52.95),('d0',81.7)): V[k]=en('A','D',d)
for k,d in (('b0',3),('r1',32.7),('r2',42.7),('r3',52.7),('c0',82.4)): V[k]=en('B','C',d)
for i,d in enumerate((3,18.3,28.3,38.3,48.3,58.3,68.3,83.6)): V['s%d'%i]=en('A','B',d); V['n%d'%i]=en('D','C',d)
for k,d in zip('uvwxyz',(18.21,28.21,38.21,48.21,58.21,68.21)): V['j'+k]=en('l1','r1',d)
for k,d in zip('uvwxyz',(18.66,28.66,38.66,48.66,58.66,68.66)): V['k'+k]=en('l3','r3',d)
for k,a,b in (('m1','l1','r1'),('m2','l2','r2'),('m3','l3','r3')): V[k]=en(a,b,43.3)
lot='1|kz n6 n7 c0 r3|586.2;2|m2 m3 r3 r2|433;3|m1 m2 r2 r1|433;4|s6 jz r1 b0 s7|595.85;5|s5 jy jz s6|327.65;6|s4 jx jy s5|327.95;7|s3 jw jx s4|328.25;8|s2 jv jw s3|328.55;9|s1 ju jv s2|328.85;10|a0 l1 ju s1 s0|596.55;11|l1 l2 m2 m1|433;12|l2 l3 m3 m2|433;13|l3 d0 n0 n1 ku|584.03;14|ku n1 n2 kv|320.05;15|kv n2 n3 kw|321.15;16|kw n3 n4 kx|322.25;17|kx n4 n5 ky|323.35;18|ky n5 n6 kz|324.45'
p(61,pxs(V),'A-B 86.6,B-C 85.4,C-D 86.6,A-D 84.7','','perimetro|1 y 2|A s0 s1 s2 s3 s4 s5 s6 s7 B b0 r1 r2 r3 c0 C n7 n6 n5 n4 n3 n2 n1 n0 D d0 l3 l2 l1 a0|7365.09;'+';'.join('lote|'+z for z in lot.split(';'))+';ochava|Ochava 10|A a0 s0|4.5;ochava|Ochava 4|B s7 b0|4.5;ochava|Ochava 1|C c0 n7|4.5;ochava|Ochava 13|D n0 d0|4.5',rot=70,wh=None,
t='José Mones',f='26 jul. 1963',y=1963,pr=BR,o='Mensura y división en 18 parcelas',l='Avenida 25 de Mayo, Francia, Bernardo de Irigoyen y Juan Pérez Ovide',sup=7365.09,pd=[88,1928],nm='Circ. I Secc. B Mz. 178 Parc. 1 a 18 (antes 1 y 2)',tipo='División')
p(62,'A 525 552,B 746 552,C 885 553,D 880 720,E 879 748,F 519 748,G 520 720,H 742 720','A-B 188.9,B-C 119.45,C-D 142.95,D-E 24.65,E-F 308.35,F-G 25.5,G-A 142.1,B-H 142.62,G-H 188.9,H-D 119.45','A-B-H 88 07,B-C-D 88 07,F-E-D 91 53','perimetro|1491b|A B C D E F G|51651;lote|1491h|A B H G|26878;lote|1491j|B C D H|17047;lote|1491k|G H D E F|7726',rot=30,col='A-B-C,C-D-E,F-G-A,G-H-D',wh=(2000,1104),
t='Roberto José Morrow y Maguire',f='18 may. 1963',y=1963,pr='Ing. Luis Alberto Gaynor',o='Mensura, división en 3 parcelas y anexión',l='Cuartel 10º (antes 8º)',sup=51651,pd=[1491],nm='Circ. XI Parc. 1491h, 1491j y 1491k (antes 1491b)',tipo='División',obs='Las tres parcelas se anexan a la 1503p, la 1503r y la 1503v. Se relaciona con los planos 94-12-1963 y 94-43-1962.')
p(63,'B 327 616,x 501 631,y 681 648,o 870 662,A 913 665,q 914 710,D 914 877,v 665 871,u 485 872,C 325 871','B-x 12.6,x-y 12.4,y-o 12.98,o-A 3,A-q 3,q-D 12.05,D-v 17.54,v-u 12.42,u-C 11.24,B-C 17.2,x-u 16.55,y-v 15.89','B-x-u 90,x-y-v 90,B-C-u 91 26 04','perimetro|4|B x y o A q D v u C|660.87;lote|4a|B x u C|200.89;lote|4b|x y v u|201.16;lote|4c|y o q D v|254.32;ochava|Ochava|o A q|4.5',rot=-20,col='B-x-y-o-A,A-q-D,D-v-u-C',wh=(1336,2000),
t='Marta María Grimoldi y Raimondi',f='16 ago. 1963',y=1963,pr=BR,o='Mensura y subdivisión en 3 parcelas',l='Esquina de Sarmiento y Chacabuco',sup=660.87,pd=[2540],nm='Circ. I Secc. A Mz. 46 Parc. 4a, 4b y 4c (antes 4)',tipo='División',obs='El balance de superficies está borroso; el total es la suma de los lotes y la ochava.')
p(64,'B 267 687,C 799 743,m 799 955,D 799 1107,A 267 1075,l 267 931','B-C 41.84,C-m 16.15,m-D 11.95,A-D 41.56,A-l 11.05,l-B 18.52,l-m 41.58','A-B-C 84 14 20,B-C-D 95 23 24,A-D-C 86 33 54,B-A-D 93 46 04','perimetro|9a y 9b|B C m D A l|1198.37;lote|9e|B C m l|720.99;lote|9d|l m D A|477.38',rot=-20,col='C-m-D,A-l-B',wh=(1336,2000),
t='Reinaldo Angiolini',f='14 set. 1963',y=1963,pr=BR,o='Mensura, unificación y subdivisión en 2 parcelas',l='Calle Lavalle, entre Belgrano y Mitre',sup=1198.37,pd=[1893,1894],nm='Circ. I Secc. A Mz. 74 Parc. 9d y 9e (antes 9a y 9b)',tipo='División')
p(65,'a 392 314,b 904 337,c 914 460,d 927 601,e 940 741,f 952 893,g 436 889,h 425 737,i 413 596,j 402 455','a-b 39.84,b-c 9.62,c-d 11.01,d-e 11.01,e-f 12.02,f-g 40.25,g-h 12,h-i 11,i-j 11,j-a 11,j-c 39.81,i-d 39.95,h-e 40.1','b-a-j 82 40,a-b-c 98 04,f-g-h 95 20,e-f-g 83 56,c-j-i 84 40','perimetro|7a|a b c d e f g h i j|1762.92;lote|7e|a b c j|407.79;lote|7d|j c d i|436.77;lote|7c|i d e h|438.35;lote|7b|h e f g|480.01',rot=-20,col='b-c-d-e-f,g-h-i-j-a',wh=(2000,1636),
t='Lorenzo Lázaro',f='31 ago. 1963',y=1963,pr=MQ,o='Mensura y división en 4 parcelas',l='Avenida España, entre Saavedra y Sarmiento',sup=1762.92,pd=[2617],nm='Circ. I Secc. A Mz. 36 Parc. 7b, 7c, 7d y 7e (antes 7a)',tipo='División',obs='Marca una futura línea municipal de la Avenida España, 4,75 a 4,80 m adentro; no extrae superficie.')

from leer import *
P,p=nuevo()
import math
from t1961.a import MQ,pxs
from t1962.b import BR
from t1963.i import D
p(1,'C 418 832,q 538 841,r 656 852,B 892 871,m 892 988,o 892 1172,A 892 1207,x 860 1203,s 655 1178,t 536 1165,D 415 1152,k 656 969','C-q 9.97,q-r 9.97,r-B 20.31,B-m 10,m-o 15.3,o-A 3,x-A 3,s-x 17.8,t-s 10,D-t 10,C-D 26.9,q-t 27.23,r-s 27.56,r-k 9.98,k-s 17.58,k-m 20.45,o-x 3.98','q-C-D 85 54,C-D-t 96 00,r-B-m 95 00,o-A-x 83 06',
'perimetro|4b|C q r B m o A x s t D|1113.12;lote|4f|C q t D|269.16;lote|4e|q r s t|272.44;lote|4c|r B m k|202.95;lote|4d|k m o x s|364.10;ochava|Ochava|o A x|4.47',rot=-20,col='C-q-r-B,B-m-o-A,A-x-s-t-D,r-k-s',wh=(1300, 1891),
t='Mabel Roma Portesi',f='16 oct. 1963',y=1963,pr=BR,o='Mensura y subdivisión en 4 parcelas',l='Esquina de 9 de Julio y Manuel Quintana',sup=1113.12,pd=[2259],nm='Circ. I Secc. B Mz. 116 Parc. 4c, 4d, 4e y 4f (antes 4b)',tipo='División')
p(2,'A 272 1458,B 277 518,I 420 516,C 587 512,D 586 1005,E 456 1008,G 460 765,H 436 765,F 452 1458','A-B 1256.84,B-I 193.12,I-C 225.2,C-D 655.13,D-E 172.5,E-G 328.2,G-H 32.5,H-I 326,E-F 604.87,A-F 245.78','B-A-F 89 00 00,A-F-E 90 59 59',
'perimetro|1050a|A B I C D E F|422021;lote|1050u|A B I H G E F|295242;lote|1050t|I C D E G H|126779',rot=-45,col='B-I-C',wh=(2981, 2495),
t='José Carlos Carrega y Freggiaro',f='17 abr. 1963',y=1963,pr=BR,o='Mensura, subdivisión y anexión',l='Cuartel 8º, Ruta Nacional 7, km 97',sup=422021,pd=[5818],nm='Circ. IX Parc. 1050t y 1050u (antes 1050a)',tipo='División',obs='La 1050t se anexa a la 1033 y forma la 1033a. Plano de origen: 94-16-1951. La calle colectora de 20 m sobre la ruta queda fuera de la mensura.')
p(3,'A 392 566,t 574 580,B 771 595,C 742 1020,f 545 1008,D 333 995,E 333 621','A-t 9.1,t-B 10,B-C 21.88,f-C 9.9,D-f 10.8,D-E 19,A-E 4.11,t-f 21.92','A-B-C 89 44 20,C-D-E 93 09 00,B-C-D 90 29 40,A-t-f 90 00 00',
'perimetro|1b|A t B C f D E|464.62;lote|1d|A t f D E|246.74;lote|1e|t B C f|217.88',rot=-20,col='A-t-B,C-f-D',wh=(1300, 1891),
t='Roberto Lucio Felice',f='2 dic. 1963',y=1963,pr=BR,o='Mensura y subdivisión en 2 parcelas',l='Esquina de Ituzaingó y Juan B. Etcheverry',sup=464.62,pd=[2474],nm='Circ. I Secc. C Mz. 277 Parc. 1d y 1e (antes 1b)',tipo='División',obs='La ochava ya estaba descontada. Plano de origen: 94-73-1961.')
Z={'C':(0,0),'B':(1348.8,0),'A':(2140.75,0),'Q':(2153.75,0),'d':(-15.32,0),'E':(-983.76,0),'e':(-1013.26,0)}
Z['G']=D(Z['C'],101.7147,582.2);Z['H']=(Z['G'][0]+1296.65,Z['G'][1]-1.4);Z['I']=(Z['H'][0]+500.25,Z['H'][1]-.6);Z['i']=(Z['I'][0]+24,Z['I'][1])
Z['F']=D(Z['E'],107.437,596.9);Z['f']=(Z['F'][0]-16.4,Z['F'][1]);Z['L']=(Z['F'][0]+1028.83,Z['F'][1]);Z['K']=D(Z['d'],101.8,7.66);Z['M']=D(Z['E'],107.437,7.86);Z['m']=(Z['M'][0]-27.8,Z['M'][1])
def orilla(p,q,ofs,lado,pre):
    a=math.degrees(math.atan2(q[1]-p[1],q[0]-p[0])); k=[]
    for j,(d,o) in enumerate(ofs): n=f'{pre}{j}'; Z[n]=D(D(p,a,d),a+90*lado,o); k.append(n)
    return k
z1=orilla(Z['E'],Z['F'],[(50,14),(100,18),(150,4.4),(200,33.8),(250,17),(300,11.4),(350,24),(400,21),(450,.6),(500,30),(550,40)],1,'w')
Z['J']=D(Z['I'],-61.6,495.5); a_=math.dist(Z['J'],Z['A'])
z2=orilla(Z['I'],Z['J'],[(50,24),(100,32),(150,40),(200,60),(250,50),(300,50),(350,22),(400,24),(450,30),(495,30)],1,'u')
z3=orilla(Z['J'],Z['A'],[(50,10),(72,0),(80,0),(100,41),(150,53),(200,55),(250,22)],1,'v')
O1=' '.join(z1);O2=' '.join((z2+z3)[::-1])
print('J-A',round(a_,1),'(261.05)')
p(4,pxs(Z),'B-C 1348.8,A-B 791.95,C-G 582.2,E-F 596.9,E-d 968.44,G-H 1296.65,H-I 500.25,F-L 1028.83,C-d 15.32,A-Q 13,I-i 24,F-f 16.4,E-e 29.5,M-m 27.8,E-M 7.86,K-d 7.66','','perimetro|554|e E d C B A Q '+O2+' i I H G L F f '+' '.join(z1[::-1])+' m|1703795;lote|554a|m M K L F f '+' '.join(z1[::-1])+'|573055;lote|554b|C B A Q '+O2+' i I H G|1114527;afectada|Calle abierta a ceder|C G L K d|8732.7;afectada|Media calle abierta a ceder|e E d K M m|7480.3',rot=-23,wh=None,
t='Basilia Melitona y Leonilda Casimira González y de Dios',f='set. 1963',y=1963,pr='Agrim. Jorge Luis Burgueño',o='Mensura de hechos existentes',l='Cuartel 6º, entre el arroyo de la Noria (Suero) y el arroyo Giles',sup=1703795,pd=[806],nm='Circ. VI Parc. 554a y 554b (antes 554)',tipo='División',obs='Las orillas se dibujan con las distancias del plano a la línea poligonal. Hay restricción para construir en franjas de 100 m desde los arroyos.')
p(5,'A 298 128,b 546 128,B 566 128,i 578 472,C 594 960,D 328 960,g 312 472,h 556 472','A-b 120.46,b-B 7.5,g-h 120.45,h-i 7.5,D-g 234.6,A-g 164.45,b-h 164.07,i-C 234.6,C-D 127.95','g-A-b 87 54 30,b-B-i 92 05 30,g-D-C 91 54 30,D-C-i 88 05 30',
'perimetro|1629f|A b B i C D g|51003;lote|1629m|A b h g|19773;lote|1629n|g h i C D|30000;afectada|Media calle a ceder|b B i h|1230',rot=-32,col='A-b-B,g-h-i,A-g-D,B-i-C',wh=(2000,1585),
t='Raymundo René Solari',f='21 ene. 1964',y=1964,pr=MQ,o='Mensura y división en 2 parcelas',l='Estación Azcuénaga',sup=51003,pd=[9677],nm='Circ. XII Parc. 1629m y 1629n (antes 1629f)',tipo='División',obs='Un agregado de 1965 corrige la designación: 1629m y 1629n en lugar de 1629j y 1629h. Plano de origen: 94-13-1960.')
p(6,'F 231 106,f 707 113,E 805 113,D 806 357,c 992 362,C 1010 362,B 1010 618,b 994 617,g 712 609,A 235 600','F-f 540.86,f-E 110.94,E-D 275.2,D-c 223.6,c-C 7.5,B-C 287.7,c-b 287.68,A-g 540.9,g-b 335.98,b-B 7.5,A-F 559.19,g-f 561.66','F-A-g 91 07 25,A-F-f 89 08 16,f-E-D 91 02 53,b-B-C 88 46 24,B-C-c 91 03 02',
'perimetro|1290, 1291 y 1292|F f E D c C B b g A|432259;lote|1291a|F f g A|303076;lote|1292a|f E D c b g|127025;afectada|Media calle a donar|c C B b|2158',rot=-45,col='F-f-E,D-c-C,B-b-g-A',wh=(2000,1656),
t='Fruto Inélido y José María Oberti',f='8 jun. 1963',y=1963,pr=BR,o='Mensura, unificación y división en 2 parcelas',l='Cuartel 10º, camino a Mercedes',sup=432259,pd=[325,327,328],nm='Circ. XI Parc. 1291a y 1292a (antes 1290, 1291 y 1292)',tipo='División')

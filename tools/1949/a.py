from leer import *; import math; P,p=nuevo()
from t1948.a import pxs,ent,pol
from t1948.f import lados
ov='Agrim. Oscar V. Caminos'
p(1,'A 148 874,B 148 547,C 148 427,G 908 1026,H 704 985,D 148 358,F 1914 1229,E 1899 330','A-B 202.57,B-C 76.56,C-G 611.8,B-H 444,A-H 355.58,H-G 134.4,D-C 44.06','B-A-H 101 53,B-C-G 51 36,C-G-H 26 31',
'perimetro|86a|A B C D E F G H|498814.64;afectada|Camino|B C G H|31674;afectada|Puesto caminero (86b)|A B H|35244.52;lote|Remanente|C D E F G|431895.49',rot=None,col='A-B-C-D,A-H-G-F',wh=(1125,2000),
t='Carmen Alejandrina Vildósola de Silva',f='22 dic. 1948',y=1948,pr='Agrim. Florencio Torres (Dirección de Vialidad de Buenos Aires)',o='Desmembración para el camino San Andrés de Giles - San Antonio de Areco y puesto caminero',l='Camino a San Antonio de Areco, lindero con la mensura 94-72-1948',sup=498814.64,pd=[1614],nm='Circ. II Parc. 86a y 86b',tipo='Afectación vial',obs='El camino y el puesto caminero están medidos. El remanente sale del croquis de ubicación.')
p(3,'A 497 703,I 497 751,H 499 971,G 562 971,F 688 998,P 1002 1018,E 1437 1043,D 1502 1044,L 1505 926,M 1442 920,C 1511 781,B 1447 777,J 1006 745,K 1005 796,N 1004 883',
'A-I 4.008,I-H 17.542,H-G 5,G-F 10.5,F-P 25.15,P-E 34.85,E-D 5.1,D-L 10.35,L-C 11.35,M-L 5.1,B-C 5.1,J-B 35.55,A-J 40.95,I-K 40.859,P-K 18.15,P-N 10.777,N-J 11.373,N-M 35.2','I-A-J 84 04 15,A-H-G 90,H-G-F 193 52 55',
'perimetro||A J B C L D E P F G H I|1773.785;lote|1 (4a)|J B C L M N K|458.894;lote|2 (4b)|N M L D E P|422.077;lote|3, para anexar al 1|A J K I|163.0453;lote|4 (10a)|I K N P F G H|729.7687',rot=-12,col='A-I-H,J-K-N-P,D-L-C',wh=(2000,1655),
t='Simón Regino Cruz',f='29 oct. 1948',y=1948,pr=ov,o='División de dos títulos en 4 lotes',l='Entre 9 de Julio y San Martín',sup=1773.785,pd=[3141,2211],nm='Circ. I Secc. A Mz. 54 Parc. 4a, 4b y 10a',tipo='División')
p(4,'A 445 582,L 585 580,B 1223 636,M 1223 870,C 1224 1083,D 445 1021,N 445 814,R 580 812','A-L 5.5,L-B 25.2,A-N 9,N-D 8.2,D-C 30.67,C-M 8.2,M-B 9,N-R 5.5,R-M 25.2','N-A-L 91 51,N-D-C 93 39 50',
'perimetro||A L B M C D N R|519.2375;lote|1 (14)|N R M C D|243.7575;lote|2 (15)|A L B M R N|275.48'.replace('D N R|519','D N|519'),rot=-12,col='A-N-D,B-M-C',wh=(1999,1707),
t='María Clotilde Carnevale de Rodríguez',f='20 oct. 1948',y=1948,pr=ov,o='División en 2 lotes',l='San Martín a 33,90 m de Alsina',sup=519.2375,pd=[3020,3025],nm='Circ. I Secc. B Mz. 106 Parc. 14 y 15',tipo='División')
V={k:(float(x),-float(y)) for k,x,y in (t.split() for t in 'I 332 345,U 550 322,V 607 657,X 347 697,J 349 768,K 729 886,D 950 606,C 951 609,B 1111 577,S 1142 790,L 753 881,T 856 914,R 1150 844,A 1159 898,P 1056 866,N 1015 854,O 1018 875,M 1034 966'.split(','))}
m=lambda a,b,d,D: tuple(V[a][i]+(V[b][i]-V[a][i])*d/D for i in(0,1))
V.update(s4=m('S','B',24.55,122.4),k4=m('K','J',50,223.5),t3=m('T','M',30.63,106.75),o3=m('O','M',15.33,52.6),p2=m('P','A',31.4,61.117),r2=m('R','A',14.96,29.9))
p(6,pxs(V),'J-X 41.165,X-I 197.735,I-U 123.8,U-V 191.46,X-V 149.89,V-D 195.75,D-C 0.5,C-B 94,B-S 122.4,S-R 30.1,R-A 29.9,J-K 223.5,K-L 11.743,L-S 230.257,L-T 60.992,T-M 106.75,M-O 52.6,O-N 12.34,N-P 25.264,P-A 61.117,P-R 55.8,T-O 96.1,S-s4 24.55,K-k4 50,T-t3 30.63,O-o3 15.33,P-p2 31.4,R-r2 14.96','X-I-U 93 23 40,I-U-V 94 15 50,U-V-X 88 12 20,C-B-S 87 33 20,B-S-L 94 41,P-R-A 85 19,O-T-M 29 27 50,T-M-O 63 58 30',
'perimetro||J X I U V D C B s4 S R r2 A p2 P N O o3 M t3 T L K k4|84935.62;lote|1|J X V D C B s4 S L K k4|49087.7;lote|2|P R r2 A p2|831.43;lote|3|T O o3 M t3|2522.9;lote|4 (2a)|X I U V|26560;existente|Ruta 7|L S R P N O T|5933.59;afectada|Ensanche de la Ruta 7, norte|K L S s4 k4|6217.3;afectada|Ensanche de la Ruta 7, sur (a)|T O o3 t3|1240.75;afectada|Ensanche de la Ruta 7, sur (b)|P R r2 p2|643.43',rot=-16,col='J-X-I,K-L-S,L-T-t3-M,N-P-p2-A,N-O-o3-M,B-s4-S-R-r2-A,X-V-D,J-k4-K',wh=(1999,1132),
t='María Angélica, María Elena y Laura Blanca Guevara y Pichetto',f='14 dic. 1948',y=1948,pr=ov,o='División en 4 lotes, atravesados por la Ruta 7',l='Ruta 7 y calle San Martín, junto al Tiro Federal',sup=84935.62,pd=[2547],nm='Circ. I Secc. B Fr. IV Parc. 2a, 3 y 5',tipo='División',obs='Los ensanches de la ruta son los que pedía Vialidad; el plano aclara que todavía no estaban hechos. Las ochavas de los lotes 1 y 2 no se dibujan aparte.')
# 8: en metros, solo la parte de San Andrés de Giles
V={}; V['10']=(0,0); y0=0
for k,d in (('27',560.25),('33',591.6),('44',787.33),('52',931.13),('56',882.62)): y0-=d; V[k]=(0,y0)
V['11']=pol(V['10'],1416.15,-.26); e=266.95
for a,k,d in (('11','32',1034.17),('32','59',307.23),('59','45',594.03),('45','53',932.5),('53','57',892.15)): V[k]=pol(V[a],d,e)
V['34']=(458.4,V['33'][1]); V['30']=pol(V['34'],574.3,73.461); V['31']=pol(V['34'],117.43,73.461); V['28']=pol(V['27'],455.5,-.365); V['29']=pol(V['28'],52.5,57.635)
V['a']=(-16.,0.); V['b']=(-16.,V['56'][1]-18); V['c']=pol(V['57'],18.02,e)
d=lambda a,b,r:print('8',a,b,round(math.dist(V[a],V[b]),2),r)
d('56','57',1216.77); d('44','45',1313.46); d('52','53',1264.05); d('31','32',869.46); d('29','30',160.6)
pg='perimetro|Colonia San Juan, parte de San Andrés de Giles|a 10 11 32 59 45 53 57 c b|5024611;lote|15 (1224a)|10 11 32 31 30 29 28 27|1169391;lote|Reserva (1224b)|27 28 29 30 31 34 33|322731;lote|16 (1224c)|33 34 31 32 59 45 44|1150000;lote|17 (1224d)|44 45 53 52|1200000;lote|18 (1224e)|52 53 57 56|1100000;afectada|Calles interiores|a 10 27 33 44 52 56 57 c b|'
p(8,pxs(V),ent(V,lados(pg)),'',pg,rot=-43.3,col='',wh=None,
t='Banco de la Nación Argentina',f='jul. 1949',y=1949,pr='Agrim. M. Eliseo Antico (Banco de la Nación Argentina)',o='División de la Colonia San Juan, Ley 12.636',l='Límite con Carmen de Areco, junto al Ferrocarril Compañía General Buenos Aires',sup=5024611,nm='Circ. X Parc. 1224a a 1224e',tipo='División',obs='La colonia tiene 1.939 ha; se dibujan las 502 ha que caen en San Andrés de Giles. Los lotes 1 a 14 están en Carmen de Areco.')
p(9,'A 246 657,I 263 502,H 366 457,G 492 510,F 1088 502,E 1340 549,D 1322 831,C 1066 829,B 1071 727,h 383 449,r1 425 478,r2 492 500,r3 558 472,r4 622 450,r5 688 416,r6 753 440,r7 817 469,r8 884 475,r9 947 480,ra 1013 482,rb 1088 486,rc 1138 475,rd 1158 477,re 1220 497,rf 1282 535,rg 1325 532,e 1341 531',
'A-I 59.65,I-H 42.6,H-G 53.9,G-F 226,F-E 98.44,E-D 108.3,D-C 98.2,C-B 39.6,A-B 319,H-h 7','I-A-B 88 24 30,A-I-H 128 16 55,I-H-G 133 31 20,F-E-D 97 33 20',
'perimetro|16|A I H h r1 r2 r3 r4 r5 r6 r7 r8 r9 ra rb rc rd re rf rg e E D C B|40453.68;lote|Polígono medido|A I H G F E D C B|35540.89',rot=78,col='',wh=(2000,909),
t='Sociedad Civil Tiro Federal San Andrés de Giles',f='20 set. 1948',y=1948,pr=ov,o='Mensura por posesión treintañal',l='Arroyo de Giles, calle Francia y 17 de Octubre',sup=40453.68,nm='Circ. I Secc. B Fr. IV Parc. 16',tipo='Otra',obs='Entre el polígono medido y el arroyo hay 4.912,80 m²; el borde del agua sigue las ordenadas del plano.')
p(10,'C 523 700,G 1157 702,B 1590 702,E 546 1003,F 1153 1000,D 561 1239,A 1620 1246','C-G 24.9,G-B 17,C-E 12.1,E-D 9.2,E-F 24,F-G 11.95,D-A 41.7,A-B 21.3','G-C-E 85 42,G-B-A 93 45 30,E-D-A 94 19 10,D-A-B 86 13 20',
'perimetro||C G B A D E|888.13;lote|1 (14a)|D E F G B A|594.505;lote|2 (14b)|C G F E|293.625',rot=-12,col='C-G-B,C-E-D',wh=(2000,1661),
t='Juan Ángel Pontiroli',f='10 dic. 1948',y=1948,pr=ov,o='División en 2 lotes',l='Felipe Espil a 19 m de Avellaneda, junto a la comisaría',sup=888.13,pd=[3213],nm='Circ. I Secc. A Mz. 96 Parc. 14a y 14b',tipo='División')

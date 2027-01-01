from leer import *; P,p=nuevo(); import math
import numpy as np
ov='Agrim. Oscar V. Caminos'; hf='Ing. Héctor J. Franco'; mb='Agrim. Mario B. Bouilly'
def ex(n,Z,polys,**f):
    """Z en metros, y hacia arriba"""
    p(n,','.join(f'{k} {x:.3f} {-y:.3f}' for k,(x,y) in Z.items()),'','',polys,wh=None,**f); P[n]['exact']={k:(float(x),float(y)) for k,(x,y) in Z.items()}
p(1,'E 606 875,G 818 877,c1 1096 881,c2 1152 934,H 1172 1366,I 818 1366,F 632 1366','E-G 10.55,G-c1 14.35,E-c1 24.9,c1-c2 4.38,c2-H 22,H-I 18.409,I-F 9.35,F-H 27.759,F-E 25,I-G 24.908','F-E-G 85 51,E-F-I 93 36,I-H-c2 86 40,F-I-G 89 08',
'perimetro||E G c1 c2 H I F|689.71;lote|2a (3d)|E G I F|247.95;lote|2b (3e)|G c1 c2 H I|441.76',rot=-6,col='E-G-c1,F-I-H',wh=(1441,2445),
t='Juan Claro Monsalvo',f='17 nov. 1950',y=1951,pr=ov,o='Subdivisión del lote 2 en 2 lotes',l='Belgrano y Bernardo de Irigoyen',sup=689.71,pd=[],nm='Circ. I Secc. A Mz. 65 Parc. 3d y Parc. 3e',tipo='División',obs='Guía de contribución 5258. La ochava ya estaba descontada del título.')
p(2,'NW 438 133,n1 470 133,w1 438 163,T1 702 135,T2 836 137,B1 820 878,B2 686 876,X2 686 922,X1 820 922,SE 672 1405,SW 425 1402,s1 455 1402,s2 425 1373',
'NW-n1 3,NW-w1 3,n1-T1 21.5,T1-T2 13.1,T2-B1 72.55,T1-B2 72.42,B1-B2 13.1,B2-X2 4.55,B1-X1 4.55,X1-X2 13.1,X2-SE 47.35,T1-SE 124.32,SE-SW 24.18,SW-s1 1.35,SW-s2 2.2,NW-SW 124.06',
'n1-NW-w1 90 26,NW-T1-B2 89 24,T1-T2-B1 89 24,B2-B1-T2 89 58,B2-SE-SW 89 58',
'perimetro||NW n1 T1 T2 B1 X1 X2 SE s1 SW s2 w1|4031.96;lote|A (1a)|n1 T1 B2 X2 SE s1 s2 w1|3016.74;lote|B (1b)|T1 T2 B1 B2|949.55;lote|Excedente|B2 B1 X1 X2|59.60;afectada|Ochava norte|NW n1 w1|4.5;afectada|Ochava sur|SW s1 s2|1.57',
rot=-30,col='NW-n1-T1-T2,NW-w1-s2-SW,SE-s1-SW,T1-B2-X2-SE,T2-B1-X1',wh=(2000,1562),
t='Angel Tassano',f='15 nov. 1950',y=1951,pr=mb,o='Mensura y división en 2 lotes, con excedente y ochavas',l='Pueblo Azcuénaga, esquina frente a la zona de vías del F.C.N.G.B.M.',sup=4031.96,pd=[3212],nm='Circ. XII Secc. A Mz. 13 Parc. 1a y Parc. 1b',tipo='División',obs='El plano da 4.031,96 m² medidos contra 3.972,40 m² de título: el excedente de 59,60 m² está dibujado aparte.')
p(3,'a1 361 745,b1 671 763,b2 671 902,a2 366 884,b3 671 1041,a3 374 1025,b4 671 1182,a4 382 1167,b5 671 1290,e 671 1333,s 625 1331,a5 389 1316,P 402 1527,q 627 1540,Q 671 1543,r 671 1592,R 671 1707,O 408 1700',
'a1-b1 17.75,a2-b2 17.81,a3-b3 17.87,a4-b4 17.93,a5-e 18,a5-s 15,a1-a2 8.85,a2-a3 8.99,a3-a4 8.99,a4-a5 9.67,b1-b2 8.85,b2-b3 9,b3-b4 9,b4-e 9.6,b5-e 3,s-e 3,a1-a5 36.5,b1-e 36.45,s-q 14,P-Q 16.98,P-O 11.11,O-R 17,R-Q 10.55,q-Q 3,r-Q 3',
'a2-a1-b1 86 25,a1-b1-b2 93 58,a4-a5-e 93 21,P-Q-R 93 45,Q-R-O 88 07,R-O-P 91 39,O-P-Q 86 28',
'perimetro|Manzana 154|a1 b1 b2 b3 b4 b5 e s a5 a4 a3 a2|650.53;perimetro|Manzana 165|P q Q r R O|183.80;lote|1 (165-3)|P q r R O|179.31;lote|2 (12a)|a4 b4 b5 s a5|168.25;lote|3 (11a)|a3 b3 b4 a4|160.66;lote|4 (10)|a2 b2 b3 a3|160.12;lote|5 (9)|a1 b1 b2 a2|157.01;afectada|Ochava manzana 154|b5 e s|4.49;afectada|Ochava manzana 165|q Q r|4.49',
rot=-12,col='b1-b2-b3-b4-b5-e-Q-r-R,a5-s-e,P-q-Q,a1-a2-a3-a4-a5',wh=(1425,2390),
t='María Lottero de Ferraris',f='4 dic. 1950',y=1951,pr=mb,o='Mensura y división en 5 lotes, con ochavas',l='San Martín y J. B. Etcheverry, frente al Hospital de Caridad',sup=834.33,pd=[3674],nm='Circ. I Secc. B Mz. 154 Parc. 9, Parc. 10, Parc. 11a y Parc. 12a. Mz. 165 Parc. 3',tipo='División',obs='El plano da 834,33 m² medidos contra 1.067,01 m² de título.')
p(4,'a 646 797,b 888 820,c 1068 834,C 1130 840,d 1130 900,e 1130 1188,f 888 1166,g 646 1147,h 646 1342,i 1130 1384,k 646 1535,j 1130 1581',
'a-b 12.25,b-C 12.32,b-c 9.32,c-C 3,C-d 3,c-d 4.43,C-e 17.8,b-f 17.8,a-g 17.8,g-f 12.25,f-e 12.32,g-h 10.09,e-i 10.09,h-i 24.57,h-k 9.92,i-j 10.09,k-j 24.58,a-k 37.81,C-j 37.98',
'g-a-b 84 51,b-C-e 95 08,h-k-j 95 32,i-j-k 84 28',
'perimetro||a b c C d e i j k h g|927.30;lote|1 (3a)|a b f g|217.17;lote|2 (3b)|b c d e f|213.93;lote|3 (3c)|g f e i h|246.91;lote|4 (3d)|h i j k|244.81;afectada|Ochava|c C d|4.48',
rot=-12,col='a-b-c-C,C-d-e-i-j,a-g-h-k,g-f-e',wh=(1437,2497),
t='Felipe Francisco Olmos',f='16 dic. 1950',y=1951,pr=mb,o='Mensura y división en 4 lotes, con ochava',l='Moreno y Bernardo de Irigoyen',sup=927.30,pd=[2373],nm='Circ. I Secc. A Mz. 52 Parc. 3a, Parc. 3b, Parc. 3c y Parc. 3d',tipo='División',obs='El plano da 927,30 m² medidos contra 1.094,93 m² de título.')
p(5,'a 293 679,b 451 679,c 607 679,d 762 679,e 922 678,E 976 678,r 980 725,f 1000 969,g 765 987,h 609 998,i 1012 1123,j 609 1157,k 454 1168,l 1022 1283,m 455 1300,n 358 1304',
'a-b 10,b-c 10,c-d 10,d-E 12.9,d-e 9.9,e-E 3,E-r 3,E-f 19.15,f-g 14.26,g-h 10.03,d-g 20.1,c-h 20.8,h-j 10.03,c-j 30.83,f-i 10,i-j 24.99,j-k 10.03,b-k 31.53,k-m 8.29,b-m 39.82,i-l 10,l-m 35.64,m-n 6.01,a-n 40.15,a-E 42.9,E-l 39.15',
'n-a-b 84 17,d-E-r 94 01,E-f-g 90,i-l-m 87 13,m-n-a 94 29,a-b-k 90',
'perimetro||a b c d e E r f i l m n|1671.05;lote|1 (2a)|a b k m n|319.38;lote|2 (2b)|b c h j k|311.8;lote|3 (2c)|c d g h|204.5;lote|4 (2d)|d e r f g|261.69;lote|5 (2e)|h g f i j|246.4;lote|6 (2f)|k j i l m|322.79;afectada|Ochava|e E r|4.49',
rot=-8,col='a-b-c-d-e-E,E-r-f-i-l,n-m-l,b-k-m,c-h-j,f-g-h,i-j-k',wh=(1439,2365),
t='Mario Benito Ferraris',f='10 dic. 1950',y=1951,pr=mb,o='Mensura y división en 6 lotes, con ochava',l='Alsina y San Lorenzo',sup=1671.05,pd=[],nm='Circ. I Secc. B Mz. 113 Parc. 2a, Parc. 2b, Parc. 2c, Parc. 2d, Parc. 2e y Parc. 2f',tipo='División',obs='El plano da 1.671,05 m² medidos contra 1.874,89 m² de título.')
# 6: origen en B; ejes del plano (u hacia C, v hacia la calle antigua). Los lotes 1 a 10 van girados 0°02'.
H=1084.48; k=math.tan(math.radians(90-73-46/60)); Z={}
def oe(x,y): return np.array([x-46.79,1100.58+y-.00058*(x-46.79)])   # x desde E, y negativa
Y=[-118.33,-171.04,-226.98,-286.84,-351.58,-448.16,-593.87,-992.5]; W=[303.53,286.96,269.38,250.56,230.21,199.85,154.05,27.86]
Z['E']=(-46.79,1100.58); Z['l0']=(-46.79,H); Z['p1']=(105.77-46.79,H); Z['p2']=(211.47-46.79,H); Z['c1']=(312.3-46.79,H); Z['c0']=(335.73-46.79,H); Z['c2']=oe(328.52,-39.05)
for i,(y,w) in enumerate(zip(Y,W)): Z[f'w{i}']=oe(0,y); Z[f'r{i}']=oe(w,y)
Z['q1']=oe(105.77,Y[0]); Z['q2']=oe(211.47,Y[0]); Z['t1']=(356.7-46.79,H); Z['t0']=(Z['t1'][0],1100.58); Z['o1']=oe(49.7,-992.5)
Z['F']=(-46.79,.64); Z['F1']=(2.29-46.79,.62); Z['B']=(0,0); Z['b1']=(68.45,0); Z['b2']=(89.28,0)
e=lambda v:89.28+k*v
Z['s1']=(e(H)-20.83,H); Z['s0']=(e(H)-20.83,1100.58); Z['s2']=(e(H),H); Z['s3']=(e(H-42.46),H-42.46); Z['s4']=(e(H)+44.23,H); Z['g']=(869.38,H); Z['g1']=(884.38,H)
Z['h1']=(e(667),667.); Z['h2']=(869.38,667.); Z['i1']=(e(317),317.); Z['i2']=(869.38,317.); Z['j1']=(e(302),302.); Z['j2']=(869.38,302.); Z['m']=(869.38,0)
Z['x1']=(869.38,550.); Z['x2']=(884.38,550.); Z['x3']=(1432.88,550.); Z['x4']=(1432.88,0); Z['C']=(2071.24,0); Z['v1']=(1346.8,H); Z['v2']=(1432.88,1063.42); Z['v3']=(1457.43,1057.4); Z['v4']=(1683.75,1084.7); Z['D']=(1678.36,1100.58)
ex(6,Z,'perimetro||E t0 s0 D v4 C x4 m b2 b1 B F1 F w7 w6 w5 w4 w3 w2 w1 w0 l0|2114785.35;'
'lote|1 (451a)|l0 p1 q1 w0|10815.81;lote|2 (451b)|p1 p2 q2 q1|10815.75;lote|3 (451c)|p2 c1 c2 r0 q2|10816.12;lote|4 (451d)|w0 q1 q2 r0 r1 w1|15562.15;lote|5 (451e)|w1 r1 r2 w2|15562.15;lote|6 (451f)|w2 r2 r3 w3|15562.15;lote|7 (451g)|w3 r3 r4 w4|15562.15;lote|8 (451h)|w4 r4 r5 w5|20767.83;lote|9 (451i)|w5 r5 r6 w6|25783.14;lote|10 (451j)|w6 r6 r7 w7|36432.57;'
'lote|11 (451k)|s4 g h2 h1 s3|218252.46;lote|12 (451o)|g1 v1 v2 x3 x2|292255.86;lote|13 (451m)|h1 h2 x1 i2 i1|222880;lote|14 (451n)|j1 j2 m b2|222308.24;lote|15 (451p)|x1 x2 x3 x4 m j2 i2|309925;lote|16 (451r)|v2 v3 v4 C x4 x3|479009.99;'
'afectada|Ruta Nacional 7|t0 s0 s1 b1 B F1 o1 t1|94691.92;afectada|Colectora noroeste de 20 m|c0 t1 o1 r7 r6 r5 r4 r3 r2 r1 r0 c2|20400.60;afectada|Colectora sudeste de 20 m|s1 s2 s3 h1 i1 j1 b2 b1|22590.80;afectada|Cono de visibilidad noroeste|c1 c0 c2|257.44;afectada|Cono de visibilidad sudeste|s2 s4 s3|939.15;afectada|Calle antigua, lado oeste|E t0 t1 c0 c1 p2 p1 l0|;afectada|Calle antigua, lado este|s0 D v4 v3 v2 v1 g1 g s4 s2 s1|;afectada|Calle proyectada entre lotes 11, 12 y 13|g g1 x2 x1 h2|8017.20;afectada|Calle proyectada entre lotes 13 y 14|i1 i2 j2 j1|10349.33;'
'existente|Fracción ocupada por un tercero|w7 r7 o1 F1 F|2792.58',rot=-38,
t='Juana Vasquez de Espil',f='dic. 1950',y=1951,pr=None,o='Mensura para división de herencia: 16 lotes, colectoras de la Ruta 7 y calles',l='Ruta Nacional 7, al sudoeste de la planta urbana',sup=2114785.35,pd=[594],nm='Circ. V Parc. 451a a 451k, 451m a 451p y 451r',tipo='División',obs='Extracciones que da el plano: ruta 9,4692 ha; colectoras de 20 m, 2,2591 y 2,0401 ha; conos de visibilidad, calle antigua (3,2434 ha) y dos calles nuevas de 15 m. El perímetro se midió en noviembre de 1949.')

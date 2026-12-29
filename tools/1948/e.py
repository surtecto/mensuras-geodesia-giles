from leer import *; import math; P,p=nuevo()
from t1948.a import pxs,ent,pol
VN='Administración General de Vialidad Nacional'; OV='Afectación para la Ruta 7, tramo Luján - San Andrés de Giles'
p(53,'P 930 579,Q 1030 590,G 1006 842,F 998 924,E 911 924,D 894 924,a 428 922,b 428 1024,A 797 1027,B 884 1027,C 891 940','P-Q 10,P-D 35.006,Q-G 25.642,G-F 8.305,D-E 1.579,E-F 8.48,E-G 12.48,a-D 46.102,a-b 10,b-A 36.37,A-B 8.69,A-C 12.79,B-C 8.515,C-D 1.54','E-F-G 96 05 25,A-B-C 96 05 25,D-a-b 90 ,Q-P-D 90 ',
'perimetro|5|P Q G F E D|344.78;perimetro|17|a D C B A b|455.81;lote|5, remanente (5a)|P Q G E D|309.77;afectada|Ruta 7, lote 5|E G F|35.01;lote|17, remanente (16a)|a D C A b|419.02;afectada|Ruta 7, lote 17|A C B|36.79',rot=-14,col='D-E-F,P-D-C-B,Q-G-F,b-A-B,A-C-E-G',wh=(2000,1650),
t='Balbina María Pérez y Peláez de Echandi',f='9 jun. 1948',y=1948,pr=VN,o=OV,l='Manzana entre San Martín, Juan Pérez Ovide, avenida Rivadavia y Ruta 7',sup=800.59,nm='Circ. I Secc. B Mz. 186 Parc. 5a y 16a',tipo='Afectación vial')
p(54,'a 916 843,f 1221 808,F 1229 875,E 1232 912,B 917 945,A 916 897,H 955 917','a-f 30.344,f-F 6.089,F-E 3.911,B-E 31.4,a-A 5.261,A-B 4.794,A-H 3.39,H-F 28.26','H-A-B 57 54 22,A-B-E 83 57 49,H-F-E 87 10,F-E-B 90 ,a-f-F 90 ',
'perimetro|7|a f F E B A|308.73;lote|Remanente (7a)|a f F H A|204.54;afectada|Ruta 7|A H F E B|104.18',rot=-22.4,col='a-A-B,f-F-E',wh=(2000,1688),
t='Sociedad Comercial Colectiva Terreri Hnos. y Cía.',f='14 jun. 1948',y=1948,pr=VN,o=OV,l='Calle F. S. Espil, entre Juan Pérez Ovide y la Ruta 7',sup=308.73,nm='Circ. I Secc. B Mz. 187 Parc. 7a',tipo='Afectación vial')
p(55,'A 247 516,E 252 528,F 322 490,G 820 311,M 1067 221,B 1386 105,C 1694 859,D 402 843,H 290 603,L 305 640,K 384 597,I 481 496,J 545 633,P 534 468,O 597 605,N 671 441','A-F 29.4,F-G 196.24,G-M 98.12,M-B 127.71,B-C 300.67,D-C 480.22,A-E 4.5,E-H 30.04,H-L 15.02,L-D 83.15,E-F 29.19,H-I 81.95,I-P 22.12,P-G 120.53,I-J 55.64,J-O 22.13,P-O 55.61,L-K 33.25,K-J 61.85,O-N 64.93,N-M 169.55','B-A-D 84 02 50,A-B-C 92 17 10,B-C-D 67 10 40,C-D-A 116 29 20,E-H-I 87 09 34,H-I-J 87 09 34,I-P-O 87 09 34',
'perimetro||A F G M B C D L H E|96333;afectada|Triángulo de visibilidad|A E F|65.44;existente|Ruta 7 actual|E F G P I H|3806.25;afectada|Ruta 7, ensanche oeste|H I J K L|2216.74;existente|Avenida Rivadavia|I P O J|1229.31;afectada|Ruta 7, ensanche este|P G M N O|3527.91;lote|Remanente|L K J O N M B C D|85487.34',rot=-41.8,col='A-F-G-M-B,A-E-H-L-D,H-I-P-G',wh=(2000,937),
t='Juana Clemencia Eloísa Pérez y Peláez de Acevedo',f='jun. 1948',y=1948,pr=VN,o=OV,l='Ruta 7, San Martín y prolongación de la avenida Rivadavia',sup=96333,nm='Circ. II Parc. 121a',tipo='Afectación vial',obs='La prolongación de la avenida Rivadavia al sur del ensanche figura dibujada en el plano, sin superficie propia.')
p(56,'a 573 908,b 577 959,c 585 1025,d 602 1183,e 927 1189,f 1006 1178,B 977 981,g 961 889,A 960 872,h 947 903','a-A 35.047,a-b 4.41,b-c 5.59,c-B 35.556,b-h 33.02,h-g 2.835,A-g 1.11,g-B 8.903,c-d 14.94,d-e 29.577,e-f 7.085,B-f 17.916','B-c-d 90 ,c-B-f 92 54 50,B-f-e 90 ,a-c-B 90 ,c-b-h 92 50,b-h-g 218 34 55',
'perimetro||a A g B f e d c b|960.47;lote|16, remanente (15b)|a A g h b|141.6;afectada|Ruta 7, lote 16|b h g B c|211.42;afectada|Ruta 7, lote 15 (16)|c B f e d|607.45',rot=-20.3,col='a-b-c-d,A-g-B-f',wh=(2000,1833),
t='Demetrio Ernesto Archiópoli',f='1948',y=1948,pr=VN,o=OV,l='San Martín, a pocos metros de la Ruta 7',sup=960.47,pd=[4471,4472],nm='Circ. I Secc. B Mz. 186 Parc. 15b y 16',tipo='Afectación vial',obs='El reparto del lote 16 sigue las medidas y ángulos del plano: da 126 m² de remanente y 227 m² afectados. La planilla dice 141,60 y 211,42; la suma es la misma.')
p(57,'J 417 588,K 943 595,I 429 908,D 957 907,H 441 1231,E 973 1243','J-K 43.3,I-D 43.25,H-E 43.3,J-I 18.82,K-D 17.88,I-H 24.48,D-E 25.42','I-J-K 86 30 50,J-K-D 93 29 10,H-I-D 87 51 20,I-D-E 92 08 40,I-H-E 93 29 10,H-E-D 86 30 50',
'perimetro|2|J K D E H I|1875;afectada|Ruta 7|I D E H|1077.97;lote|Remanente (3a)|J K D I|797.03',rot=-17.7,col='J-I-H,K-D-E',wh=(2000,1788),
t='Calogero Giunta',f='1948',y=1948,pr=VN,o=OV,l='Ruta 7, junto a la propiedad de Zenón Fernández',sup=1875,nm='Circ. I Secc. C Mz. 294 Parc. 3a',tipo='Afectación vial')
p(59,'A 707 650,H 865 650,G 1019 650,b 1136 650,B 1171 651,c 1172 685,C 1198 1415,D 701 1224,E 880 1027,F 1031 1023','A-H 11.738,H-G 11.512,G-b 8.55,b-B 3,B-c 3,C-c 54.6,D-C 39.6,A-D 43.8,H-E 28.519,G-F 28,E-F 11.5','D-A-B 89 39 40,A-B-C 92 35,A-D-C 110 38 50,D-C-B 67 06 30,H-E-F 90 ,E-F-G 90 ',
'perimetro||A H G b c C D|1808.29;lote|1 (2a)|A H E F G b c C D|1483.31;lote|2 (2b)|H G F E|324.98;ochava|Ochava|B b c|4.5',rot=-9.4,col='A-H-G-b-B,B-c-C',wh=(2000,1658),
t='Juan Rao',f='30 abr. 1948',y=1948,pr=CA,o='Subdivisión de la parcela 2a en 2 lotes',l='José Pichetto e Intendente G. B. Guevara',sup=1812.79,nm='Circ. I Secc. C Mz. 289 Parc. 2a y 2b',tipo='División',obs='Cita el plano 94-8-1947.')
p(60,'D 757 630,E 1026 630,C 1307 630,A 795 1334,F 1013 1337,B 1285 1342,G 1014 1316,H 1285 1321','D-E 10,E-C 10.45,D-A 26.466,C-H 25.884,H-B .686,E-G 25.814,G-F .686,A-F 8.15,F-B 10.05,G-H 10.06','E-C-B 87 50 10,D-A-F 93 05 20,F-B-C 91 46',
'perimetro||D E C H B F A|512.04;lote|1 (3)|E C H G|264.99;lote|2 (2)|D E G F A|240.16;lote|Excedente|G H B F|6.89',rot=-9.7,col='D-E-C,C-H-B,E-G-F,A-F-B',wh=(2000,1667),
t='Rosa Primitiva Dons de Raverot y Rosa Elisa, Margarita, Juan Ramón y Omar Raverot y Dons',f='26 mar. 1948',y=1948,pr=CA,o='División en 2 lotes',l='Belgrano, a 12,90 m de Felipe S. Espil',sup=512.04,pd=[2987],nm='Circ. I Secc. A Mz. 70 Parc. 2 y 3',tipo='División')
# 61: dos manzanas con calle, en metros sobre la avenida Lucas Scully
V={}; g=108.775; X=dict(A=0,c1=54.45,c2=84.65,l1=96.65,g1=107.25,G=110.25,H=125.037,h1=128.037,x1=136.117,x2=156.117,x3=166.567,x4=181.517,b1=204.787,B=207.787)
for k,x in X.items(): V[k]=(x,0)
V['g2']=pol(V['G'],3,g); V['h2']=pol(V['H'],3,g); V['b2']=pol(V['B'],3,107.928)
for i,t in enumerate((19.283,29.283,49.283,62.011,72.011,82.011,92.011,111.03),1): V[f's{i}']=pol(V['G'],t,g)
for i,d in zip((4,5,6,7),(39.809,32.404,24.999,17.594)): V[f'k{i}']=pol(V[f's{i}'],d,g+90)
V['c4']=(54.45,43.35); V['c3']=(84.65,43.35); V['w1']=(84.65,11.664); V['w2']=(84.65,22.226); V['l2']=(96.65,15.743)
V['E']=pol((0,0),61.044,85+11/60); e=85+11/60-49.45; V['D']=pol(V['E'],75.85,e)
for i,d in enumerate((29.85,39.85,49.85,59.85),1): V[f'm{i}']=pol(V['E'],d,e)
for i,t in enumerate((22.916,32.916,42.916,52.916,62.916,72.916,82.916,92.916,111.016),1): V[f'u{i}']=pol(V['H'],t,g)
r=g-90
for i in range(3,9): V[f'w{i}w']=pol(V[f'u{i}'],40.615,r)
V['y0']=pol(V['u1'],54.08,r); V['y1']=pol(V['u2'],54.228,r); V['y2']=pol(V['u3'],54.375,r); V['z']=pol(V['y2'],4.702,g+180+.85)
for k,x in (('x1',0),('x2',0),('x3',0)): d=(V[k][0]-V['u1'][0])/math.cos(math.radians(r)); V[k+'t']=pol(V['u1'],d,r)
for i,t in enumerate((40.05,55.35,69.544,79.545,89.546,99.547,110.39)): V[f'q{i}']=pol(V['B'],t,107.928)
V['t8']=(V['u9'][0]+40.615/math.sin(math.radians(180-g)),V['u9'][1])
print('61 F-D',math.dist(V['D'],V['s8']),7.813,'I-C',math.dist(V['u9'],V['q6']),84.476,'y0-q0',math.dist(V['y0'],V['q0']),26.61,'z-q1',math.dist(V['z'],V['q1']),26.61,'x4-y0',math.dist(V['x4'],V['y0']),41.1,'y2-q2',math.dist(V['y2'],V['q2']),24.993,'w3-q3',math.dist(V['w4w'],V['q3']),38.9,'c4-k4',math.dist(V['c4'],V['k4']),'yF,yI,yC',V['s8'][1],V['u9'][1],V['q6'][1],'k5m2',math.dist(V['k5'],V['m2']),32.404)
LB=[('1','l1 g1 g2 s1 l2',178.08),('2','w1 l2 s1 s2 w2',187.84),('3','w2 s2 s3 c3',273.7),('4','k4 s4 s3 c3 c4',358.62),('5','k5 s5 s4 k4',361.07),('6','k6 s6 s5 k5',287.02),('7','k7 s7 s6 k6',212.97),('8','m4 D s8 s7 k7',400.8),('9','m3 m4 k7 k6',212.97),('10','m2 m3 k6 k5',287.02),('11','m1 m2 k5 k4',361.07),('12','A E m1 k4 c4 c1',3366.26),('13 (Colegio)','c1 c4 c3 w2 w1 c2',1309.17),('14','c2 w1 l2 l1',164.45)]
LA=[('1','x4 y0 q0 b2 b1',1009.55),('3','y2 q2 q1 z',236.13),('4','w3w w4w q3 q2 y2',388.27),('5','w4w w5w q4 q3',389.74),('6','w5w w6w q5 q4',391.22),('7','w6w w7w w8w t8 q6 q5',689.59),('8','u8 u9 t8 w8w',453.95),('9','u7 u8 w8w w7w',406.15),('10','u6 u7 w7w w6w',406.15),('11','u5 u6 w6w w5w',406.15),('12','u4 u5 w5w w4w',406.15),('13','u3 u4 w4w w3w',406.15),('14','u2 u3 w3w y2 z y1',543.02),('15','u1 u2 y1 y0 x3t x2t x1t',541.54),('16','h1 h2 u1 x1t x1',373.01),('17','x1 x1t x2t x2',627.43),('18','x2 x2t x3t x3',381.92),('19','x3 x3t y0 x4',336.3)]
pg='perimetro||A E m1 m2 m3 m4 D s8 u9 t8 q6 q5 q4 q3 q2 q1 z y1 y0 q0 b2 B b1 x4 x3 x2 x1 h1 H G g1 l1 c2 c1|17920.02;'+';'.join(f'lote|B{a}|{b}|{s}' for a,b,s in LB)+';'+';'.join(f'lote|A{a}|{b}|{s}' for a,b,s in LA)+';afectada|Calle|G H h2 u1 u2 u3 u4 u5 u6 u7 u8 u9 s8 s7 s6 s5 s4 s3 s2 s1 g2|1554.32;ochava|Ochava|G g1 g2|4.26;ochava|Ochava|H h1 h2|4.26;ochava|Ochava|B b1 b2|4.28'
S=set()
for q in pg.split(';'):
    v=q.split('|')[2].split(); S|={'-'.join(sorted(t)) for t in zip(v,v[1:]+v[:1])}
p(61,pxs(V),ent(V,','.join(sorted(S))),'',pg,rot=-43.6,col='',wh=None,
t='Eugenio Rodríguez Barcia',f='7 ago. 1947',y=1947,pr=CA,o='División en 2 manzanas y 32 lotes, con apertura de calle',l='Avenidas Lucas Scully, España y Jorge Morgan, junto a la estación',sup=17920.02,pd=[1427,3027],nm='Circ. I',tipo='División',obs='El lote 2 de la manzana A, vendido a Fruto Quiroga, no integra la mensura. El 13 de la manzana B está cedido a un colegio.')
MOD='Desmembración para el camino San Andrés de Giles - San Antonio de Areco'
p(62,'D 320 492,C 320 512,E 330 508,B 320 606,I 357 606,A 320 780,H 345 783,G 357 772,F 469 683','A-B 352.52,B-I 74.5,G-I 345.25,A-H 49.69,H-G 34.32,C-D 27.7,C-E 17.9,E-D 25.65,B-C 215.51,A-D 595.73,D-F 500,G-F 300.5,E-F 474.35','A-B-I 90,B-I-G 90,B-A-H 106 29,A-H-G 125 01,H-G-I 128 30,D-E-C 77 10,E-C-D 64 20',
'perimetro|118d|A B C D E F G H|97616;lote|Remanente|B C E F G I|70705;afectada|Camino|A B I G H|26690;afectada|Camino (triángulo norte)|C D E|221',rot=None,col='A-B-C-D,D-E-F',
t='Ramón Adolfo Mónico',f='1948',y=1948,pr=DV,o=MOD,l='Camino de Mercedes a San Antonio de Areco, lote 46, fracción A',sup=97616,pd=[4496],nm='Circ. II Parc. 118d',tipo='Afectación vial',obs='Reemplaza al plano 94-74-1946 por cambio de propietario. Fue anulado en 1961.')
# 63: 1 px = 1 m en el croquis; triángulo del detalle en metros, curva A-C con flecha según superficie
def rot_(v,a): a=math.radians(a); return (v[0]*math.cos(a)-v[1]*math.sin(a),v[0]*math.sin(a)+v[1]*math.cos(a))
B_=(327,890); u=(-38/104.2,97/104.2); A_=(B_[0]+42.41*u[0],B_[1]+42.41*u[1]); w=rot_(u,-31.2417); C_=(B_[0]+69*w[0],B_[1]+69*w[1])
ac=((C_[0]-A_[0])/39.43,(C_[1]-A_[1])/39.43); no=(ac[1],-ac[0]); R=[(A_[0]+ac[0]*39.43*k+no[0]*1.11,A_[1]+ac[1]*39.43*k+no[1]*1.11) for k in (1/3,2/3)]
T_=(A_[0]+ac[0]*108.37,A_[1]+ac[1]*108.37); M_=(B_[0]-99.38*u[0],B_[1]-99.38*u[1])
W=dict(M=M_,A=A_,B=B_,C=C_,r1=R[0],r2=R[1],T=T_)
p(63,','.join(f'{k} {x:.2f} {y:.2f}' for k,(x,y) in W.items())+',N 912 793,P 972 940,a1 935 970,a2 860 995,a3 770 1035,a4 690 1037,a5 625 1075,a6 550 1088,a7 510 1083,Q 470 1130','A-B 42.41,B-M 99.38,M-N 546.67,N-P 163.41,T-Q 123.2,B-C 69,C-T 68.94,A-r1 13.2,r1-r2 13.14,r2-C 13.2','A-B-C 31 14 30',
'perimetro|Lote 37|M N P a1 a2 a3 a4 a5 a6 a7 Q T C r2 r1 A B|153305;afectada|Camino|A B C r2 r1|729.67;lote|Remanente|M N P a1 a2 a3 a4 a5 a6 a7 Q T C B|152575.33',rot=None,col='A-B-M',
t='Lorenzo García Mateos',f='23 abr. 1948',y=1948,pr='Agrim. Julián Ruiz (Dirección de Vialidad de Buenos Aires)',o=MOD,l='Camino de Mercedes a San Antonio de Areco y camino federal a Mendoza, lote 37',sup=153305,pd=[4758],nm='Circ. II Parc. 118e y 118v',tipo='Afectación vial',obs='El arroyo y los ángulos del lote salen del croquis de ubicación, sin medidas propias. La franja del camino sí está medida.')

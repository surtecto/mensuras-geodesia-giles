from leer import *
P,p=nuevo()
FR='Ing. Héctor J. Franco'; MO='Ing. Toribio J. Mosca'; MZ='Agrim. Valentín A. Márquez'
p(13,'d 451 756,n 556 756,b 862 756,c 862 1352,m 689 1351,a 451 1350,i 556 921,j 689 921','d-n 38.5,n-b 113.78,b-c 219.4,c-m 65.28,m-a 87,a-d 218.6,n-i 61.5,i-j 48.5,j-m 157.56','d-a-m 90 18,b-c-m 89 42,j-m-c 90 18,a-d-n 90,n-b-c 90,d-n-i 90,n-i-j 90',
'perimetro|12a|d n b c m a|33349.54;lote|12c|d n i j m a|16055.46;lote|12d|n b c m j i|17294.08',rot=-18,col='d-n-b,a-m-c',wh=(2000,1736),
t='Manuel Río López',f='mar. 1957',y=1957,pr='Ing. Salomón José Gaska',o='Mensura y subdivisión en 2 parcelas',l='Avenida Scully, cerca del km 100 de la Ruta 7',sup=33349.54,pd=[195],nm='Circ. I Secc. D Qta. 8 Parc. 12c y 12d',tipo='División')
p(14,'A 848 547,a 1013 547,K 1060 547,b 1062 593,m 1096 906,C 1128 1227,D 929 1233,n 893 925','A-a 7.88,a-K 2.02,K-b 2.02,b-m 15.18,m-C 15.2,D-C 9.4,D-n 14.66,n-A 18.12,n-m 9.59','n-A-a 83 03,a-K-b 96 08,n-D-C 94 56,D-C-m 85 53,m-n-D 88 22,n-m-C 90 49',
'perimetro|4|A a b m C D n|311.05;lote|4a|A a b m n|169.54;lote|4b|n m C D|141.51;ochava|Ochava|a K b|2.03',rot=-12,col='A-a-K,K-b-m-C,A-n-D',wh=(1307,2000),
t='Ángela María Blanca, Victorio José y Catalina Ana Durante',f='mar. 1957',y=1957,pr=MO,o='Mensura y división en 2 lotes',l='25 de Mayo (antes Felipe S. Espil) esquina Juan F. Suero',sup=311.05,pd=[2728],nm='Circ. I Secc. A Mz. 10 Parc. 4a y 4b',tipo='División',obs='El título da 558,79 m²: el plano explica que parte de esa superficie estaba ocupada por las dos calles, sin descargar.')
p(15,'k 277 590,b 327 592,s 466 608,r 655 624,B 848 642,C 852 1054,q 659 1054,t 471 1054,D 281 1057,a 278 635','k-b 3,k-a 3,b-s 9.05,s-r 12.06,r-B 12.11,B-C 26.31,C-q 12.05,q-t 12,t-D 12,D-a 26.82,s-t 28.65,r-q 27.48','b-k-a 84 26,b-s-t 95 34,s-r-q 95 34,r-B-C 95 34,B-C-q 90,a-D-t 90',
'perimetro|1|b s r B C q t D a|1007.15;lote|1a|b s t D a|346.32;lote|1b|s r q t|336.76;lote|1c|r B C q|324.07;ochava|Ochava|k b a|4.48',rot=-18,col='k-b-s-r-B,k-a-D,D-t-q-C',wh=(1307,2000),
t='Miguel Arcángel Antico',f='abr. 1957',y=1957,pr=FR,o='Mensura, división y amojonamiento del lote A del plano 94-33-1950 en 3 lotes',l='San Lorenzo esquina Carlos Pellegrini',sup=1007.15,pd=[46],nm='Circ. I Secc. C Mz. 237 Parc. 1a, 1b y 1c',tipo='División')
# 16: sobrantes de línea; en metros, con la nueva línea de edificación como eje x
def v16():
    import math
    r=lambda a:math.radians(a); R=[]
    t=r(20.4); p3=(0,0); p2=(-19.15*math.cos(t),-19.15*math.sin(t)); t1=t+r(2.983); p1=(p2[0]-28.93*math.cos(t1),p2[1]-28.93*math.sin(t1)); t2=t1-r(19.25); p4=(p1[0]+52.18*math.cos(t2),p1[1]+52.18*math.sin(t2))
    R.append(('a',[p1,p2,p3,p4]))
    R.append(('b',[(110.63,0),(132.08,0),(135.08,0),(136.35,-2.72),(140.96,-12.64),(114.51,-12.83)]))
    R.append(('c',[(150.38,0),(153.38,0),(210.3,0),(210.52,-11.99),(156.42,-12.98),(151.65,-2.72),(232.98,0),(235.98,0),(237.29,-2.70),(241.54,-11.42)]))
    o=260.3; R.append(('d',[(o,0),(o+3,0),(o+17.69,0),(o+39.85,0),(o+41.37,-4.55),(o+21.17,-10.97),(o+7.41,-15.34),(o+1.31,-2.70)]))
    R.append(('e',[(o+51.35,0),(o+64.83,0),(o+89.54,0),(o+90.02,-1.05),(o+64.85,-1.38),(o+51.83,-1.55)]))
    o=365.14; R.append(('f',[(o,0),(o+52.64,0),(o+87.5,0),(o+52.64,-.38),(o+.43,-.955)]))
    return ','.join(f'{k}{i} {x:.3f} {-y:.3f}' for k,q in R for i,(x,y) in enumerate(q,1))
p(16,v16(),'a1-a2 28.93,a2-a3 19.15,a3-a4 16.25,a1-a4 52.18,a3-b1 110.63,b1-b2 21.45,b2-b3 3,b3-b4 3,b4-b5 10.94,b5-b6 26.45,b6-b1 13.4,b3-c1 15.3,c1-c2 3,c1-c6 3,c2-c3 56.92,c3-c4 11.99,c4-c5 54.1,c5-c6 11.32,c3-c7 22.68,c7-c8 3,c8-c9 3,c9-c10 9.7,c4-c10 31.03,c8-d1 24.3,d1-d2 3,d1-d8 3,d2-d3 14.69,d3-d4 22.16,d4-d5 4.8,d5-d6 21.19,d6-d7 14.44,d7-d8 14.04,d3-d6 11.51,d4-e1 11.5,e1-e2 13.48,e2-e3 24.71,e3-e4 1.16,e4-e5 25.18,e5-e6 13.02,e6-e1 1.62,e2-e5 1.39,e3-f1 15.3,f1-f2 52.64,f2-f3 34.86,f1-f5 1.05,f5-f4 52.21,f4-f3 34.86,f2-f4 .38',
'a2-a1-a4 19 15,a2-a3-a4 97 14,b2-b1-b6 73 10,b2-b3-b4 114 58,b4-b5-b6 65 27,c2-c1-c6 65 02,c7-c8-c9 115 58,c9-c10-c4 65 05,d2-d1-d8 64 13,d3-d4-d5 108 28,d6-d7-d8 86 09',
'perimetro|Mz. 4|a1 a2 a3 a4|;perimetro|Mz. 5|b1 b2 b4 b5 b6|;perimetro|Mz. 13|c2 c3 c7 c9 c10 c4 c5 c6|;perimetro|Mz. 14, oeste|d2 d3 d4 d5 d6 d7 d8|;perimetro|Mz. 14, este|e1 e2 e3 e4 e5 e6|;perimetro|Mz. 15|f1 f2 f3 f4 f5|;lote|Mz. 4, 13|a1 a2 a3 a4|403.3;lote|Mz. 5, 9|b1 b2 b4 b5 b6|320.5;lote|Mz. 13, 4|c2 c3 c4 c5 c6|709.16;lote|Mz. 13, 5|c3 c7 c9 c10 c4|328.63;lote|Mz. 14, 14|d2 d3 d6 d7 d8|214.8;lote|Mz. 14, 15|d3 d4 d5 d6|172.4;lote|Mz. 14, 16|e1 e2 e5 e6|19.39;lote|Mz. 14, 17|e2 e3 e4 e5|30.4;lote|Mz. 15, 3|f1 f2 f4 f5|35.06;lote|Mz. 15, 4|f2 f3 f4|6.62;ochava|Ochava|b2 b3 b4|;ochava|Ochava|c2 c1 c6|;ochava|Ochava|c7 c8 c9|;ochava|Ochava|d2 d1 d8|',rot=-43,col='a3-b1-b2-b3-c1-c2-c3-c7-c8-d1-d2-d3-d4-e1-e2-e3-f1-f2-f3',wh=None,
t='Municipalidad de San Andrés de Giles',f='ene. 1957',y=1957,pr='Agrim. Ángel R. Chuchuy',o='Mensura y subdivisión de los sobrantes por desplazamiento y rectificación de la línea de edificación',l='Avenida Scully, entre 25 de Mayo e Italia',sup=2240.26,nm='Circ. I Secc. A Mz. 4, 5, 13, 14 y 15',tipo='División',obs='Son las franjas que quedaron entre la línea de edificación antigua y la nueva, para incorporar a cada lote frentista.')
p(17,'A 395 548,a 408 549,B 985 553,H 984 770,C 984 1072,D 396 1070,E 396 1040,F 407 1014,G 407 766','A-a 15.5,a-B 818.8,B-H 308.2,H-C 432.3,D-C 833.6,D-E 44.6,E-F 28.6,F-G 362.8,G-a 308.2,E-A 695.6,G-H 818.9','G-a-B 89 37,a-B-H 90 23 50,D-C-H 89 36 30,E-D-C 90 26 40,D-E-F 149 11,F-G-H 89 37',
'perimetro|2080|A a B H C D E|617429;lote|2080a|a B H G|252362;lote|2080b|G H C D E F|354770;afectada|Calle existente|A a G F E|10297',rot=44,col='A-a-B,B-H-C,a-G-F,A-E',wh=(1999,1648),
t='Margarita Ballesty de Cotter',f='6 abr. 1957',y=1957,pr='Ing. Luis Alberto Gaynor',o='Mensura y subdivisión en 2 lotes, con calle existente',l='Cuartel 15, cerca de la estación Espora',sup=617429,pd=[407],nm='Circ. XVI Parc. 2080a y 2080b',tipo='División')
p(18,'A 351 313,s 537 313,B 807 310,C 773 1173,m 515 1172,D 335 1174,w 361 445,u 538 432','A-s 8.64,s-B 12.7,B-C 41.21,C-m 12.25,m-D 8.5,D-w 34.72,w-A 6.28,s-u 5.8,u-m 35.28','w-A-s 86 09 40,s-B-C 87 40,w-D-m 88 08 50,B-C-m 91 42 10,u-m-D 91 27 40',
'perimetro|12 y 13|A s B C m D w|852.77;lote|12a|A s u m D w|344.44;lote|13a|s B C m u|508.33',rot=70,col='A-s-B,D-m-C',wh=(2000,1616),
t='Damascena García de Escribano',f='1957',y=1957,pr=MZ,o='Mensura y división en 2 lotes',l='Rivadavia, entre Belgrano y Moreno, frente a la plaza',sup=852.77,pd=[7311],nm='Circ. I Secc. A Mz. 56 Parc. 12a y 13a',tipo='División')
def v19():
    J=(1061,490); s=.906; u=(.666,-.746); n=(.746,.666); q=[(5,3.25),(28,3.4),(51,9.3),(85.1,6),(93.1,7)]; Q=[(0,0)]+q+[(96.1,0)]; nm=['J']+[f'w{i}' for i in range(1,6)]+['K']
    x=','.join(f'w{i} {J[0]+s*(t*u[0]+o*n[0]):.2f} {J[1]+s*(t*u[1]+o*n[1]):.2f}' for i,(t,o) in enumerate(q,1))
    d=lambda a,b:((a[0]-b[0])**2+(a[1]-b[1])**2)**.5
    return x,','.join(f'J-w{i} {d((0,0),Q[i]):.3f},K-w{i} {d((96.1,0),Q[i]):.3f}' for i in range(1,6))
wx,ws=v19()
p(19,'D 109 243,C 439 226,t 570 238,B 832 264,A 1085 376,K 1119 425,J 1061 490,I 1022 499,H 981 531,G 951 529,F 778 755,q 595 754,E 130 751,'+wx,'D-C 377.4,C-t 151.05,t-B 297.15,B-A 314.3,A-K 69,K-J 96.1,J-I 46.3,I-H 59.7,H-G 33.5,G-F 324.6,F-q 208.35,q-E 527.55,E-D 579.55,t-q 588.45,'+ws,'E-D-C 90 30 48,D-C-t 171 11 51,C-t-q 98 17 21,E-q-t 87 02,D-E-q 92 58,t-B-A 161 34 36,B-A-K 149 47 06,A-K-J 102 51 09,K-J-I 146 41,H-G-F 122 36,G-F-q 127 31,I-H-G 135 54 21,J-I-H 156 23 51',
'perimetro|664|D C t B A K w5 w4 w3 w2 w1 J I H G F q E|551052.09;lote|664b|D C t q E|312042.67;lote|664a|t B A K J I H G F q|238445;lote|664a, hasta el arroyo|J w1 w2 w3 w4 w5 K|564.42',rot=40,col='C-t-B,F-q-E',wh=(1999,851),
t="Alfonso Nicolás O'Donnell y Kelly",f='may. 1957',y=1957,pr='Ing. Vicente M. Tyrrell',o='Mensura y división en 2 lotes',l='Ruta 8, km 105, junto al arroyo de Giles',sup=551052.09,pd=[1263],nm='Circ. VII Parc. 664a y 664b',tipo='División',obs='La fracción entre este límite y la Ruta 8 ya se había cedido a Vialidad Nacional por el plano 94-45-1955. Los dos lotes tienen la restricción de 20 m de los decretos 641/34 y 6701/57 junto a la ruta.')
p(20,'A 426 638,B 645 638,C 682 638,D 681 675,E 674 923,G 669 1202,H 417 1200,F 421 918','A-B 17,B-C 3,C-D 3,D-E 19.5,E-G 22.5,G-H 20,H-F 22.5,F-A 22.5,F-E 20','F-A-B 90,B-C-D 90,A-F-E 90,G-H-F 90',
'perimetro|3|A B D E G H F|895.5;lote|3a|A B D E F|445.5;lote|3b|F E G H|450;ochava|Ochava|B C D|4.5',rot=-72,col='A-B-C,C-D-E-G,A-F-H',wh=(1305,1999),
t='Rodolfo Oscar Tapella y Julia Isolina Chavero de Tapella',f='23 may. 1957',y=1957,pr='Agrim. Reynaldo M. Cabana',o='Mensura y subdivisión en 2 lotes',l='Villa Espil, Juan A. Alvis esquina Juan Silva',sup=895.5,pd=[4067],nm='Circ. IX Secc. A Mz. 7 Parc. 3a y 3b',tipo='División')

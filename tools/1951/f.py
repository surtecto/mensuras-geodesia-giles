import math, numpy as np
from leer import *; P,p=nuevo()
ov='Agrim. Oscar V. Caminos'; hf='Ing. Héctor J. Franco'; da='Agrim. Daniel S. Achával'; mb='Agrim. Mario B. Bouilly'; vn='Administración General de Vialidad Nacional'
def ex(n,Z,polys,**f):
    p(n,','.join(f'{k} {x:.3f} {-y:.3f}' for k,(x,y) in Z.items()),'','',polys,wh=None,**f); P[n]['exact']={k:(float(x),float(y)) for k,(x,y) in Z.items()}
p(33,'A 993 1497,B 1433 1500,N 1437 823,M 1378 821,L 1378 641,C 1437 641,D 1181 640,E 1181 648,J 1146 648,K 1083 648,F 1003 648,G 1002 808,H 1083 808,I 1146 808',
'A-B 64.95,A-F 127.65,A-G 103.8,B-C 128.4,B-N 101.5,N-C 26.9,M-L 26.9,L-C 8.45,M-N 8.45,D-L 29.75,D-C 38.2,D-E .55,F-K 11.75,K-J 9.5,F-J 21.25,F-E 26.75,G-F 23.85,H-K 23.765,I-J 23.7,G-H 11.75,H-I 9.3,G-I 21.05',
'B-A-F 89 46 55,A-B-C 90 13,M-L-C 90 23 35,L-C-N 89 36 25,G-F-K 90 23 40,F-G-H 89 11 25,K-J-I 89 06 55,H-I-J 91 18',
'perimetro||A B N C L D E J K F G|8318.36;lote|1 (916b)|A B N M L D E J I H G|7588.27;lote|2 (916a)|M N C L|227.305;lote|3 (916c)|H I J K|223.047;lote|4 (916d)|G H K F|279.738',
rot=39,col='A-G-F,B-N-C,D-L-C,F-K-J-E,G-H-I',wh=(2000,1603),
t='Catalina Isabel, Jorge, Juan Felipe, Bautista Pedro, Lucía Ana, María Diega, Ana Máxima y Pedro Ramón Gallo y Angaramo',f='19 abr. 1951',y=1951,pr=ov,o='Mensura y subdivisión en 4 lotes',l='Camino a Villa Ruiz, frente a la estación Cucullú, a 137 m del camino a San Andrés de Giles',sup=8318.36,pd=[2448],nm='Circ. IX Parc. 916a, Parc. 916b, Parc. 916c y Parc. 916d',tipo='División',obs='El plano da 8.318,36 m² medidos contra 8.437 m² de título.')
p(34,'A 410 505,B 937 507,C 1476 511,D 1465 1113,F 1418 1143,H 1418 1432,G 1459 1424,N 1461 1334,M 1217 1390,K 932 1389,J 411 1386,I 411 1427,L 932 1429',
'A-B 546.4,B-C 555.7,I-A 955.2,J-A 915.23,I-J 39.97,L-B 955.7,K-B 915.73,L-K 39.97,J-K 546.4,I-L 546.4,K-M 298.3,M-N 250.5,L-H 500.5,H-G 41.4,G-N 88.02,N-C 853.48,G-C 941.5,F-D 56.5,G-D 323.4,H-F 306.6',
'J-A-B 90,A-B-K 90,K-B-C 90,B-C-N 88 56,J-I-L 90 03,A-J-K 89 57,L-H-G 159 22,K-M-N 165 31 20,M-N-G 74 30 20,H-G-N 111 39',
'perimetro||A B C D N G H L I J|1040594;lote|Remanente del lote 4 (882)|A B K J|;lote|Remanente del lote 5 (883)|B C D N M K|;afectada|Ruta 7, en el lote 4|I J K L|;afectada|Ruta 7, en el lote 5|L K M N G H|;existente|Calle interna|H F D N G|',
rot=-42,col='A-J-I,B-K-L,C-D-N-G,I-L-H,J-K-M',wh=(2000,1620),
t='Aida Rosa Panzarini',f='sep. 1951',y=1951,pr=vn,o='Afectación de los lotes 4 y 5 por el ensanche de la Ruta 7',l='Ruta 7, tramo San Andrés de Giles a Carmen de Areco',sup=1040594,pd=[614],nm='Circ. VIII Parc. 882 y Parc. 883',tipo='Afectación vial',obs='Lo anula y reemplaza el 94-60-1951, que corrige las superficies afectadas.')
# 36: Y origen, x sobre la línea de la calle nueva, medidas exactas
r=math.radians; U=lambda g:np.array([math.cos(r(g)),math.sin(r(g))]); dm=lambda d,m,s=0:d+m/60+s/3600
def cr(a,u,b,v):
    t=np.linalg.solve(np.array([u,-v]).T,b-a); return a+u*t[0]
Y=np.zeros(2); X0=lambda x:np.array([x,0.])
dY=U(-dm(95,51,50)); J=Y+dY*30; uJK=U(-dm(95,51,50)+180-dm(109,45)); K=J+uJK*223.5
d1=U(-dm(90,11,40)); d2=U(-dm(90,25,20))
ax,dx,ex_,hx,ix,lx,zx=152.512,166.512,250.412,264.412,345.612,359.612,440.632
S=X0(zx)+d2*108.59
print('KS',np.hypot(*(S-K)))
uS=(S-K)/np.hypot(*(S-K)); n=np.array([uS[1],-uS[0]])
Z={'Y':Y,'J':J,'K':K,'S':S}
at=lambda x,d,h:X0(x)+d*(h/abs(d[1]))
Z['a']=X0(ax);Z['b']=cr(X0(ax),d1,J,uJK);Z['c']=cr(X0(dx),d1,J,uJK);Z['d']=X0(dx);Z['e']=X0(ex_);Z['h']=X0(hx);Z['i']=X0(ix);Z['l']=X0(lx);Z['Z']=X0(zx)
for k,x in (('f',ex_),('g',hx),('j',ix),('k',lx)): Z[k]=cr(X0(x),d2,K,uS)
L=[]
def och(c,a,b):
    for q,t in ((c+'1',a),(c+'2',b)): Z[q]=Z[c]+(Z[t]-Z[c])/np.hypot(*(Z[t]-Z[c]))*3
    L.append(f'afectada|Ochava|{c}1 {c} {c}2|4.5')
# Mz D (185b)
xs=[22.512,42.512,62.512,82.512,102.512,122.512]
for i,x in enumerate(xs): Z[f'Dt{i}']=X0(x)
for i,x in enumerate(xs[:4]): Z[f'Db{i}']=cr(X0(x),d1,J,uJK)
h=lambda d:d
for k,x,hh in (('D60a',82.512,60),('D60b',102.512,60),('D40a',102.512,40),('D40b',122.512,40),('D20b',122.512,20),('De20',ax,20),('De40',ax,40),('De60',ax,60),('De80',ax,80)): Z[k]=at(x,d1,hh)
Z['D80']=cr(Z['De80'],np.array([1.,0]),J,uJK)
och('a','Dt5','b'); m='D'
def lo(mz,cat,nu,vs,s): L.append(f'lote|Mz. {mz} lote {nu} ({cat}, {nu})|{vs}|{s}')
for nu,vs,s in ((1,'Y Dt0 Db0 J',874.1827),(2,'Dt0 Dt1 Db1 Db0',938.85),(3,'Dt1 Dt2 Db2 Db1',1130.27),(4,'Dt2 Dt3 D60a Db3 Db2',1321.69),(5,'Dt3 Dt4 D40a D60b D60a',1200),(6,'Dt4 Dt5 D20b D40b D40a',800),(7,'Dt5 a1 a2 De20 D20b',595.5),(8,'D20b De20 De40 D40b',600),(9,'D40a D40b De40 De60 D60b',1000),(10,'D60a D60b De60 De80 D80 Db3',1312.6914),(11,'D80 De80 b',620.3659)): lo('D','185b',nu,vs,s)
# columnas de C, B, A
def mz(M,x0,x1,w1,w2,dw,mid,hb,so,xb,cat,sups):
    """w1: ancho lote 1; w2=20; mid: fondo de filas; hb: profundidad del ultimo corte"""
    for hh in (20,40,60,80):
        Z[f'{M}w{hh}']=at(x0,dw,hh); Z[f'{M}e{hh}']=at(x1,d2,hh)
    for q,x in (('p',x0+w1),('q',x0+w1+20)):
        Z[f'{M}{q}0']=X0(x)
        for hh in (20,40): Z[f'{M}{q}{hh}']=at(x,d2,hh)
    for hh in (40,60,80): Z[f'{M}m{hh}']=at(mid,d2,hh)
mz('C',dx,ex_,31.95,0,d1,ex_-41.95,80,0,0,0,0)
mz('B',hx,ix,30.6,0,d2,hx+40.6,80,0,0,0,0)
mz('A',lx,zx,30.0,0,d2,lx+40.0,60,0,0,0,0)
def sur(M,hb,ws):
    x=Z[f'{M}w{hb}']
    for i,w in enumerate(ws):
        x=x+np.array([w,0]); Z[f'{M}s{i}']=x; Z[f'{M}z{i}']=cr(x,n,K,uS)
sur('C',80,[39.98,20.056]); sur('B',80,[18.111,20.056,20.056]); sur('A',60,[16.874,20.056,20.056])
och('d','Cp0','Cw20');och('e','Cq0','Ce20');och('f','Cz1','Ce80')
och('h','Bp0','Bw20');och('i','Bq0','Be20');och('g','Bz0','Bw80');och('j','Bz2','Be80')
och('l','Ap0','Aw20');och('Z','Aq0','Ae20');och('k','Az0','Aw60');och('S','Az2','Ae60')
for nu,vs,s in ((1,'d1 Cp0 Cp20 Cw20 d2',633.7),(2,'Cp0 Cq0 Cq20 Cq40 Cp40 Cp20',800),(3,'Cq0 e1 e2 Ce20 Cq20',634.5),(4,'Cq20 Ce20 Ce40 Cq40',639),(5,'Cm40 Cq40 Ce40 Ce60 Cm60',839),(6,'Cm60 Ce60 Ce80 Cs1 Cm80',839),(7,'Cs1 Ce80 f2 f1 Cz1',942.707),(8,'Cs0 Cm80 Cs1 Cz1 Cz0',902.1),(9,'Cw80 Cs0 Cz0 K c',1688.76),(10,'Cw60 Cm60 Cm80 Cs0 Cw80',833.5),(11,'Cw40 Cp40 Cm40 Cm60 Cw60',835),(12,'Cw20 Cp20 Cp40 Cw40',636.6)): lo('C','185c',nu,vs,s)
for nu,vs,s in ((1,'h1 Bp0 Bp20 Bw20 h2',607.5),(2,'Bp0 Bq0 Bq20 Bq40 Bm40 Bp40 Bp20',800),(3,'Bq0 i1 i2 Be20 Bq20',607.5),(4,'Bq20 Be20 Be40 Bq40',612),(5,'Bm40 Bq40 Be40 Be60 Bm60',812),(6,'Bm60 Be60 Be80 Bs2 Bm80',812),(7,'Bs2 Be80 j2 j1 Bz2',777.837),(8,'Bs1 Bm80 Bs2 Bz2 Bz1',760),(9,'Bs0 Bs1 Bz1 Bz0',789.8),(10,'Bw80 Bs0 Bz0 g1 g2',805.087),(11,'Bw60 Bm60 Bm80 Bs1 Bs0 Bw80',812),(12,'Bw40 Bp40 Bm40 Bm60 Bw60',812),(13,'Bw20 Bp20 Bp40 Bw40',612)): lo('B','185d',nu,vs,s)
for nu,vs,s in ((1,'l1 Ap0 Ap20 Aw20 l2',595.5),(2,'Ap0 Aq0 Aq20 Aq40 Am40 Ap40 Ap20',800),(3,'Aq0 Z1 Z2 Ae20 Aq20',615.9),(4,'Aq20 Ae20 Ae40 Aq40',620.4),(5,'Am40 Aq40 Ae40 Ae60 As2 Am60',820.4),(6,'As2 Ae60 S2 S1 Az2',1081.603),(7,'As1 Am60 As2 Az2 Az1',1019.18),(8,'As0 As1 Az1 Az0',1048.98),(9,'Aw60 As0 Az0 k1 k2',1022.604),(10,'Aw40 Ap40 Am40 Am60 As1 As0 Aw60',800),(11,'Aw20 Ap20 Ap40 Aw40',600)): lo('A','185e',nu,vs,s)
Z['X']=Y-dY*11.07; Z['B']=Z['Z']-d2*13.81; C=Z['B']-U(dm(2,1,20))*94; Z['C']=C; Z['Dd']=np.array([C[0]+.02,Z['X'][1]])
L+=['afectada|Calle nueva al norte (12 a 14 m)|Y X Dd C B Z Z1 Aq0 Ap0 l1 l i i1 Bq0 Bp0 h1 h e e1 Cq0 Cp0 d1 d a a1 Dt5 Dt4 Dt3 Dt2 Dt1 Dt0|4948.8455',
'afectada|Calle Francia|a d d2 Cw20 Cw40 Cw60 Cw80 c b De80 De60 De40 De20 a2|1508.08','afectada|Calle Bernardo de Irigoyen|e h h2 Bw20 Bw40 Bw60 Bw80 g2 g f f2 Ce80 Ce60 Ce40 Ce20 e2|1711.297','afectada|Calle 9 de Julio|i l l2 Aw20 Aw40 Aw60 k2 k j j2 Be80 Be60 Be40 Be20 i2|1612.086']
N=-n
V=[K,S,cr(S,d2,K+N*25,uS),cr(J,uJK,K+N*25,uS)]; Z['r1'],Z['r2']=V[2],V[3]
L.append('existente|Zona afectada por el Decreto 12.708 (Ruta 7)|K S r1 r2|')
use=[]
L.insert(0,'perimetro||J Y X Dd C B Z Z2 Ae20 Ae40 Ae60 S2 S S1 Az2 Az1 Az0 k1 k j j1 Bz2 Bz1 Bz0 g1 g f f1 Cz1 Cz0 K c b D80 Db3 Db2 Db1 Db0|49091.5046')
us={v for q in L for v in q.split('|')[2].split()}
ex(36,{k:v for k,v in Z.items() if k in us},';'.join(L),rot=-12,
t='María Elena Guevara y Pichetto de Hadcock y Laura Blanca Guevara y Pichetto de Guevara Lynch',f='8 jun. 1951',y=1951,pr=ov,o='División en 4 manzanas y 47 solares, con cesión de calles y ochavas',l='Ruta 7, entre San Martín y el Tiro Federal',sup=49091.5046,pd=[],nm='Circ. I Secc. B Mz. 185b, Mz. 185c, Mz. 185d y Mz. 185e',tipo='División',obs='Divide la fracción 1 del plano 94-6-1949. El plano marca sobre la Ruta 7 una zona afectada por el Decreto 12.708 sin darle medida: los 25 m se tomaron del dibujo.')
p(37,'B 434 523,C 1051 563,e 1047 711,w 437 672,A 443 988,m 1003 1237,n 1034 1210,D 1034 1250','B-C 49.7,B-w 12.02,w-A 25.58,A-B 37.6,C-e 12,e-n 40.8,e-D 43.8,C-D 55.8,w-e 49.24,A-m 49.15,A-D 52.15,m-n 3.34,m-D 3,n-D 3','A-B-C 85 57,B-C-D 91 50 40,C-D-A 67 39 20,B-A-D 114 33',
'perimetro||A w B C e n D m|2277.77;lote|A (10a)|B C e w|593.24;lote|B (10b)|w e n m A|1680.37;afectada|Ochava|m n D|4.16',rot=-12,col='A-w-B,C-e-n-D,A-m-D',wh=(1891,1960),
t='Máximo Rivarola',f='15 jul. 1951',y=1951,pr=mb,o='Mensura y división del lote 10 de la manzana C en 2 lotes, con ochava',l='Dos calles sin nombre, al sur de la Ruta 7',sup=2277.77,pd=[],nm='Circ. I Secc. C Mz. 301 Parc. 10a y Parc. 10b',tipo='División',obs='El plano da 2.277,77 m² medidos contra 2.382 m² de título.')
p(38,'D 884 822,C 365 853,e 884 994,f 365 1025,g 884 1167,h 363 1197,A 884 1371,B 363 1401','D-C 33.49,C-f 10.6,f-h 11.03,h-B 12.99,B-C 34.62,D-e 11,e-g 11.04,g-A 13,A-D 35.04,f-e 33.37,h-g 33.26,A-B 33.13','B-C-D 93 17 50,C-D-A 86 08 10,D-A-B 93 09 50,A-B-C 87 24 10,C-f-e 87 24 10,D-e-f 93 09 50,f-h-g 87 24 10',
'perimetro||D e g A B h f C|1158.43;lote|1 (2a)|D e f C|360.45;lote|2 (2b)|e g h f|367.16;lote|3 (2c)|g A B h|430.82',rot=78,col='D-e-g-A,C-f-h-B',wh=(1440,2470),
t='Mario Benito Ferraris y Reinaldo Silva',f='10 jul. 1951',y=1951,pr=mb,o='Mensura y división en 3 lotes',l='17 de Octubre, entre Irigoyen y 9 de Julio',sup=1158.43,pd=[],nm='Circ. I Secc. B Mz. 153 Parc. 2a, Parc. 2b y Parc. 2c',tipo='División',obs='El plano da 1.158,43 m² medidos contra 1.199,01 m² de título.')
p(39,'B 243 714,C 922 710,q 931 892,r 771 893,s 613 896,w 258 901,A 297 1354,o 344 1354,m 293 1306,D 957 1356,t 797 1356,u 638 1355','C-q 11.99,q-D 30.01,C-D 42,B-w 12,w-A 29.2,w-m 26.2,A-B 41.2,B-C 42.5,w-q 42.25,w-s 22.27,s-r 9.99,r-q 9.99,A-u 21.7,o-u 18.7,u-t 10,t-D 10,A-D 41.7,s-u 29.61,r-t 29.81,o-m 4.43','B-A-D 95 09 40,A-B-C 86 00 20,B-C-D 92 49,C-D-A 86 01',
'perimetro||B C q D t u o A m w|1747.03;lote|1 (6d)|B C q r s w|507.36;lote|2 (6a)|r q D t|298.41;lote|3 (6b)|s r t u|296.41;lote|4 (6c)|w s u o m|640.37;afectada|Ochava|m A o|4.48',rot=-12,col='B-w-m-A,A-o-u-t-D,w-s-r-q,C-q-D',wh=(1500,2466),
t='Inocencia Victoria Piazzo y Faccini',f='23 may. 1951',y=1951,pr=mb,o='Mensura y división en 4 lotes, con ochava',l='Avellaneda y Lavalle',sup=1747.03,pd=[2941],nm='Circ. I Secc. A Mz. 87 Parc. 6a, Parc. 6b, Parc. 6c y Parc. 6d',tipo='División',obs='El plano da 1.747,03 m² medidos contra 1.875 m² de título.')

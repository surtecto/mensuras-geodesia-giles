from leer import *; import math; P,p=nuevo()
from t1948.a import pxs,ent,pol
FR='Ing. Civil Héctor J. Franco'
p(22,'A 181 391,B 298 391,C 302 391,D 187 565,E 299 565,F 303 565,G 188 740,H 300 740,J 303 740','A-B 15,B-C .25,A-C 15.25,D-E 14.6,E-F .25,G-H 14.3,H-J .25,A-D 22.5,D-G 17.95,E-B 22.5,H-E 17.95,F-C 22.5,J-F 17.95','D-A-B 89 ,A-B-E 90,D-G-H 91 ,G-H-E 90',
'perimetro||A B C F J H G D|602.72;lote|A (10)|D E H G|259.48;lote|B (12a)|A B E D|333.14;lote|Excedente (10a)|E F J H|4.48;lote|Excedente (12b)|B C F E|5.62',rot=-6,col='A-D-G,B-E-H,C-F-J',wh=(701,1023),
t='Joaquín Condesse',f='29 abr. 1948',y=1948,pr=FR,o='División en 2 lotes',l='Sarmiento, a 55,90 m de Maipú',sup=602.72,pd=[2126],nm='Circ. I Secc. A Mz. 33 Parc. 10 y 12a',tipo='División',obs='Los excedentes de 0,25 m se designaron como parcelas 10a y 12b en 1976. El lote B es para anexar al lindero oeste.')
p(23,'C 221 422,G 316 422,B 549 427,Q 555 511,S 563 596,A 574 738,a 552 738,b 573 716,J 461 738,H 340 740,D 254 741,R 321 515,M 329 605,K 336 671,L 458 668',
'C-G 11.45,G-B 29.7,C-B 41.15,D-C 40.05,D-H 11,H-J 15.03,J-A 14.43,D-A 40.46,B-Q 10.74,Q-S 10.74,S-A 18,B-A 39.48,G-R 12.01,R-M 10.76,M-K 8.26,K-H 8.8,R-Q 29.82,M-S 29.68,K-L 15.32,L-J 8.78,A-a 3,A-b 3','D-C-B 84 04,C-B-A 95 ,B-A-D 85 43,A-D-C 95 13',
'perimetro||C G B Q S b a J H D|1611.87;lote|A (4a)|G B Q R|338.51;lote|B (4b)|R Q S M|319.66;lote|C (4c)|M S b a J L K|379.71;lote|D (4d)|K L J H|133.04;lote|E (5a)|C G R M K H D|440.95;ochava|Ochava|A a b|4.49',rot=-8,col='C-G-B,B-Q-S-b-A,D-H-J-a-A',wh=(707,1037),
t='Josefa Testoni de Carnevale',f='22 abr. 1948',y=1948,pr=FR,o='División en 5 lotes',l='Avellaneda y Rivadavia',sup=1616.36,pd=[2093],nm='Circ. I Secc. A Mz. 81 Parc. 4a, 4b, 4c, 4d y 5a',tipo='División')
# 24: barranca del arroyo por ordenadas cada 100 m
V=dict(A=(0,0),F=(660.96,0),B=(1262,0)); V['d']=pol(V['A'],1081.7,78.75); V['D']=pol(V['A'],1109.3,78.75); V['e']=pol(V['F'],989.593,78.75); V['E']=pol(V['F'],1073.443,78.75); V['c']=pol(V['B'],905.8,78.856); V['C']=pol(V['B'],970.8,78.856)
k=math.dist(V['d'],V['c']); u=((V['c'][0]-V['d'][0])/k,(V['c'][1]-V['d'][1])/k)
for i,o in enumerate((30,7,25,44,73,94.4,93,113,93,67.5,62,62),1): V[f'p{i}']=(V['d'][0]+u[0]*100*i-u[1]*o,V['d'][1]+u[1]*100*i+u[0]*o)
print('24 d-e',math.dist(V['d'],V['e']),649.31,'e-c',math.dist(V['e'],V['c']),588.79)
ar1=' '.join(f'p{i}' for i in range(1,7)); ar2=' '.join(f'p{i}' for i in range(7,13)); ring=['D']+ar1.split()+['E']+ar2.split()+['C']
p(24,pxs(V),ent(V,'A-F,F-B,A-d,d-D,A-D,F-e,e-E,F-E,B-c,c-C,B-C,d-e,e-c,'+','.join(f'{a}-{b}' for a,b in zip(ring,ring[1:]))),'',f'perimetro||A D {ar1} E {ar2} C B F|1306408.51;lote|A (616a)|A D {ar1} E F|700000;lote|B (608a)|F E {ar2} C B|606408.51',rot=63,col='A-F-B',wh=None,
t='Serafín Ángel y Juan Carlos Zanassi',f='1 may. 1948',y=1948,pr=CA,o='División en 2 lotes',l='Entre el arroyo de Giles y el camino general de San Andrés de Giles a Azcuénaga',sup=1306408.51,pd=[750,751],nm='Circ. VI Parc. 616a y 608a',tipo='División')
# 25: seis manzanas de la quinta 16
V={}; yb=lambda x:-261.044+.00882*x
def pt(n,x,y): V[n]=(x,y); return n
def lx(y): return -61.5+(-102.055+61.5)*(-y/92) if y>-100 else -108.667+(y+107)*(154.511-108.667)/104*1.0
def rx(y): return 310.9+(264.953-310.9)*(-y/92) if y>-100 else 257.462+(y+107)*(257.462-205.522)/104
for c_,(x0,x1) in dict(E=(None,0),F=(15,105),A=(120,None)).items():
    for n,y in (('t',0),('m',-46),('b',-92)): pt(f'{c_}{n}0',lx(y) if x0 is None else x0,y); pt(f'{c_}{n}1',rx(y) if x1 is None else x1,y)
for c_,(x0,x1) in dict(D=(None,0),C=(15,105),B=(120,None)).items():
    for n,y in (('t',-107),('m',-159),('n',-211)): pt(f'{c_}{n}0',lx(y) if x0 is None else x0,y); pt(f'{c_}{n}1',rx(y) if x1 is None else x1,y)
pt('Db0',-177.26,yb(-177.26)); pt('Db1',0,yb(0)); pt('Cb0',15,yb(15)); pt('Cb1',105,yb(105)); pt('Bb0',120,yb(120)); pt('Bb1',181.333,yb(181.333))
for c_,x,ls in (('F',60,'tmb'),('A',165,'tmb'),('D',-68,'tmnb'),('C',60,'tmnb'),('B',165,'tmn')):
    for n in ls: pt(f'{c_}{n}h',x,{'t':0,'m':-46,'b':-92}[n] if c_ in 'FA' else {'t':-107,'m':-159,'n':-211}.get(n) or yb(x))
for n,y in (('t',0),('m',-46),('b',-92)): pt(f'A{n}k',210,y)
pt('Btk',210,-107); pt('Bmk',210,-159)
print('25 A-D',math.dist(V['Db0'],V['Et0']),287,'B-C',math.dist(V['Bb1'],V['At1']),290,'A-B',math.dist(V['Db0'],V['Bb1']),358.6)
OC=[]
def ocv(k,a,b):
    for i,z in enumerate((a,b)): d=math.dist(V[k],V[z]); V[f'{k}{"xy"[i]}']=tuple(V[k][j]+(V[z][j]-V[k][j])*3/d for j in(0,1))
    OC.append(k)
for m in 'EFA': ocv(f'{m}t0',f'{m}m0',f'{m}t1'); ocv(f'{m}t1',f'{m}t0',f'{m}m1'); ocv(f'{m}b1',f'{m}m1',f'{m}b0'); ocv(f'{m}b0',f'{m}b1',f'{m}m0')
for m in 'DCB': ocv(f'{m}t0',f'{m}m0',f'{m}t1'); ocv(f'{m}t1',f'{m}t0',f'{m}m1')
o2=lambda k:f'{k}x {k}y'
L=[('16e, lote 1',f"Em0 {o2('Et0')} {o2('Et1')} Em1",3286.78),('16e, lote 2',f"Em0 Em1 {o2('Eb1')} {o2('Eb0')}",4219.55),
('16c, lote 4',f"Fm0 {o2('Ft0')} Fth Fmh",2065.5),('16c, lote 1',f"Fmh Fth {o2('Ft1')} Fm1",2065.5),('16c, lote 3',f"Fm0 Fmh Fbh {o2('Fb0')}",2065.5),('16c, lote 2',f"Fmh Fm1 {o2('Fb1')} Fbh",2065.5),
('16a, lote 4',f"Am0 {o2('At0')} Ath Amh",2065.5),('16a, lote 5',"Amh Ath Atk Amk",2070),('16a, lote 3',f"Am0 Amh Abh {o2('Ab0')}",2065.5),('16a, lote 2',"Amh Amk Abk Abh",2070),('16a, lote 1',f"Abk Amk Atk {o2('At1')} Am1 {o2('Ab1')}",7161.18),
('16f, lote 6',f"Dm0 {o2('Dt0')} Dth Dmh",2706.55),('16f, lote 1',f"Dmh Dth {o2('Dt1')} Dm1",3531.5),('16f, lote 5',"Dn0 Dm0 Dmh Dnh",3902.6),('16f, lote 2',"Dnh Dmh Dm1 Dn1",3536),('16f, lote 4',"Db0 Dn0 Dnh Dbh",4999.48),('16f, lote 3',"Dbh Dnh Dn1 Db1",3423.39),
('16d, lote 6',f"Cm0 {o2('Ct0')} Cth Cmh",2335.5),('16d, lote 1',f"Cmh Cth {o2('Ct1')} Cm1",2335.5),('16d, lote 5',"Cn0 Cm0 Cmh Cnh",2340),('16d, lote 2',"Cnh Cmh Cm1 Cn1",2340),('16d, lote 4',"Cb0 Cn0 Cnh Cbh",2237.1),('16d, lote 3',"Cbh Cnh Cn1 Cb1",2219.24),
('16b, lote 5',f"Bm0 {o2('Bt0')} Bth Bmh",2335.5),('16b, lote 6',"Bmh Bth Btk Bmk",2340),('16b, lote 1',f"Bmk Btk {o2('Bt1')} Bm1",1788.78),('16b, lote 4',"Bn0 Bm0 Bmh Bnh",2340),('16b, lote 2',"Bnh Bmh Bmk Bm1 Bn1",2782.36),('16b, lote 3',"Bb0 Bn0 Bnh Bn1 Bb1",3574.29)]
CL=['Et1 Ft0 Fm0 Fb0 Eb1 Em1','Ft1 At0 Am0 Ab0 Fb1 Fm1','Dt1 Ct0 Cm0 Cn0 Cb0 Db1 Dn1 Dm1','Ct1 Bt0 Bm0 Bn0 Bb0 Cb1 Cn1 Cm1','Eb0 Eb1 Fb0 Fbh Fb1 Ab0 Abh Abk Ab1 Bt1 Btk Bth Bt0 Ct1 Cth Ct0 Dt1 Dth Dt0']
pg='perimetro||Db0 Dn0 Dm0 Dt0 Eb0 Em0 Et0 Et1 Ft0 Fth Ft1 At0 Ath Atk At1 Am1 Ab1 Bt1 Bm1 Bn1 Bb1 Bb0 Cb1 Cbh Cb0 Db1 Dbh|95210;'+';'.join(f'lote|{a}|{b}|{s}' for a,b,s in L)+';'+';'.join(f'afectada|Calle|{c}|' for c in CL)+';'+';'.join(f'ochava|Ochava|{k} {o2(k)}|' for k in OC)
S=set()
for z in pg.split(';'):
    r=z.split('|')[2].split(); S|={'-'.join(sorted(t)) for t in zip(r,r[1:]+r[:1])}
p(25,pxs(V),ent(V,','.join(sorted(S))),'',pg,rot=45,col='',wh=None,
t='José Luis Orden',f='16 abr. 1948',y=1948,pr=CA,o='División en 6 manzanas y 29 lotes, con calles',l='Quinta 16, entre calles, cerca de la traza de la Ruta 7 y el camino de Mercedes a Campana',sup=95210,pd=[62,64,4109,4014,4225,3422],nm='Circ. I Secc. D Qta. 16 Mz. 16a, 16b, 16c, 16d, 16e y 16f',tipo='División')
p(26,'n4 156 589,n11 157 624,n5 151 1200,n8 233 1451,n7 1365 1459,n10 1391 1385,n6 1403 1353,n1 1504 1416,n9 1504 766','n4-n9 635.62,n9-n1 304,n4-n6 682.1,n6-n1 56.4,n11-n10 676.13,n10-n6 15.4,n11-n4 17.55,n5-n11 269.1,n8-n5 123,n8-n7 527.6,n7-n10 37','n4-n9-n1 97 18 45,n9-n1-n6 58 39 15,n9-n4-n6 24 06,n10-n11-n4 121 15 50,n11-n5-n8 162 00 30,n5-n8-n7 107 57 30,n8-n7-n10 109 31',
'perimetro||n4 n9 n1 n6 n10 n7 n8 n5 n11|225267;lote|A (377c)|n4 n9 n1 n6|95841;lote|B (377d)|n11 n10 n7 n8 n5|119214;afectada|C, ocupado por el Ferrocarril Compañía General|n4 n6 n10 n11|10212',rot=45,col='n4-n6-n1,n5-n11-n4,n7-n10-n6',wh=(2000,1711),
t='Juan Luis Pasarotti',f='11 may. 1948',y=1948,pr=FR,o='División en 2 lotes y franja del ferrocarril',l='Junto a Villa Ruiz, entre los caminos a San Antonio de Areco y a Luján',sup=225267,pd=[1314],nm='Circ. IV Parc. 377c y 377d',tipo='División')
p(27,'A 300 291,E 481 292,D 541 292,F 476 352,L 416 352,K 356 351,J 293 351,C 510 532,G 453 531,H 393 531,I 333 531,B 271 531,a 273 513,b 289 531','A-E 30,E-D 9.9,A-D 39.9,A-J 10,E-F 10,J-K 10,K-L 10,L-F 10,J-B 30.8,I-K 30.8,H-L 30.8,G-F 30.8,D-C 40.8,A-B 40.8,B-I 10,I-H 10,H-G 10,G-C 9.9,B-C 39.9,B-a 3,B-b 3','J-A-D 97 03 10,A-D-C 82 56 50,D-C-B 97 03 10,A-B-C 82 56 50',
'perimetro||A E D C G H I b a J|1611.13;lote|1 (5d)|J K I b a|301.2;lote|2 (5c)|K L H I|305.67;lote|3 (5b)|L F G H|305.67;lote|4 (5a)|E D C G F|400.86;lote|5 (5e)|A E F L K J|297.73;ochava|Ochava|B a b|4.47',rot=88,col='A-E-D,A-J-a-B,B-b-I-H-G-C,J-K-L-F,E-F-G',wh=(682,981),
t='Primo Cairo',f='30 abr. 1948',y=1948,pr=CA,o='Subdivisión de la parcela 5 en 5 lotes',l='Avenida España y Sarmiento',sup=1615.6,pd=[2951],nm='Circ. I Secc. A Mz. 35 Parc. 5a, 5b, 5c, 5d y 5e',tipo='División')
p(28,'A 418 321,a 418 335,b 432 323,B 612 342,C 612 701,D 418 678,c 418 664,d 432 680','A-B 40.7,D-A 86,C-B 87.4,D-C 40.7,A-a 3,A-b 3,D-c 3,D-d 3','D-A-B 85 48',
'perimetro|1|b B C d c a|3504.43;ochava|Ochava|A a b|4.49;ochava|Ochava|D c d|4.47',rot=-3,col='A-b-B,A-a-c-D,D-d-C',wh=(740,1004),
t='Juan Rosso e hijos',f='30 abr. 1948',y=1948,pr=CA,o='Mensura',l='Italia, entre José Pichetto y avenida 25 de Mayo',sup=3513.39,pd=[1784],nm='Circ. I Secc. B Mz. 177 Parc. 1',tipo='Otra')
p(29,'A 529 854,a 530 886,b 571 857,E 1014 896,c 1426 931,B 1456 934,d 1456 966,G 1453 1155,C 1452 1383,D 527 1318,F 1014 1124','A-B 84,A-E 44,b-E 41,E-c 37,E-B 40,D-A 41.96,C-B 40.7,C-G 20.7,G-B 20,F-E 20,F-G 40,D-C 83.89,A-a 3,A-b 3,B-c 3,B-d 3','D-A-B 85 08 50,A-B-C 94 51 10,B-C-D 86 00 20,C-D-A 93 59 40',
'perimetro||a b E c d G C D|3450.33;lote|1 (1b)|E c d G F|792.65;lote|2 (1a)|a b E F G C D|2657.69;ochava|Ochava|A a b|4.48;ochava|Ochava|B c d|4.48',rot=-4,col='A-b-E-c-B,B-d-G-C,A-a-D',wh=(2000,1735),
t='Roque José, Pedro Antonio y Vicente José Rocha',f='30 abr. 1948',y=1948,pr=CA,o='División en 2 lotes',l='Urquiza, entre San Lorenzo e Ituzaingó',sup=3459.3,pd=[3012],nm='Circ. I Secc. C Mz. 252 Parc. 1a y 1b',tipo='División')
p(30,'H 254 305,G 325 305,F 506 305,E 525 545,C 342 545,B 271 545','H-F 43.25,H-G 12,G-F 31.25,B-C 12,C-E 31.25,B-E 43.25,B-H 40.7,C-G 40.7,E-F 40.7','B-E-F 85 43 40',
'perimetro||H G F E C B|1755.6;lote|1 (6a)|G F E C|1268.5;lote|2 (6b)|H G C B|487.1',rot=-8,col='H-G-F,B-C-E',wh=(658,981),
t='Inés Garone y Lagrossa de Farola',f='30 abr. 1948',y=1948,pr=CA,o='División en 2 lotes',l='Moreno, a 9,80 m de Francia',sup=1755.6,pd=[2497],nm='Circ. I Secc. A Mz. 40 Parc. 6a y 6b',tipo='División')
p(31,'A 794 915,B 992 915,C 1257 915,D 1226 1424,F 982 1421,E 769 1422,H 982 1065','A-B 7.45,B-C 9.84,A-C 17.29,E-A 19.3,H-B 5.55,F-H 13.69,D-C 19.2,E-F 8.2,F-D 9,E-D 17.2','E-A-C 92 28 40,B-C-D 87 14 20,C-D-E 93 06,D-E-A 87 10 30,D-F-H 90 25 10',
'perimetro||A B C D F E|331.58;lote|2a (10b)|B C D F H|183.23;lote|2b (10a)|A B H F E|148.34',rot=-9,col='A-B-C,E-F-D',wh=(2000,1672),
t='Eloísa Guillermina Caballero de Maurette',f='30 abr. 1948',y=1948,pr=CA,o='Subdivisión del lote 2 en 2 lotes',l='San Martín, a 19,45 m de Moreno',sup=331.58,nm='Circ. I Secc. A Mz. 43 Parc. 10a y 10b',tipo='División')

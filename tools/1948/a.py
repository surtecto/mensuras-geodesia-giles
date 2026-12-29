from leer import *; import math; P,p=nuevo()
def pxs(Z): return ','.join(f'{k} {x:.3f} {-y:.3f}' for k,(x,y) in Z.items())
def ro(L): return ';'.join(f'lote|{a}|{b}|{s}' for a,b,s in L)
def az(q,d,b): b=math.radians(b); return (q[0]+d*math.sin(b),q[1]+d*math.cos(b)) # rumbo desde el norte, horario
def pol(q,d,e): e=math.radians(e); return (q[0]+d*math.cos(e),q[1]+d*math.sin(e))
def ent(V,t):
    o=[]
    for s in t.split(','): a,b=s.split('-'); o.append(f'{s} {math.dist(V[a],V[b]):.3f}')
    return ','.join(o)
p(1,'A 386 674,a 383 640,b 420 674,B 605 675,C 571 246,D 355 245','A-B 20,A-D 39.65,B-C 39.65,D-C 20,A-a 3,A-b 3','D-A-B 94 45,A-B-C 85 15,B-C-D 94 45,C-D-A 85 15',
'perimetro|10|b B C D a|785.825;ochava|Ochava|A a b|4.488',rot=-8,col='A-a-D,A-b-B',wh=(706,1041),
t='Ramón Ángel Perrupato y Rosa Curva',f='11 oct. 1947',y=1947,pr=CA,o='Mensura por posesión treintañal',l='Bernardo de Irigoyen y Saavedra',sup=785.825,nm='Circ. I Secc. A Mz. 17 Parc. 10',tipo='Otra')
# 2: medidas en metros, con la línea de la calle Alem y el camino a Mercedes vertical
V={}; V['A']=(0,0); V['P']=(0,591); V['O']=(0,621.21); V['N']=(0,651.31); V['M']=(0,681.33); V['I']=(0,731.73)
V['D']=pol(V['P'],282.9,6.864); V['R']=pol(V['N'],193.82,-2.0); V['H']=pol(V['I'],49.36,-1.8)
u=lambda x:pol(V['M'],x,-2.057)
V['m']=u(87.47); V['e']=u(101.47); V['E']=u(158.487); V['f']=pol(V['m'],34.8,92.589); V['F']=pol(V['e'],30,92.589)
k=math.dist(V['f'],V['F']); V['G']=tuple(V['F'][i]+(V['f'][i]-V['F'][i])*54.75/k for i in(0,1))
V['n']=pol(V['N'],88.875,-2); V['n2']=pol(V['N'],102.875,-2); V['o']=pol(V['O'],90.215,6.864); V['o2']=pol(V['O'],104.239,6.864)
V['C']=pol(V['D'],2995.7,-22.594); V['B']=pol(V['A'],2833.4,-22.592)
def oc(k,a,b): # ochava de 3 x 3
    for i,z in enumerate((a,b)): d=math.dist(V[k],V[z]); V[f'{k}{i+5}']=tuple(V[k][j]+(V[z][j]-V[k][j])*3/d for j in(0,1))
for k_ in(('M','I','m'),('m','M','f'),('e','F','E'),('N','O','n'),('O','N','o'),('n','N','o'),('o','n','O'),('n2','R','o2'),('o2','n2','R')): oc(*k_)
print('2: B-C',math.dist(V['B'],V['C']),708.2,'E-D',math.dist(V['E'],V['D']),132.7,'O-R',math.dist(V['O'],V['R']),195.1,'H-G',math.dist(V['H'],V['G']))
S='A-P,P-O,O-N,N-M,M-I,P-D,N-R,O-R,I-H,H-G,M-E,M-m,m-e,m-f,e-F,F-G,F-E,E-D,D-C,C-B,A-B,N-n,O-o,n-o,n2-o2,N-n2,O-o2'+''.join(f',{k}-{k}{i}' for k in('M','m','e','N','O','n','o','n2','o2') for i in(5,6))
p(2,pxs(V),ent(V,S),'','perimetro||A P O N M I H G f F E D C B|2100216.02;lote|1|M5 I H G f m6 m5 M6|3997.55;lote|2, vendido para la Escuela Nº 3|e5 F E e6|847.71;lote|3|N6 n5 n6 o5 o6 O6 O5 N5|2048.51;lote|4|n25 R o26 o25 n26|628.18;lote|5|A P D C B|2078822.4;afectada|Av. 25 de Mayo|M E D R N|5833.2;afectada|Ruta 7|O R D P|7636.5;afectada|Calle Intendente Guevara (a)|n n2 o2 o|210.6;afectada|Calle Intendente Guevara (b)|m f F e|450.78;'+';'.join(f'ochava|Ochava|{k} {k}5 {k}6|4.49' for k in('M','m','e','N','O','n','o','n2','o2')),rot=-16,
col='A-P-O-N-M-I,N-n-n2-R,O-o-o2-R,f-F,M-m-e-E',wh=None,
t='Juana Pichetto de Gazzaniga',f='nov. 1947',y=1947,pr=CA,o='División en 5 lotes, con reserva para calles y ruta',l='Entre el camino a Mercedes, la Ruta 7 y los caminos vecinales al cementerio',sup=2100216.02,pd=[782],nm='Circ. II Parc. 123a, 123b y 123c; Circ. I Secc. C Mz. 289 Parc. 1',tipo='División',obs='El lote 5 son 207 ha entre la Ruta 7 y el camino vecinal del sur.')
# 3: La Armonía, por rumbos
V={}; UL=43+5/60; AC=133.5; VE=132+38/60; CD=133+7/60; E1=113.8; E2=203.75; WF=43+29/60
V['V']=(0,0); V['T']=az(V['V'],2976.2,UL); V['19']=az(V['T'],417.6,AC+180); t=lambda x,d=0:az(az(V['T'],x,AC),d,UL+180)
V['20']=az(V['19'],200,AC); V['22']=az(V['19'],714.8,AC); V['23']=t(509.7); V['24']=t(525.64); V['25']=t(768.54); V['29']=t(769); V['26']=t(1508)
V['F']=az(V['19'],711,WF); V['F1']=az(V['F'],27,105.783); V['B']=az(V['F1'],1021,E1); V['8']=az(V['B'],400,E2); V['a14']=az(V['8'],66.4,E1)
V['1']=az(V['19'],688.4,WF); V['99']=az(V['1'],36.1,105.783)
V['2']=az(V['99'],178.5,E1); V['3']=az(V['2'],226.1,E1); V['4']=az(V['3'],142.5,E1); V['9']=az(V['8'],200,E1+180); V['10']=az(V['8'],400,E1+180); V['11']=az(V['10'],15,E1+180); V['12']=az(V['11'],200,E1+180)
V['7']=az(V['8'],380,E2+180); V['6']=az(V['9'],380,E2+180); V['5']=az(V['6'],142.5,E1+180); V['96']=az(V['10'],322.5,E2+180); V['97']=az(V['11'],322.5,E2+180)
V['K5']=az(V['10'],380,E2+180); V['K4']=az(V['11'],380,E2+180); V['Q5']=az(V['10'],400,E2+180); V['Q4']=az(V['11'],400,E2+180)
V['13']=az(V['10'],15,E2); V['x']=az(V['11'],15,E2); V['14']=az(V['13'],461.1,E1); V['15']=az(V['13'],163.5,E2); V['16']=az(V['15'],403.3,E1); V['17']=az(V['15'],190,E2); V['18']=az(V['17'],336.1,E1)
print('3: 24',math.dist(V['24'],az(V['17'],222.8,E2)),'23',math.dist(V['23'],az(V['11'],585.9,E2)),'22',math.dist(V['22'],az(V['12'],514.3,E2)),'20-2',math.dist(V['20'],V['2']),765.4,'A-25',math.dist(V['a14'],V['25']),713,'4',math.dist(V['4'],V['K4']),'12-3',math.dist(V['12'],V['3']),380)
for i,k in enumerate((30,34,38,42,46,50)): V[str(k)]=t(0,250*(i+1))
for i,k in enumerate((31,35,39,43,47,52)): V[str(k)]=t(754,250*(i+1))
for i,k in enumerate((32,36,40,44)): V[str(k)]=t(769,250*(i+1))
for i,k in enumerate((33,37,41,45)): V[str(k)]=t(1508,250*(i+1))
V['27']=az(V['23'],15.9,E2); V['28']=t(754,15); V['53']=t(0,2122.8); V['55']=t(754,1654.9); V['56']=t(769,1645.6); V['57']=t(1508,1187); V['48']=t(1044,1000); V['49']=t(1044,1475); V['51']=t(273,1500); V['54']=t(273,1953.4)
b=lambda x,h:az(az(V['V'],x,VE),h,UL)
V['64']=b(0,346); V['58']=b(0,798.2); V['68']=b(754,0); V['66']=b(754,346); V['60']=b(754,1278.2); V['65']=b(443,346); V['59']=b(443,1090.2); V['95']=b(769,0); V['72']=b(769,953.6); V['94']=b(1138.5,0); V['73']=b(1138.5,950.5); V['93']=b(1508,0); V['74']=b(1508,947.4)
V['103']=az(V['58'],193.6,101.567); V['102']=az(V['103'],158,94.25)
V['69']=b(769,968.6); V['61']=b(769,1287.4); V['70']=az(V['69'],325,CD); V['71']=az(V['69'],739,CD); V['100']=az(V['70'],323,UL); V['62']=az(V['70'],518.3,UL); V['101']=az(V['71'],323,UL); V['63']=az(V['71'],772.4,UL); V['C']=az(V['71'],7.5,UL+180)
c=lambda i,h:az(az(V['V'],1508+363+365*i if i<6 else 4426,VE),h,43.35)
for i,(k,m,h) in enumerate(((92,75,944.25),(91,76,941.1),(90,77,937.95),(89,78,934.8),(88,79,931.65),(87,80,928.5))): V[str(k)]=c(i,0); V[str(m)]=c(i,h)
V['86']=c(5,460); V['85']=c(6,0); V['84']=c(6,460); V['83']=c(6,924.7); V['D']=c(6,929.7); V['Ka']=az(V['D'],292.5,CD+180); V['82']=az(V['Ka'],5,CD+90); V['81']=az(V['Ka'],7.5,CD+90)
print('102-59',math.dist(V['102'],V['59']),181.7,'59-60',math.dist(V['59'],V['60']),364.8,'56-49',math.dist(V['56'],V['49']),322.6,'62-63',math.dist(V['62'],V['63']),485.7,'61-62',math.dist(V['61'],V['62']),381.2,'C-74',math.dist(V['C'],V['74']),7.5,'C-D',math.dist(V['C'],V['D']),2922.5,'74-75',math.dist(V['74'],V['75']),367.5,'80-81',math.dist(V['80'],V['81']),437.5,'57-63',math.dist(V['57'],V['63']),'C-S',math.dist(V['C'],V['26']),1998.5)
nmL={1:'1517i',2:'1517j',3:'1517k',4:'1517m',5:'1517n',6:'1517p',7:'1518p',8:'1518r',9:'1518s',10:'1181',11:'1182',12:'1183',13:'1184',14:'1185',15:'1186',16:'1187',17:'1188',18:'1189',19:'1190',20:'1193',21:'1194',22:'1191',23:'1192',24:'1198',25:'1199',26:'1195',27:'1196',28:'1197',29:'1500'}|{30+i:str(1501+i) for i in range(10)}
RG={1:'19 1 99 2 20',2:'20 2 3 12 22',3:'12 3 4 97 11',4:'10 96 5 6 9',5:'9 6 7 8',6:'22 12 11 x 23',7:'13 14 16 15',8:'15 16 18 17',9:'17 18 25 24',10:'T 22 23 27 28 31 30',11:'29 26 33 32',12:'30 31 35 34',13:'32 33 37 36',14:'34 35 39 38',15:'36 37 41 40',16:'38 39 43 42',17:'40 41 45 48 44',18:'42 43 47 46',19:'46 47 52 51 50',20:'44 48 49 56',21:'48 45 57 49',22:'50 51 54 53',23:'51 52 55 54',24:'58 103 102 59 65 64',25:'59 60 66 65',26:'69 61 62 100 70',27:'100 62 63 101',28:'70 100 101 71',29:'V 64 65 66 68',30:'95 72 73 94',31:'94 73 74 93',32:'93 74 75 92',33:'92 75 76 91',34:'91 76 77 90',35:'90 77 78 89',36:'89 78 79 88',37:'88 79 80 86 87',38:'86 80 81 82 83 84',39:'87 86 84 85'}
SU=[14.583,29.8157,7.4358,7.436,7.6,11.002,7.0665,7.0243,7.6684,18.4851,18.4744]+[18.8494,18.4744]*3+[18.8494,18.8494,15.4078,15.3579,14.6897,14.6292,26.4876,26.0672,13.6029,13.3453,13.3722,26.0871,35.1782,35.0637,34.5453,34.4076,34.2927,34.1777,34.0627,33.9477,34.044,33.5773]
CAL=[('afectada','Reserva para la Ruta 8, al oeste','F F1 Q4 K4 4 3 2 99 1',12137),('afectada','Reserva para la Ruta 8, al este','Q5 B 7 6 5 K5',8000),('existente','Calle existente, fuera del título','Q4 Q5 K5 96 10 13 x 11 97 K4',6225),('existente','Calle existente al nordeste, fuera del título','10 9 8 a14 14 13',6956),('afectada','Calle entre los lotes 6 y 9','x 13 15 17 24 23',8604),('afectada','Calle al norte del lote 10','23 24 25 29 28 27',3849),('afectada','Calle central','28 29 32 36 40 44 56 55 52 47 43 39 35 31',24529),('afectada','Camino en diagonal','53 54 55 56 49 57 63 62 61 60 59 102 103 58',52928),('afectada','Calle entre los lotes 25 y 30','60 61 69 72 95 68 66',19242),('afectada','Calle al sur de los lotes 26 y 28','69 70 71 C 74 73 72',11085),('afectada','Medio camino al nordeste, 7,50 m','C Ka 82 81 80 79 78 77 76 75 74',19125),('afectada','Medio camino al nordeste, 5 m','Ka D 83 82',1452),('ochava','Ochava de visibilidad','4 K4 97',1653),('ochava','Ochava de visibilidad','5 K5 96',1653)]
pol3='perimetro||V 64 58 53 50 46 42 38 34 30 T 20 19 1 F F1 Q4 Q5 B 7 8 a14 14 16 18 25 29 26 33 37 41 45 57 63 101 71 C Ka D 83 84 85 87 88 89 90 91 92 93 94 95 68|8264700;'+ro([(f'{n} ({nmL[n]})',RG[n],round(SU[n-1]*1e4,1)) for n in range(1,40)])+';'+';'.join(f'{a}|{b}|{c_}|{d}' for a,b,c_,d in CAL)
S=set()
for z in pol3.split(';'):
    r=z.split('|')[2].split()
    for a,b_ in zip(r,r[1:]+r[:1]): S.add('-'.join(sorted((a,b_))))
p(3,pxs(V),ent(V,','.join(sorted(S))),'',pol3,rot=0,
col='V-64-58-53-50-46-42-38-34-30-T,19-20-T-22-23-24-25-29-26,26-33-37-41-45-57-63-101-71-C,C-Ka-D,D-83-84-85,V-68-95-94-93-92-91-90-89-88-87-85,28-31-35-39-43-47-52-55,29-32-36-40-44-56,60-66-68,61-69-72-95,x-11-97-K4-Q4,13-10-96-K5-Q5,13-15-17-24,x-23,69-70-71,72-73-74',wh=None,
t='La Armonía S.A. Ganadera, Comercial e Industrial',f='26 ene. 1948',y=1948,pr='Agrim. Carlos G. Doddy',o='División en 39 lotes, con calles y reserva para la Ruta 8',l='Estancia "La Maravilla", entre la Ruta 8 y el camino a la estación Gaynor',sup=8251519,pd=[5171,5170,5169,5182,1001],nm='Circ. XII Parc. 1181 a 1199, 1500 a 1510, 1517i a 1517p y 1518p a 1518s',tipo='División')
p(4,'A 349 568,a 345 537,b 383 567,F 469 562,B 560 557,C 532 321,E 442 321,D 321 322','A-B 19.85,A-F 11.1,F-B 8.75,A-D 23.25,B-C 22.4,D-C 19.85,D-E 11.35,E-C 8.5,F-E 22.75,A-a 3,A-b 3','A-D-C 83 56 40,D-C-B 96 15 10,E-F-B 93 04',
'perimetro||a b F B C E D|446.83;lote|1 (6b)|a b F E D|252.75;lote|2 (6a)|F B C E|194.08;ochava|Ochava|A a b|4.49',rot=-5,col='A-a-D,A-b-F-B,D-E-C',wh=(710,1025),
t='Ángel Carusso',f='27 nov. 1947',y=1947,pr=CA,o='División en 2 lotes',l='Bernardo de Irigoyen y Manuel Quintana',sup=451.32,pd=[3140],nm='Circ. I Secc. B Mz. 116 Parc. 6a y 6b',tipo='División')
p(5,'A 1297 1281,a 1297 1229,b 1242 1281,G 829 1279,F 494 1277,E 505 1078,D 271 1083,I 277 827,C 283 530,B 1257 531,J 1273 821,H 840 825','A-B 41.1,A-a 3,A-b 3,a-J 22.1,J-B 16,C-B 52.35,D-C 30,D-I 14,I-C 16,D-E 12.9,F-E 10.75,F-G 17.85,G-b 22.2,F-A 43.05,I-J 53.504,I-H 30.304,H-J 23.2,G-H 24.875','D-C-B 90 57 40,C-B-A 93 09 55,I-D-E 88 44 35,E-F-G 86 05 20,F-G-H 90 54 55,B-J-I 86 51 35',
'perimetro||a b G F E D I C B J|2057.26;lote|1|a b G H J|599.15;lote|2|J B C I H|846.04;lote|3|G H I D E F|611.98;ochava|Ochava|A a b|4.49',rot=-3,col='A-a-J-B,A-b-G-F,D-I-C,I-H-J',wh=(2000,1704),
t='Ángel Piazzo',f='19 oct. 1947',y=1947,pr=CA,o='División por adjudicación judicial, en 3 lotes',l='Sarmiento y Maipú',sup=2061.75,pd=[2941,2939],nm='Circ. I Secc. A Mz. 33 Parc. 7a',tipo='División')
p(6,'A 595 1241,E 582 1029,D 573 922,G 1424 934,C 1649 937,B 1665 1247,F 1428 997','A-B 40.023,A-D 11.79,A-E 7.79,E-D 4,B-C 11.71,D-C 40.164,D-G 31.811,G-C 8.353,E-F 31.729,F-G 2.35','A-D-C 85 33 30,D-C-B 93 39 30,C-B-A 86 27 30,D-A-B 94 19 30,D-E-F 91 28',
'perimetro||A E D G C B|469.95;lote|3a (10)|E D G F|100.7;lote|3b (9a)|A B C G F E|369.25',rot=-6,col='A-E-D,D-G-C',wh=(2000,1676),
t='Raymundo Juan Ronzini',f='31 dic. 1947',y=1947,pr=CA,o='Subdivisión del lote 3 en 2 lotes',l='Rivadavia, a 26,51 m de Juan F. Suero',sup=469.95,pd=[2926],nm='Circ. I Secc. A Mz. 10 Parc. 9a y 10',tipo='División',obs='El lote 3a es para anexar al lote 2 lindero.')
p(7,'A 430 362,a1 443 362,a2 430 375,B 518 362,C 606 362,D 606 729,E 518 729,F 430 729,f1 443 729,f2 430 716','A-F 85,A-B 20.24,B-C 20.43,C-D 84.86,E-D 20.42,F-E 20.78,B-E 84.94,A-a1 3,A-a2 3,F-f1 3,F-f2 3','F-A-C 90 09 50,B-C-D 90 12,A-F-D 89 38 30',
'perimetro||a1 B C D E f1 f2 a2|3467.63;lote|7a (7b)|a1 B E f1 f2 a2|1733.81;lote|7b (7a)|B C D E|1733.82;ochava|Ochava|A a1 a2|4.49;ochava|Ochava|F f1 f2|4.47',rot=68,col='A-a1-B-C,F-f1-E-D,A-a2-f2-F',wh=(723,1018),
t='Simón Claudio Pérez',f='ene. 1948',y=1948,pr='Ing. Civil Héctor J. Franco',o='División de la parcela 7 en 2 lotes',l='Parcela 7 del plano 94-38-1947, entre tres calles',sup=3467.63,pd=[2509],nm='Circ. I Secc. B Mz. 164b Parc. 7a y 7b',tipo='División')
p(8,'A 290 673,B 398 673,C 385 248,D 283 248','A-B 11,B-C 42.45,D-C 10.5,A-D 42.45','D-A-B 91 16 40,A-B-C 87 ,B-C-D 93 15 40,C-D-A 88 27 40',
'perimetro|7|A B C D|455.81',rot=-5,wh=(669,966),t='Carlos Di Giorgi',f='10 ene. 1948',y=1948,pr=CA,o='Mensura por posesión treintañal',l='17 de Octubre, a 30,70 m de Maipú',sup=455.81,nm='Circ. I Secc. B Mz. 144 Parc. 7',tipo='Otra')
p(9,'A 416 979,a 414 945,b 455 979,F 1071 977,B 1319 976,c 1285 977,d 1317 942,C 1280 528,E 1033 524,D 379 515','A-B 81.4,A-D 42.35,B-C 41.2,D-C 81.4,D-E 60.768,E-C 20.632,F-E 41.487,b-F 57.797,F-c 17.603,A-a 3,A-b 3,B-c 3,B-d 3','A-D-C 84 41 40,D-C-B 95 25 20,C-B-A 85 23,D-A-B 94 30',
'perimetro||a b F c d C E D|3378.68;lote|1 (2a)|F c d C E|844.67;lote|2 (3)|a b F E D|2534.01;ochava|Ochava|A a b|4.49;ochava|Ochava|B c d|4.49',rot=-7,col='A-b-F-c-B,A-a-D,B-d-C,D-E-C',wh=(2000,1719),
t='Juan Bocconi',f='21 ene. 1948',y=1948,pr=CA,o='División en 2 lotes',l='Urquiza, entre Cecilio Manchi y San Andrés',sup=3387.65,pd=[1992],nm='Circ. I Secc. C Mz. 249 Parc. 2a y 3',tipo='División')
p(10,'D 291 108,C 677 111,F 945 113,G 952 134,H 677 131,I 666 562,J 874 527,K 1071 462,L 1079 482,M 879 547,N 665 583,U 817 558,V 903 747,O 1114 578,R 944 709,Q 948 717,Z 884 765,S 835 804,T 791 804,B 657 858,A 289 1003,f1 1013 113,f2 1214 113,g1 1049 212,g2 1231 214,h1 1085 314,h2 1236 312,i1 1122 421,i2 1235 420,j 1168 538,k 1238 487',
'A-D 754.5,D-C 325.45,C-F 227.7,D-F 553.15,B-C 630.24,I-H 363.903,N-C 398.25,B-N 231.99,A-B 337.085,B-T 121.715,T-S 35.2,S-Z 53.65,Z-V 22.05,V-Q 36.8,C-H 16.003,I-N 18.344,K-L 18.01,H-G 234.014,F-G 17.12,Q-R 4.4,R-O 183.2,I-J 177.697,J-K 181.795,N-U 130,U-M 52.55,M-L 180.95,K-G 293.9,O-F 417.1,O-L 88.07,U-V 175,F-f1 57.26,f1-f2 173.6,g1-g2 157.792,h1-h2 136.132,i1-i2 89.587,f1-g1 90,g1-h1 90,h1-i1 100,i1-j 100.75,f2-g2 84.26,g2-h2 84.26,h2-i2 93.622,i2-k 61.258,j-k 72.33',
'A-D-C 90,D-C-B 88 53 45,D-A-B 68 21 10,A-B-N 112 45 05,M-U-V 75 13 40,L-O-R 107 27,I-H-G 91 06 15,H-G-K 110 34 40,H-I-J 78 53 10,I-J-K 171 10 05,G-K-J 88 15 50,B-N-U 101 06 50,U-M-L 171 10 05,M-L-O 91 44 10',
'perimetro|Entre los caminos|A D C F G K L O R Q V Z S T B|;perimetro|Al este del camino a San Antonio de Areco|f1 f2 g2 h2 h1 g1|26394;perimetro|Lote 8|i1 i2 k j|5685;lote|1 (99a)|H G K J I|;lote|2 (101a)|U M L O R Q V|;lote|3 (100a)|N U V Z S T B|36213.5;lote|4 (98a)|A D C H I N B|223733;lote|5 (102)|f1 f2 g2 g1|13961;lote|6 (103)|g1 g2 h2 h1|12433;lote|8 (105)|i1 i2 k j|5685;existente|Calle privada al norte|C F G H|3693.11;existente|Calle privada, 18 m|I J K L M U N|6503.28;contexto|7, vendido en 1931|h1 h2 i2 i1|10808',
rot=-38,col='D-C-F-f1-f2,C-H-I-N-B,F-G-K-L-O,A-B-T,N-U-M,f1-g1-h1-i1-j',wh=(2000,1109),
t='José Manuel Méndez y Álvarez',f='19 ene. 1948',y=1948,pr=CA,o='División en lotes, con calles de carácter privado',l='Entre el camino general a Carmen de Areco, el camino a San Antonio de Areco y el arroyo de Giles',sup=428872.66,pd=[1066],nm='Circ. II Parc. 98a, 99a, 100a, 101a, 102, 103 y 105',tipo='División',obs='Los lotes 5, 6 y 8 repiten el plano del Agrim. Reyna del 11 de mayo de 1931.')

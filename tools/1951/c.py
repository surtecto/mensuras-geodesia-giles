from leer import *; P,p=nuevo(); import math
import numpy as np
from shapely.geometry import Polygon,box,LineString
from shapely import affinity
ov='Agrim. Oscar V. Caminos'; hf='Ing. Héctor J. Franco'; mb='Agrim. Mario B. Bouilly'
def ex(n,Z,polys,**f):
    """Z en metros, y hacia arriba"""
    p(n,','.join(f'{k} {x:.3f} {-y:.3f}' for k,(x,y) in Z.items()),'','',polys,wh=None,**f); P[n]['exact']={k:(float(x),float(y)) for k,(x,y) in Z.items()}
p(13,'D 208 1155,e 441 1162,h 505 1163,c 946 1170,C 1006 1171,k 1008 1231,B 1037 1609,G 529 1606,F 466 1605,A 229 1606',
'D-e 12,e-h 3.5,h-c 21.9,c-C 3,D-C 40.4,c-k 4.44,C-k 3,k-B 19.45,C-B 22.45,B-G 25.3,G-F 3.5,F-A 12,A-B 40.8,A-D 23.1,F-e 22.899,G-h 22.84','D-A-F 93 27,A-D-e 85 35,c-C-k 95 33,C-B-G 85 24,D-e-F 94 25',
'perimetro||D e h c C k B G F A|921.7375;lote|1a (2b)|h c k B G|562.0845;lote|1b (se une al lote 2, parc. 2c)|e h G F|79.849;lote|2 (2a, parc. 2c)|D e F A|275.325;afectada|Ochava|c C k|4.479',rot=-10,col='D-e-h-c-C,A-F-G-B,C-k-B',wh=(1426,2506),
t='Atilio Ramón Branchini',f='21 feb. 1951',y=1951,pr=ov,o='Subdivisión del lote 1 en 2 fracciones, una para unir al lote 2, con ochava',l='Manuel Quintana y Lavalle',sup=921.7375,pd=[3062],nm='Circ. I Secc. B Mz. 135 Parc. 2b y Parc. 2c',tipo='División',obs='El plano da 921,74 m² medidos contra 1.008,89 m² de título.')
p(14,'D 678 769,c 1008 770,C 1064 770,k 1076 835,F 1134 1340,B 1151 1451,A 767 1452,E 752 1340','D-c 16.4,c-C 3,D-C 19.4,C-k 3,c-k 4.494,k-F 26.4,F-B 6,B-C 35.4,A-B 19.4,A-E 6,E-D 29.4,A-D 35.4,E-F 19.4','A-D-c 83 08,D-C-k 96 52,A-E-F 83 08,E-A-B 96 52,A-B-F 83 08',
'perimetro||D c C k F B A E|681.8;lote|1a (para unir al lindero oeste)|E F B A|115.56;lote|1b (5a)|D c k F E|561.7725;afectada|Ochava|c C k|4.4675',rot=-12,col='D-c-C,C-k-F-B,D-E-A',wh=(1406,2485),
t='Josefa Civerra de Llames',f='19 feb. 1951',y=1951,pr=ov,o='División en 2 lotes, uno para unir al lindero, con ochava',l='Domingo Hidalgo y Chacabuco',sup=681.8,pd=[3049],nm='Circ. I Secc. A Mz. 22 Parc. 5a',tipo='División',obs='El plano da 681,80 m² medidos contra 794,49 m² de título. La fecha dice 1950, pero catastro intervino en marzo y Geodesia aprobó en junio de 1951.')
p(15,'D 832 566,E 1048 565,F 1191 564,G 1323 563,c 1413 562,C 1450 562,k 1456 602,O 1493 990,B 1507 1130,N 1093 1149,A 1014 1151,M 990 956,L 879 959,K 1083 1002,I 1219 998,H 1352 993,J 1191 726',
'D-E 17,E-F 11.4,F-G 10.85,G-c 7.3,c-C 3,D-C 49.55,C-k 3,c-k 4.459,k-O 30.9,C-O 33.9,O-B 12,C-B 45.9,A-B 41.1,N-B 34.45,A-N 6.65,A-M 15.95,M-L 8.7,L-D 31.9,E-K 35.223,K-N 11.977,E-N 47.2,F-J 13,J-I 21.772,G-H 34.486,K-I 11.4,I-H 10.85,H-O 11.687,K-O 33.937',
'L-D-E 84 27,D-E-K 93 47,E-F-J 90 28,F-G-H 93 31,D-C-O 96 13,D-L-M 94 02,L-M-A 265 23,M-A-N 93 39,N-B-O 86 12,K-O-C 86 12',
'perimetro||D E F G c C k O B N A M L|2189.167;lote|1 (3a)|D E K N A M L|631.435;lote|2 (3b)|E F J I K|385.141;lote|3 (3c)|F G H I J|388.221;lote|4 (3d)|G c k O H|370.45;lote|5 (3e)|K I H O B N|409.445;afectada|Ochava|c C k|4.475',
rot=-12,col='D-E-F-G-c-C,C-k-O-B,A-N-B,K-I-H-O,E-K-N',wh=(2000,1596),
t='María Teresa Rosello de Oberti, Juan Lorenzo y Miguel Ricardo Oberti y Rosello',f='29 ene. 1951',y=1951,pr=ov,o='División en 5 lotes, con ochava',l='Urquiza y Av. España',sup=2189.167,pd=[2868],nm='Circ. I Secc. B Mz. 146 Parc. 3a, Parc. 3b, Parc. 3c, Parc. 3d y Parc. 3e',tipo='División',obs='El plano da 2.189,17 m² medidos contra 2.508,02 m² de título. El número de manzana del sello no se lee bien.')
# 16: x sobre la Ruta 7, lados paralelos a 89°19'40"
w=np.array([math.cos(math.radians(89.3278)),math.sin(math.radians(89.3278))]); q=lambda x,h:np.array([x,0])+w*h
a=245.78; Z={'O':q(0,0),'R':q(418.28,0),'T':q(0,1276.84),'S':q(418.28,1280),'O1':q(0,20)}
xs=dict(a=a,b=a+26.25,c=a+52.5,d=a+67.5,e=a+102.5,f=a+137.5,g=418.28,h=a+86.25); hs=[20,80,140,200,260,320,335,624.87]
for k,x in xs.items():
    for i,hh in enumerate(hs): Z[f'{k}{i}']=q(x,hh)
L4=[('L (1050n)',1),('M (1050p)',2),('N (1050r)',3),('O (1050s)',4)]; R4=[('F (1050g)',1),('E (1050f)',2),('D (1050e)',3),('C (1050d)',4)]
use='a0 b0 c0 d0 e0 f0 g0 a1 b1 c1 d1 e1 f1 g1 a2 c2 d2 g2 a3 c3 d3 g3 a4 c4 d4 g4 a5 c5 d5 g5 a6 h6 g6 a7 h7 g7'.split()
Z={k:v for k,v in Z.items() if k in ('O','R','T','S','O1') or k in use}
ex(16,Z,'perimetro||O R g0 g1 g2 g3 g4 g5 g6 g7 S T O1|534699;lote|P (1050a)|O1 a0 a1 a2 a3 a4 a5 a6 a7 h7 g7 S T|422000;lote|A (1050b)|a6 h6 h7 a7|25000;lote|B (1050c)|h6 g6 g7 h7|25000;'
+''.join(f'lote|{n}|d{i} g{i} g{i+1} d{i+1}|6299.57;' for n,i in R4)+''.join(f'lote|{n}|a{i} c{i} c{i+1} a{i+1}|3149.78;' for n,i in L4)
+'lote|G (1050h)|f0 g0 g1 f1|2099.85;lote|H (1050i)|e0 f0 f1 e1|2099.85;lote|I (1050j)|d0 e0 e1 d1|2099.85;lote|J (1050k)|b0 c0 c1 b1|1574.89;lote|K (1050m)|a0 b0 b1 a1|1574.89;'
'afectada|Colectora de 20 m sobre la Ruta 7|O R g0 f0 e0 d0 c0 b0 a0 O1|8365.03;afectada|Calle de 15 m|c0 d0 d1 d2 d3 d4 d5 c5 c4 c3 c2 c1|4499.69;afectada|Calle transversal de 15 m|a5 c5 d5 g5 g6 h6 a6|2587.32',rot=-52,
t='José Carlos Carrega y Freggiaro',f='10 feb. 1951',y=1951,pr=hf,o='Mensura y división en 16 lotes, con colectora de la Ruta 7 y calles',l='Ruta Nacional 7, km 98 (Cuartel 8º)',sup=534699,pd=[],nm='Circ. IX Parc. 1050a a 1050k, Parc. 1050m, Parc. 1050n, Parc. 1050p, Parc. 1050r y Parc. 1050s',tipo='División',obs='Cede la colectora de 20 m y dos calles de 15 m (1,5452 ha). El título ya descontaba 0,8366 ha donadas a Vialidad Nacional para la ruta (folio 92 de 1943).')
p(17,'A 421 435,b 715 468,c 815 481,d 917 491,B 1259 531,e 1257 637,f 1255 738,k 1253 930,C 1253 963,m 1222 959,g 1141 948,h 1027 936,i 917 925,j 813 914,l 715 904,n 450 876,D 419 871,r 419 840,s 420 703,t 421 575,T 716 607,S 715 738,u 917 601,v 917 700,x 1027 711,y 1141 725',
'A-b 28.3,b-c 10,c-d 10,d-B 34.3,A-B 82.6,B-e 10,e-f 10,f-k 19.2,B-C 42.2,k-m 4.02,k-C 3,C-m 3,m-g 8.32,g-h 11.36,h-i 11.36,i-j 10.01,j-l 10.01,l-n 25.34,n-D 3,D-C 82.4,n-r 4.47,D-r 3,r-s 12.8,s-t 12.66,t-A 12.65,A-D 41.11,b-T 12.65,T-S 12.66,S-l 16.19,b-l 41.5,c-j 41.64,d-i 41.78,d-u 10,u-v 10,v-i 21.78,t-T 28.3,s-S 28.3,u-e 34.23,v-f 34.15,v-x 11.34,x-y 11.34,y-f 11.47,x-h 21.93,y-g 22.09',
'D-A-b 84 29,A-B-e 95 05,k-C-m 84 08,n-D-r 96 17,A-b-T 95 31,j-l-S 96 17',
'perimetro||A b c d B e f k C m g h i j l n D r s t|3420.2;lote|1|d B e u|341.18;lote|2|u e f v|340.43;lote|3|y f k m g|246.61;lote|4|x y g h|248.48;lote|5|v x h i|246.73;lote|6|c d u v i j|415.08;lote|7|b c j l S T|413.69;lote|8|s S l n r|446.09;lote|9|t T S s|356.62;lote|10|A b T t|356.34;afectada|Ochava España|n D r|4.47;afectada|Ochava Lavalle|k C m|4.48',
rot=-12,col='A-b-c-d-B,B-e-f-k-C,C-m-g-h-i-j-l-n-D,A-t-s-r-D,b-T-S-l,d-u-v-i,v-x-y-f',wh=(2000,1561),
t='Pascual Giardella',f='3 ene. 1951',y=1951,pr=mb,o='Mensura y división en 10 lotes, con ochavas',l='Avellaneda entre España y Lavalle',sup=3420.2,pd=[788],nm='Circ. I Secc. A Mz. 86',tipo='División',obs='El plano da 3.420,20 m² medidos contra 3.749,78 m² de título. Marca el límite de un futuro ensanche de la calle España (6,31 a 6,98 m), sin cederlo. El sello de catastro no se lee.')
# 18: (s,t) a lo largo y a traves del camino; B origen, AB horizontal
u=np.array([math.cos(math.radians(-34.7611)),math.sin(math.radians(-34.7611))]); v=np.array([-u[1],u[0]])
uv=lambda s,t:tuple(u*s+v*t)
C=uv(-1431.75,0); cd=math.radians(-34.7611+34.2528); D=(C[0]+1541.41*math.cos(cd),C[1]+1541.41*math.sin(cd)); D1=(C[0]+1534.41*math.cos(cd),C[1]+1534.41*math.sin(cd))
px=[(305,215),(322,330),(332,430),(328,480),(345,545),(385,600),(425,660),(437,735),(455,765),(555,840),(610,915),(625,965),(690,1040),(720,1070),(800,1083),(880,1090),(925,1125),(930,1180),(925,1260),(900,1325),(868,1400),(960,1465),(1000,1530),(960,1610),(905,1690),(890,1790),(905,1830),(1000,1905)]
A=(699.65,0); ar=[D1]+[(548.86+(x-693)/2.27-3,15+(1895-y)/2.27) for x,y in px]+[A]
TOT=Polygon([(0,0),C]+ar)
T0=50.43; q=lambda s0,s1,t0,t1:Polygon([uv(s0,t0),uv(s1,t0),uv(s1,t1),uv(s0,t1)])
E0=72.67; r=lambda x0,x1,y0,y1:box(x0,y0,x1,y1)
der=Polygon([uv(E0,T0),(3000,0),(3000,3000),uv(E0,3000)])
LO={236:(q(-1400,-1187.33,T0,400),9881.73),237:(q(-1187.33,-1087.33,T0,400),15005.5),238:(q(-1087.33,-987.33,T0,150.43),1e4),239:(q(-987.33,-887.33,T0,150.43),1e4),229:(q(-1087.33,-887.33,150.43,250.43),19813.43),221:(q(-1200,-887.33,250.43,900),10624.61),
240:(q(-872.33,-772.33,T0,150.43),1e4),241:(q(-772.33,-672.33,T0,150.43),1e4),242:(q(-672.33,-572.33,T0,150.43),1e4),230:(q(-872.33,-722.33,150.43,250.43),15e3),231:(q(-722.33,-572.33,150.43,250.43),15e3),222:(q(-872.33,-722.33,250.43,350.43),15e3),223:(q(-722.33,-572.33,250.43,350.43),15e3),215:(q(-872.33,-722.33,350.43,450.43),11453.16),216:(q(-722.33,-572.33,350.43,450.43),15e3),209:(q(-872.33,-572.33,450.43,900),13340.84),
243:(q(-557.33,-457.33,T0,150.43),1e4),244:(q(-457.33,-357.33,T0,150.43),1e4),245:(q(-357.33,-257.33,T0,150.43),1e4),202:(q(-557.33,-257.33,650.43,1200),16365.17),
246:(q(-242.33,-142.33,T0,150.43),1e4),247:(q(-142.33,-42.33,T0,150.43),1e4),248:(q(-42.33,57.67,T0,150.43),1e4),
206:(q(-242.33,-92.33,550.43,650.43),15e3),203:(q(-242.33,-92.33,650.43,750.43),15e3),207:(q(-92.33,57.67,550.43,750.43),25564.03),201:(q(-242.33,200,750.43,1500),13609.95),
249:(r(0,248.86,15,165),14692),250:(r(248.86,348.86,15,165),1e4*1.5),251:(r(348.86,448.86,15,165),1e4*1.5),228:(r(0,448.86,165,265),21120),252:(r(448.86,548.86,15,265),25e3),253:(r(548.86,900,15,265),26098.09),214:(r(0,900,265,365),34276.29),208:(r(0,900,365,900),17618.44)}
for i,(l,rr) in enumerate([((232,233),0),((224,225),0),((217,218),0),((210,211),0),((204,205),0)]):
    for j,k in enumerate(l): s0=-557.33+150*j; LO[k]=(q(s0,s0+150,150.43+100*i,250.43+100*i),12778.66 if k==204 else 15e3)
for i,l in enumerate([(234,235),(226,227),(219,220),(212,213)]):
    for j,k in enumerate(l): s0=-242.33+150*j; LO[k]=(q(s0,s0+150,150.43+100*i,250.43+100*i),15e3)
for k in (249,250,251,228,252,253,214,208): LO[k]=(LO[k][0].intersection(der),LO[k][1])
AF={'Camino de San Andrés de Giles a San Antonio':(Polygon([(0,0),C,uv(-1357.69,T0),uv(E0,T0)]),72168.10)}
AF['Calle de 15 m, entre quintas A y B']=(q(-887.33,-872.33,T0,900),None); AF['Calle de 15 m, entre quintas B y C']=(q(-572.33,-557.33,T0,900),None); AF['Calle de 15 m, entre quintas C y D']=(q(-257.33,-242.33,T0,1000),None); AF['Calle de 15 m, entre quintas D y E']=(q(57.67,72.67,T0,1000),None); AF['Calle de 15 m, lado sudoeste']=(Polygon([(88.45,0),(900,0),(900,15),(98.86,15)]),None)
Z={}; K={}
def cl(g):
    g=g.intersection(TOT); g=max(g.geoms,key=lambda z:z.area) if g.geom_type!='Polygon' else g
    o=[]
    for x,y in list(g.exterior.coords)[:-1]:
        k=next((k for k,(a,b) in Z.items() if abs(a-x)<.06 and abs(b-y)<.06),None)
        if k is None: k=f'n{len(Z)}'; Z[k]=(x,y)
        if not o or o[-1]!=k: o.append(k)
    return ' '.join(o)
ps=[f'perimetro||{cl(TOT)}|901957.17']+[f'lote|{k}|{cl(g)}|{s}' for k,(g,s) in sorted(LO.items())]+[f"afectada|{k}|{cl(g)}|{s or ''}" for k,(g,s) in AF.items()]
ex(18,Z,';'.join(ps),rot=-44,t='José Esteban Pichetto',f='mar. 1951',y=1951,pr='Agrim. Valentín A. Marquez',o='Mensura y división de parte de la fracción 2ª en 53 quintas (lotes 201 a 253), con calles y camino',l='Camino de San Andrés de Giles a San Antonio de Areco, junto al arroyo de Giles',sup=901957.17,pd=[],nm='Circ. II '+', '.join(f'Parc. {i}' for i in range(201,254)),tipo='División',obs='Los números de lote son los de parcela. Deja para camino y calles 11,4715 ha. Quedan 235,1563 ha de título sin dividir. El límite sobre el arroyo está tomado del dibujo.')

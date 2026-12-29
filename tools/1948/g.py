from leer import *; import math; P,p=nuevo()
from t1948.a import pxs,ent,pol
from t1948.f import lados
from shapely.geometry import Polygon,box,LineString; from shapely.ops import split
ov='Agrim. Oscar V. Caminos'
p(83,'a 494 490,b 914 498,c 1377 507,e 1425 1131,f 1158 1172,g 1235 1441,h 976 1388,i 841 1359,j 556 1299,w1 505 645,w2 515 772,w3 524 884,w4 533 994,w5 547 1163,x1 925 655,x2 934 781,x3 942 893,x4 950 1001,y4 816 999,y5 828 1168',
'a-b 405.1,b-c 446.8,c-e 603.9,e-f 258.1,f-g 275.8,g-h 251.97,h-i 131.93,i-j 288.7,a-w1 146.283,w1-w2 124.065,w2-w3 117.864,w3-w4 111.661,w4-w5 162.685,w5-j 126.442,b-x1 146.283,x1-x2 124.065,x2-x3 117.864,x3-x4 111.661,x4-h 368.447,y4-y5 162.685,y5-i 180.885,w1-x1 405.1,w2-x2 405.1,w3-x3 405.1,w4-y4 278.043,y4-x4 127.057,w5-y5 278.043','w1-a-b 84 10,b-c-e 95 45,c-e-f 94 43 40,f-g-h 61 56 30,w5-j-i 106 38 50',
'perimetro||a b c e f g h i j w5 w4 w3 w2 w1|667905;lote|1|x4 h i y5 y4|45000;lote|2 (255h)|w5 y5 i j|42500;lote|3 (255g)|w4 y4 y5 w5|45000;lote|4|w3 x3 x4 y4 w4|45000;lote|5|w2 x2 x3 w3|47500;lote|6 (255c)|w1 x1 x2 w2|50000;lote|7 (255b)|a b x1 w1|58952.5;lote|8|b c e f g h x4 x3 x2 x1|333952.5',rot=42.2,col='a-b-c,a-w1-w2-w3-w4-w5-j,b-x1-x2-x3-x4-h,y4-y5-i,w4-y4-x4,h-i-j',wh=(1999,1604),
t='Manuel Rois y García',f='11 nov. 1948',y=1948,pr=ov,o='División en 8 lotes',l='Frente a Cucullú y Games, junto a la viuda de González de Minutti',sup=667905,pd=[1489],nm='Circ. III Parc. 255a a 255h',tipo='División')
p(85,'D 868 557,L 888 557,C2 1152 558,C 1187 558,C1 1187 588,E 1202 821,Q 911 839,M 889 841,F 897 951,G 1210 928,I 1217 1035,H 905 1061,J 913 1167,O 1224 1143,K 1033 1159,A 936 1437,P 1048 1435,B1 1213 1435,B 1247 1435,B2 1246 1404',
'D-L 1.549,L-C2 25.101,C2-C 3,C-C1 3,C1-E 21.569,D-M 26.508,L-Q 26.407,M-Q 1.544,Q-E 27.61,E-G 10,G-I 10,I-O 10,M-F 10.001,F-H 10.001,H-J 10.001,F-G 28.992,H-I 28.829,J-K 10.916,K-O 17.751,J-A 25.497,K-P 26.154,A-P 10,P-B1 15.32,B1-B 3,B-B2 3,B2-O 24.431','E-C-D 93 45,P-A-J 94 51 30,A-B-O 86 04 20,M-E-G 90',
'perimetro||D L C2 C1 E G I O B2 B1 P A J H F M|2370.1;lote|1 (5d)|L C2 C1 E Q|704.495;lote|2 (5e)|M Q E G F|290.73;lote|3 (5f)|F G I H|289.105;lote|4 (5g)|H I O K J|287.48;lote|5 (5h)|K O B2 B1 P|478.545;lote|6 (5i)|J K P A|269.915;existente|Excedente|D L Q M|40.85;ochava|Ochava|C2 C C1|4.49;ochava|Ochava|B1 B B2|4.49',rot=-12,col='D-L-C2-C,M-Q-E,J-K-O,A-P-B1-B,D-M-F-H-J-A,C-C1-E-G-I-O-B2-B',wh=(2000,1699),
t='Mario Dorrego',f='20 nov. 1948',y=1948,pr=ov,o='Subdivisión del lote 2b en 6 lotes',l='Avenida España, entre Belgrano y Mitre',sup=2370.1,pd=[4998],nm='Circ. I Secc. A Mz. 72 Parc. 5d a 5i',tipo='División')
p(86,'A 603 739,A1 607 793,A2 660 740,F 1162 748,B 1344 750,D 656 1476,E 1223 1474,C 1408 1471','A-A2 3,A2-F 28.35,F-B 10,A-A1 3,A1-D 38,D-E 31.75,E-C 10,E-F 40.709,C-B 40.65','A-D-C 94 03 40,D-C-B 85 20 10,C-B-A 95 11 40,B-A-D 85 24 30',
'perimetro||A1 A2 F B C E D|1690.725;lote|1 (1a)|A1 A2 F E D|1280.765;lote|2 (1b)|F B C E|405.475;ochava|Ochava|A A2 A1|4.485',rot=-12,col='A-A2-F-B,D-E-C,A-A1-D',wh=(2000,1704),
t='Loreto Concepción Monsalvo y Bustos',f='29 nov. 1948',y=1948,pr=ov,o='División en 2 lotes',l='Avenida España y Mitre',sup=1690.725,pd=[1628],nm='Circ. I Secc. A Mz. 86 Parc. 1a y 1b',tipo='División')
p(87,'D 886 597,M 1047 595,C 1446 588,L 1051 760,F 1452 752,A 900 1179,E 1064 1180,B1 1430 1185,B 1468 1186,B2 1468 1143','D-M 12,M-C 29.55,C-F 12,L-M 12,L-F 29.662,E-L 31.28,A-D 43,A-E 12,E-B1 27,B1-B 3,B-B2 3,B2-F 29','B-A-D 92 23 50,A-B-C 87 03 20,D-C-B 91 35 40,A-D-C 88 57 10',
'perimetro||D M C F B2 B1 E A|1814.8;lote|1|L F B2 B1 E|937.736;lote|2|M C F L|355.17;lote|3|D M L E A|517.4;ochava|Ochava|B1 B B2|4.494',rot=-12,col='D-M-C,A-E-B1-B,C-F-B2-B,M-L-E',wh=(2000,1746),
t='Máximo, Petrona Visitación y Juan Emiliano Rodríguez y Belén',f='10 nov. 1948',y=1948,pr=ov,o='División de condominio en 3 lotes',l='Belgrano y Leandro N. Alem',sup=1814.8,pd=[3036],nm='Circ. I Secc. C Mz. 206 Parc. 5a, 6 y 7',tipo='División')
p(88,'K 362 380,J 398 380,B 362 888,I 399 888','K-J 8,I-J 118.5,B-K 118.5,B-I 8','K-B-I 90,B-K-J 90','perimetro|Fracción B|K J I B|948',rot=-39,wh=(712,1036),
t='Pedro Dallera',f='24 nov. 1948',y=1948,pr=ov,o='Mensura de la fracción B, salida al camino público',l='Cuartel 6º',sup=948,pd=[2567],nm='Circ. XII Parc. 1519',tipo='Otra')
p(89,'A 308 532,G 552 608,F 814 689,X 1257 829,B 1312 846,Y 1315 900,C 1331 1130,E 808 1134,H 630 1135,D 403 1136','A-G 13.973,G-F 14.927,F-X 25.2,X-B 3,B-Y 3,Y-C 12.4,D-A 33.2,H-G 28.875,E-F 23.992,D-H 12.65,H-E 9.3,E-C 28.65','D-A-G 63 36 10,A-D-H 98 34 40,B-C-E 85 34 10',
'perimetro||A G F X Y C E H D|1237.475;lote|1 (3)|F X Y C E|540.3655;lote|2 (2b)|G F E H|304.47;lote|2a, excedente|A G H D|388.475;ochava|Ochava|X B Y|4.1645',rot=-10,col='A-G-F-X-B,D-H-E-C,B-Y-C',wh=(2000,1751),
t='Paula, Faustino Jobo, Leocadio Valerio, Teodora, Jorge Teodoro, Juan Ángel, Cornelio José, María Magdalena y Ramón Dionisio Acuña y Negri',f='29 nov. 1948',y=1948,pr=ov,o='División en 2 lotes y excedente',l='Avenida Lucas Scully y Chacabuco',sup=1237.475,pd=[1834],nm='Circ. I Secc. A Mz. 5 Parc. 2a, 2b y 3',tipo='División')
# 81: mismo sistema en metros que el plano 2 (camino general vertical)
W=1e4; A=(0,0); PP=(0,591); D=pol(PP,282.9,6.864); r1,r2=-22.594,-22.592; C=pol(D,2995.7,r1); B=pol(A,2833.4,r2); T=Polygon([A,PP,D,C,B])
dc=lambda x:pol(D,x,r1); ab=lambda x:pol(A,x,r2); X3=288.366; PL=[('perimetro','',T,2078428.94)]
def add(l,z,s=None,t='lote'):
    z=z.intersection(T)
    if z.geom_type!='Polygon': z=max(z.geoms,key=lambda q:q.area)
    PL.append((t,l,z,s))
cy=lambda x:591+x*math.tan(math.radians(6.864))
for j,y0 in ((0,291),(1,396)):
    for i,(x0,w) in enumerate(((0,81),(96,81),(192,81.366))):
        m={(0,0):308,(0,1):309,(0,2):310,(1,0):305,(1,1):306,(1,2):307}[(j,i)]; e=(w-40)/2; cx=[0,e,e+20,e+40,w]
        for k in range(4): add(f'Mz. {m}-{k+1}',box(x0+cx[k],y0+65,x0+cx[k+1],y0+90)); add(f'Mz. {m}-{10-k}',box(x0+cx[k],y0,x0+cx[k+1],y0+25))
        for n,a,b,c in ((5,w/2,w,45),(6,w/2,w,25),(11,0,w/2,25),(12,0,w/2,45)): add(f'Mz. {m}-{n}',box(x0+a,y0+c,x0+b,y0+c+20))
y0=501
for m,x0,w,mid in ((302,0,81,1),(303,96,81,1),(304,192,81.366,2)):
    e=(w-40)/2; cx=[0,e,e+20,e+40,w]; tot={302:10,303:11,304:12}[m]; yb=y0+25+20*mid; nb={302:9,303:10,304:10}[m]
    for k in range(4): add(f'Mz. {m}-{nb-k}',box(x0+cx[k],y0,x0+cx[k+1],y0+25))
    der={302:[5],303:[6],304:[6,5]}[m]; izq={302:[10],303:[11],304:[11,12]}[m]
    for q in range(mid): add(f'Mz. {m}-{der[q]}',box(x0+w/2,y0+25+20*q,x0+w,y0+45+20*q)); add(f'Mz. {m}-{izq[q]}',box(x0,y0+25+20*q,x0+w/2,y0+45+20*q))
    zz=box(x0,yb,x0+w,900); cu=[zz.exterior]; L_=[]
    pts=[(x0+c,yb) for c in cx]; up=[pol(q,130,96.864) for q in pts]
    for k in range(4):
        a=pts[k] if k else (x0,yb); u=up[k] if k else (x0,yb+130); b=pts[k+1] if k<3 else (x0+w,yb); v=up[k+1] if k<3 else (x0+w,yb+130)
        z=Polygon([a,b,v,u])
        if m==303 and k==3: add('Mz. 303-5',z.intersection(box(-W,0,W,yb+20))); z=z.intersection(box(-W,yb+20,W,W))
        add(f'Mz. {m}-{k+1}',z)
for n,(a,b,c,d) in {1:(0,88.5,156,276),2:(88.5,184.5,156,276),3:(184.5,X3,156,276),4:(0,88.5,-W,156),5:(88.5,184.5,-W,156),6:(184.5,X3,-W,156)}.items(): add(f'Quinta 1-{n}',box(a,c,b,d))
Q=lambda *q:Polygon(q); s0=8.12; dn=lambda q,d,g=-90.:pol(q,d,g); bas=lambda x:dn(dc(x),378.26)
for i in range(9): a,b=s0+104*i,s0+104*(i+1); add(f'Quinta 1-{7+i}',Q(dc(a),dc(b),bas(b),bas(a)))
g2=-94.004; xw=s0+936+118.625; k0=lambda x,d:pol(dc(x),d,g2)
w16=k0(xw,368.347); add('Quinta 1-16',Q(dc(s0+936),dc(xw),w16,bas(s0+936)))
def tira(x,ns,q):
    a,b=x,x+270.891; ys=[154.386+100*i for i in range(6)]; nx=lambda d:(k0(a,d),pol(k0(a,d),256.75,g2+90))
    add(f'{q}-{ns[0]}',Q(dc(a),dc(b),nx(ys[0])[1],nx(ys[0])[0]))
    for i in range(5): add(f'{q}-{ns[i+1]}',Q(nx(ys[i])[0],nx(ys[i])[1],nx(ys[i+1])[1],nx(ys[i+1])[0]))
    add(f'{q}-{ns[6]}',Q(nx(ys[5])[0],nx(ys[5])[1],nx(1500)[1],nx(1500)[0]))
tira(xw,range(17,24),'Quinta 1'); x24=1407.49; tira(x24,range(24,31),'Quinta 2')
xs=[x24+270.891+t for t in (0,200,400,600,900,1317.317)]
fin=lambda x,d:k0(x,d)
CB=((B[0]-C[0])/708.33,(B[1]-C[1])/708.33); cb=lambda x,d:(dc(x)[0]+CB[0]*d,dc(x)[1]+CB[1]*d)
for i in range(4): add(f'Quinta 2-{31+i}',Q(dc(xs[i]),dc(xs[i+1]),fin(xs[i+1],361),fin(xs[i],361)))
h=361*math.sin(math.radians(71.41)); d5=h/abs(CB[0]*math.sin(math.radians(r1))-CB[1]*math.cos(math.radians(r1)))
add('Quinta 2-35',Q(dc(xs[4]),dc(xs[5]),cb(xs[5],d5),fin(xs[4],361)))
for i,n in enumerate((36,37,38)): add(f'Quinta 2-{n}',Q(fin(xs[i],361),fin(xs[i+1],361),fin(xs[i+1],900),fin(xs[i],900)))
add('Quinta 2-39',Q(fin(xs[3],361),fin(xs[4],361),cb(xs[5],d5),cb(xs[5],720),fin(xs[3],720)))
add('40, reservado por venta',Q(bas(s0),bas(s0+936),w16,k0(xw,900),(X3,-W)),340000)
add('Ruta 193, 70 m',Q(dc(xw+270.891),dc(x24),k0(x24,900),k0(xw+270.891,900)),50561,'afectada')
for a,b in ((81,96),(177,192),(273.366,X3)): add('Calles urbanas',box(a,291,b,900),None,'afectada')
add('Calles urbanas',box(0,276,X3,291),None,'afectada')
for y in (381,486):
    for a,b in ((0,81),(96,177),(192,273.366)): add('Calles urbanas',box(a,y,b,y+15),None,'afectada')
V={}
def vk(q):
    for k,z in V.items():
        if math.dist(z,q)<.4: return k
    V[f'n{len(V)}']=q; return f'n{len(V)-1}'
def ks(z):
    c=[vk(q) for q in list(z.exterior.coords)[:-1]]; return [k for i,k in enumerate(c) if k!=c[i-1]]
PL=[(t,l,ks(z),s) for t,l,z,s in PL]
sd=sorted({tuple(sorted(q)) for t,l,c,s in PL if t!='afectada' for q in zip(c,c[1:]+c[:1])})
AR={l:Polygon([V[k] for k in c]).area for t,l,c,s in PL}; print('81 lotes',sum(1 for x in PL if x[0]=='lote'),{k.split('-')[-1]:round(v) for k,v in AR.items() if k.startswith('Quinta')},'302-4',AR['Mz. 302-4'],1254.7,'303-4,5',AR['Mz. 303-4'],AR['Mz. 303-5'],'304-1',AR['Mz. 304-1'],864.45,'40',AR['40, reservado por venta'],'193',AR['Ruta 193, 70 m'])
p(81,pxs(V),','.join(f'{a}-{b} {math.dist(V[a],V[b]):.3f}' for a,b in sd),'',';'.join(f'{t}|{l}|{" ".join(c)}|{s or ""}' for t,l,c,s in PL),rot=-16,col='',wh=None,
t='Juana Pichetto de Gazzaniga',f='feb. 1949',y=1949,pr=ov,o='División del lote 5 en 9 manzanas, 39 quintas y una fracción reservada, con apertura de calles',l='Entre la Ruta 7 y los caminos vecinales, al sudeste del pueblo',sup=2078428.94,pd=[782],nm='Circ. II Parc. 123c',tipo='División',obs='Divide el lote 5 del plano 94-2-1948. Las ochavas de las manzanas no se dibujan aparte. La Ruta 193 ya estaba donada a Vialidad Nacional.')

import math, numpy as np
from shapely.geometry import Polygon
from shapely.ops import unary_union
from leer import *; P,p=nuevo()
ov='Agrim. Oscar V. Caminos'; mb='Agrim. Mario B. Bouilly'; vn='Administración General de Vialidad Nacional'
p(46,'D 387 461,E 656 641,C 1097 932,B 1102 1237,F 821 1234,A 601 1230','D-E 93.584,E-C 153.116,D-C 246.7,D-A 231.62,E-F 178.82,B-C 88.85,A-F 64.026,F-B 81.674,A-B 145.7','A-D-C 41 06 27,D-C-B 124 26,C-B-A 88 24,D-A-B 106 03 33',
'perimetro||D E C B F A|25254;lote|1 (915b)|D E F A|12627;lote|2 (915a)|E C B F|12627',rot=43.8,col='D-E-C,A-F-B',wh=(2000,1664),
t='Julio, Pablo y Alfredo Gussoni y Scarzo',f='17 sep. 1951',y=1951,pr=ov,o='Mensura y división de condominio en 2 lotes',l='Camino a San Andrés de Giles y camino a Villa Ruiz, frente a la estación Cucullú',sup=25254,pd=[1464],nm='Circ. IX Parc. 915a y Parc. 915b',tipo='División')
p(47,'D 325 800,J 591 794,c 777 789,C 863 787,e 873 868,G 922 1320,B 960 1631,A 342 1650,E 336 1338,F 601 1330','D-J 10,J-c 7.5,c-C 3,D-C 20.5,C-e 3,c-e 4.406,e-G 17.897,G-B 11.953,B-C 32.85,A-B 23.4,A-E 11.948,E-D 20.802,A-D 32.75,E-F 10,F-G 12.344,F-J 20.763','A-D-C 90 32 20,D-C-B 94 31 40,D-A-B 89 27 30,A-B-C 85 28 30',
'perimetro||D J c C e G B A E|718.83;lote|1 (4a)|D J F E|208.05;lote|2 (4b)|J c e G F|233.399;lote|3 (4c)|E F G B A|272.895;afectada|Ochava|c C e|4.486',rot=-12,col='D-J-c-C,C-e-G-B,A-E-D,E-F-G',wh=(1408,2467),
t='Juan Bautista Ferrarotti',f='10 sep. 1951',y=1951,pr=ov,o='Mensura y subdivisión en 3 lotes, con ochava',l='Carlos Pellegrini y Maipú',sup=718.83,pd=[],nm='Circ. I Secc. B Mz. 120 Parc. 4a, Parc. 4b y Parc. 4c',tipo='División')
p(48,'a 382 578,b 548 578,c 727 576,d 717 1394,e 557 1396,f 348 1395','a-b 10.07,b-c 11.48,a-c 21.55,a-f 53.05,b-e 52.95,c-d 52.91,f-e 12.12,e-d 10.2,f-d 22.32','f-a-b 92 25 40,b-c-d 88 23 30,a-f-e 87 17,c-d-e 91 53 50',
'perimetro||a b c d e f|1161.35;lote|A (9)|a b e f|587.73;lote|B (8)|b c d e|573.62',rot=78,col='a-b-c,f-e-d',wh=(1492,2415),
t='Cipriano Antonio Casado y Acuña, o Cipriano Casado',f='27 ago. 1951',y=1951,pr=mb,o='Mensura y división en 2 lotes',l='San Martín, entre Moreno y Sarmiento',sup=1161.35,pd=[2107],nm='Circ. I Secc. A Mz. 42 Parc. 8 y Parc. 9',tipo='División',obs='El plano da 1.161,35 m² medidos contra 1.218,68 m² de título.')
p(50,'E 178 410,V 486 414,T 492 414,S 544 413,R 594 408,L 749 413,K 941 646,P 776 719,M 744 733,B 690 760,A 460 999,Y 206 724,X 179 422,W 486 426,N 680 657,O 712 642',
'E-V 940,V-T 6.16,E-T 946.16,T-S 132.89,S-R 152.58,R-L 447.585,L-K 904.32,K-P 525.64,P-M 100,M-B 188.67,B-A 961.5,A-Y 1122.57,E-Y 936.03,X-W 940,M-N 300,N-O 100,O-P 300,E-X 34.93,V-W 34.93',
'Y-E-V 83 50,E-T-S 178 53,T-S-R 185 09,S-R-L 174 51,R-L-K 132 04,L-K-P 73 34,M-B-A 203 10,B-A-Y 86 31,A-Y-E 141 58,N-M-P 105 40,O-P-M 74 20',
'perimetro||E V T S R L K P M B A Y X|2412605.0616;lote|648a|X W V T S R L K P O N M B A Y|2351075.75;lote|648b|M N O P|28885.5;lote|Excedente|E V W X|32643.8116',rot=0,col='E-V-T,K-P-M-B,E-X-Y',wh=(2000,1114),
t='Héctor Pedro Collazo',f='17 sep. 1951',y=1951,pr='Agrim. Osvaldo Luis Daniel Fraboschi',o='Mensura y subdivisión del campo',l='Próximo a la estación Solís, sobre el camino a Azcuénaga y el ferrocarril Mitre',sup=2412605.0616,pd=[394],nm='Circ. VII Parc. 648a y Parc. 648b',tipo='División',obs='Aparece un excedente de 3,2643 ha contra el ferrocarril. El plano le da 37,417 m de ancho, que no cierra con esa superficie: se dibujó con los 34,93 m que sí cierran.')
p(51,'a 197 1042,b 630 1075,c 630 1254,d 632 1437,e 570 1432,f 562 1888,g 240 1862,h 200 1818,i 200 1407,j 197 1221,k 200 1858','a-b 22.15,a-j 9.2,b-c 9.2,j-c 22.15,j-i 9.25,c-d 9.25,i-d 22.15,i-e 19.2,e-d 2.95,e-f 23.45,g-f 16.51,k-f 18.55,g-k 2.04,h-k 2.04,g-h 3,i-h 21.51,a-k 42,b-d 18.45','j-a-b 85 02 10,a-b-c 94 57 50,i-e-f 93 23 30,e-f-g 86 46 20,a-k-f 94 48',
'perimetro||a b c d e f g k h i j|849.53;lote|A (12b)|a b c j|203.02;lote|B (12a)|j c d e i|204.12;lote|C (11)|i e f g h|440.32;afectada|Ochava|g k h|2.07',rot=-12,col='a-j-i-h-k,b-c-d,i-e-d,k-g-f',wh=(1512,2464),
t='Antonio Donato Stopiello',f='10 sep. 1951',y=1951,pr='Ing. Miguel P. Moreno',o='Mensura y división en 3 lotes, con ochava',l='9 de Julio y General Mitre',sup=849.53,pd=[],nm='Circ. I Secc. A Mz. 67 Parc. 11, Parc. 12a y Parc. 12b',tipo='División',obs='El plano da 849,53 m² medidos contra 1.016,01 m² de título.')
# 49: x sobre la calle Juan Pérez Ovide, origen en la esquina de la manzana M con Rivadavia
V=lambda g:np.array([math.cos(math.radians(g)),math.sin(math.radians(g))]); A=lambda x,y=0.:np.array([float(x),float(y)])
u=V(-83-58/60); al=8+52/60; r=V(al); w=V(al-90)
Z={}; L=[]; T={}
def k(q):
    for n,z in Z.items():
        if np.hypot(*(z-q))<.12: return n
    n=f'v{len(Z)}'; Z[n]=np.array(q,float); return n
def a(mz,cat,lt,pts,sup,rem=None,rs=None):
    ks=[k(q) for q in pts]; L.append(f'afectada|Ruta 7, mz. {mz} lote {lt} ({cat}, {lt})|{" ".join(ks)}|{sup}'); T.setdefault(mz,[]).append(ks)
    if rem: kr=[k(q) for q in rem]; L.append(f'lote|Remanente, mz. {mz} lote {lt} ({cat}, {lt})|{" ".join(kr)}|{rs}'); T[mz].append(kr)
# M
o=A(0); p7=A(-12.422,-14.737); b7=A(-12.422,-22.835); l8=A(-22.422,-23.892); m8=A(-22.422,-33.947); l9=A(-32.422,-35.004); m9=A(-32.422,-45.029)
s1=(u*21.4-l8)/24.808; s2=(u*31.4-l9)/35.92; x8=l8+s1*1.785; x9=l9+s2*1.575
a('M','186',6,[x8,b7,p7],33.3123,[A(-22.422),A(-12.422),p7,x8,l8],200.3227)
a('M','186',7,[b7,u*21.4,u*1.062,p7],200.7634,[A(-12.422),o,u*1.062,p7],98.9156)
a('M','186',8,[x8,b7,u*21.4,u*31.4,m8,A(-22.422,-25.642)],251.8133,[l8,x8,A(-22.422,-25.642)],1.5517)
a('M','186',9,[x9,m8,u*31.4,u*41.4,m9,A(-32.422,-36.544)],363.2774,[l9,x9,A(-32.422,-36.544)],1.2076)
# L
o=A(22.12); d=lambda x,y=0:o+A(x,-y)
a('L','187',1,[o,d(2.484),d(18.72,10.18),d(18.72,16.845),o+u*18.72],232.6972,[d(2.484),d(18.72),d(18.72,10.18)],82.6412)
a('L','187',2,[d(18.72,10.18),d(28.72,16.45),d(28.72,25.843),d(18.72,16.845)],80.29,[d(18.72),d(28.72),d(28.72,16.45),d(18.72,10.18)],133.15)
a('L','187',3,[d(28.72,16.45),d(38.72,22.72),d(38.72,34.841),d(28.72,35.898),d(28.72,25.843)],157.845,[d(28.72),d(38.72),d(38.72,22.72),d(28.72,16.45)],195.85)
a('L','187',4,[d(38.72,22.72),d(48.72,28.99),d(48.72,33.784),d(38.72,34.841)],84.575,[d(38.72),d(48.72),d(48.72,28.99),d(38.72,22.72)],258.55)
a('L','187',17,[o+u*18.72,d(18.72,16.845),d(28.72,25.843),o+u*28.72],213.44)
# K
o=A(113.93); E=o+A(81.4); b=[d(28,22.382),d(38,21.809),d(48,21.236),d(58,20.663),d(68,20.09),E+u*18.446]
W=[o+u*25.2,o+u*35.2,o+u*49.42]; S=[W[2]+r*t for t in (16.69,26.69,36.69,46.69,56.69,66.69,81.05)]; n=np.array([-u[1],u[0]]); q=W[1]+n*15.971
dg=(d(18,13.384)-d(28,22.382))/13.453; y2=d(28,22.382)+dg*2.62
print('K cierre',E+u*36.893-S[6],q+(S[0]-q)*0-S[0]-(-13.413*w))
a('K','188',2,[d(28,20.322),b[0],y2],2,[d(18),d(28),d(28,20.322),y2,d(18,13.384)],176.83)
a('K','188',5,[d(48,17.206),d(58,15.643),b[3],b[2]],45.25,[d(48),d(58),d(58,15.643),d(48,17.206)],164.245)
a('K','188',6,[d(58,15.643),d(68,14.08),b[4],b[3]],55.15,[d(58),d(68),d(68,14.08),d(58,15.643)],148.615)
a('K','188',7,[d(68,14.08),E+u*11.863,b[5],b[4]],95,[d(68),E,E+u*11.863,d(68,14.08)],182.4672)
for lt,i,s in ((8,4,278.7319),(9,3,194.265),(10,2,204.355),(11,1,214.445),(12,0,224.535)): a('K','188',lt,[b[i],b[i+1],S[i+2],S[i+1]],s)
a('K','188',13,[q,b[0],S[1],S[0]],181.815); a('K','188',14,[W[1],q,S[0],W[2]],225.4852); a('K','188',15,[W[0],b[0],q,W[1]],207.295)
kse=S[6]
# J
o=A(210.42); E=o+A(82.99); xs=[15.4,25.52,35.64,45.76,55.88]; hs=[7.232,5.72,4.18,2.639,1.098]; fs=[32.262,30.72,29.18,27.639,26.098]
t=[d(x)+w*h for x,h in zip(xs,hs)]; f=[d(x)+w*h for x,h in zip(xs,fs)]; c2=d(66); f2=c2+w*24.557; v=d(63); u8=d(15.4)+w*16.072
a('J','189',1,[o+u*9.74,t[0],u8,o+u*17.78],134.6248,[o,d(15.4),t[0],o+u*9.74],133.702)
a('J','189',2,[c2,E,E+u*21.97,f2],378.4952)
a('J','189',3,[t[4],v,c2,f2,f[4]],249.41,[d(55.88),v,t[4]],3.865)
for lt,i,s in ((4,3,18.685),(5,2,34.095),(6,1,49.505),(7,0,64.915)):
    x=[t[i],t[i+1],f[i+1],f[i]]; x+= [u8] if i==0 else []; a('J','189',lt,x,250,[d(xs[i]),d(xs[i+1]),t[i+1],t[i]],s)
a('J','189',8,[o+u*17.78,u8,f[0],o+u*34.78],275.23)
jsw=o+u*34.78
# I y H
o=A(308.5)
a('I','190',1,[o,d(19.26),d(19.26)+w*16.528,o+u*19.62],354.17); a('I','190',2,[d(19.26),d(39.37),d(39.37)+w*13.508,d(19.26)+w*16.528],301.36)
isw=o+u*19.62
c=A(377.3,15.007); up=V(92+14.5/60)
a('H','185a',6,[c-A(2.98),c,c+up*.46],.68,[c-A(26.244),c-A(2.98),c+up*.46,c+up*39.26,c+A(-26.244,36.37)],965.32)
# sur de la ruta
ne=kse+u*30.037; hN=ne+u*8.405; nw=ne-r*53.76
a('N','191','unico',[nw,ne,hN],225.65)
o=jsw+u*30.037; X=[0,20,35,50,60,70]; tp=[o+r*x for x in X]; z=o+r*82.71; B=o+u*10.76; yb=B[1]
bs=[B]+[q0+w*h for q0,h in zip(tp[1:],[13.95,16.363,18.776,20.318,21.86])]+[z+u*23.69]; md=[q0+w*15 for q0 in tp]; zm=z+u*15.02; e2=bs[1]+A(6.329)
a('O','192',1,[tp[0],tp[1],bs[1],bs[0]],250.7)
a('O','192',2,[tp[1],tp[2],md[2],e2,bs[1]],221.394,[e2,md[2],bs[2]],5.9535)
a('O','192',3,[tp[2],tp[3],md[3],md[2]],225,[md[2],md[3],bs[3],bs[2]],38.5425)
a('O','192',4,[tp[3],tp[4],md[4],md[3]],150,[md[3],md[4],bs[4],bs[3]],45.47)
a('O','192',5,[tp[4],tp[5],md[5],md[4]],150,[md[4],md[5],bs[5],bs[4]],60.89)
a('O','192',6,[tp[5],z,zm,md[5]],185.1,[md[5],zm,bs[6],bs[5]],89.9)
o=z+r*15.05; tp=[o+r*10*i for i in range(6)]; z=o+r*61.78; sd=V(180+al+83.375); md=[q0+w*15 for q0 in tp]; md[0]=o+u*15.02; zm=z+sd*15.1
bs=[o+u*25.787]+[q0+w*h for q0,h in zip(tp[1:],[27.522,29.082,30.642,32.202,33.762])]+[z+sd*35.2]
sf=[155.5,150,150,150,150]; rm=[132.34,133.02,148.62,164.22,179.82]
for i in range(5): a('P','193',i+1,[tp[i],tp[i+1],md[i+1],md[i]],sf[i],[md[i],md[i+1],bs[i+1],bs[i]],rm[i])
a('P','193',6,[tp[5],z,zm,md[5]],163.65,[md[5],zm,bs[6],bs[5]],162.78)
pe=[]
for mz,ks in T.items():
    g=unary_union([Polygon([Z[i] for i in q]).buffer(.02,join_style=2) for q in ks]); g=g if g.geom_type=='Polygon' else max(g.geoms,key=lambda h:h.area)
    out=[]
    for q in list(g.exterior.coords)[:-1]:
        n=min(Z,key=lambda i:np.hypot(*(Z[i]-q)))
        if np.hypot(*(Z[n]-q))<.5 and n not in out: out.append(n)
    pe.append(f'perimetro|Manzana {mz}|{" ".join(out)}|')
po=';'.join(pe+L)
p(49,','.join(f'{i} {x:.3f} {-y:.3f}' for i,(x,y) in Z.items()),'','',po,wh=None,rot=-12,
t='Balbina María Pérez y Peláez de Echandi',f='30 mar. 1951',y=1951,pr=vn,o='Superficie a desmembrar de las manzanas H a P para la Ruta 7',l='Ruta 7, tramo Luján a San Andrés de Giles, entre San Martín y Chacabuco',sup=8567.3547,pd=[565],nm='Circ. I Secc. B Mz. 185a, Mz. 186, Mz. 187, Mz. 188, Mz. 189, Mz. 190, Mz. 191, Mz. 192 y Mz. 193',tipo='Afectación vial',obs='Destina a la ruta 8.567,35 m² de 42 lotes y de la manzana N, sobre la base de un loteo de J. C. Delorenzo. La fecha está anotada al margen, con una rectificación posterior de la superficie afectada.')
P[49]['exact']={i:(float(x),float(y)) for i,(x,y) in Z.items()}

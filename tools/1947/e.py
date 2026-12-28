from leer import *; import math; P,p=nuevo()
GO='Ing. Civil Julio César Juanilla Gogna'; ES='Ing. Civil Enrique Espina'; UZ='Saturnino J. Unzué'
def pxs(Z): return ','.join(f'{k} {x:.3f} {-y:.3f}' for k,(x,y) in Z.items())
def ro(L): return ';'.join(f'lote|{a}|{b}|{s}' for a,b,s in L)
p(45,'A 140 365,a1 172 383,a2 140 411,b 437 522,c 596 602,d 849 734,e 827 961,g 733 921,h 723 1017,i 708 1216,j 686 1508,k 439 1482,k1 190 1456,S 148 1453,S2 147 1410,m 147 1218,n 145 1021,o 142 792,q 440 790,r 442 1020,r2 597 1020,v 465 1217',
'A-a1 3,A-a2 3,a1-b 19.48,b-c 12,c-d 19.42,d-e 15.55,g-e 6.9,g-h 6.62,h-i 13.2,i-j 19.63,j-k 16.65,k-k1 16.83,k1-S 3,S-S2 3,S2-m 12.5,m-n 13.15,n-o 15,o-a2 25.85,o-q 20,q-b 18.58,q-r 15,r-r2 10.67,c-r2 28.1,r2-h 8.59,m-v 21.67,v-i 16.38,v-k 17.81,n-r 20',
'a2-A-a1 62 49,c-d-e 110 42,d-e-g 72 36,m-S-k 96 22,i-j-k 88 54',
'perimetro||a1 b c d e g h i j k k1 S2 m n o a2|2609.9;lote|1a|a1 b q o a2|470.29;lote|1b|b c r2 r q|329.06;lote|1c|c d e g h r2|353.85;lote|1d (1g)|o q r n|300;lote|1e (1f)|n r r2 h i v m|508.31;lote|1f (1e)|m v k k1 S2|339.98;lote|1g (1d)|v i j k|308.41;ochava|Ochava|A a1 a2|4.01;ochava|Ochava|S k1 S2|4.47',
rot=-7,col='A-a1-b-c-d,A-a2-o-n-m-S2-S,S-k1-k-j,h-i-j,n-r-r2-h,m-v-i,b-q-r',wh=(1151,2000),
t='Andrés Iglesias',f='agosto 1947',y=1947,pr=GO,o='División en 7 lotes',l='Prolongación de la avenida Lucas Scully, Sarmiento y calle sin nombre',sup=2618.38,pd=[2766],nm='Circ. I Secc. C Mz. 199 Parc. 1a a 1g',tipo='División')
# 46
V={}; a=math.radians(10+22/60+40/3600); dn=(-math.sin(a),-math.cos(a)); so=(math.cos(a),-math.sin(a))
T=[0,313.25,617.54,874.85]+[874.85+254.16*i for i in range(1,11)]; T+=[T[-1]+304.99,T[-1]+609.98]
for i,x in enumerate(T): V[f't{i}']=(x,0)
D={2:305.68,3:352,4:397.8,5:443.61,6:489.41,7:535.21,8:581.01,9:626.8,10:672.61,11:718.4,12:764.2,13:810,14:864.96,15:919.91}
for i,d in D.items(): V[f'b{i}']=(T[i]+dn[0]*d,dn[1]*d)
g=a-math.radians(3+46/60+40/3600); w=(math.cos(g),-math.sin(g))
V['b1']=(V['b2'][0]-300*w[0],V['b2'][1]-300*w[1]); V['b0']=(V['b2'][0]-624.75*w[0],V['b2'][1]-624.75*w[1])
V['m']=(T[15]+dn[0]*469.91,dn[1]*469.91); V['N']=(4320.1,0); r=math.radians(15.55); V['q']=(4320.1-524.98*math.sin(r),-524.98*math.cos(r)); V['M']=(4320.1-710.2*math.sin(r),-710.2*math.cos(r))
V['S']=(V['b15'][0]+275*so[0],V['b15'][1]+275*so[1])
V['Na']=(4328.7,8); V['Oa']=(-10.4,8); V['Ma']=(4328.7-719.64*math.sin(r),8-719.64*math.cos(r))
k=math.dist(V['M'],V['S']); u=((V['S'][0]-V['M'][0])/k,(V['S'][1]-V['M'][1])/k); V['Sa']=(V['Ma'][0]+320.7*u[0],V['Ma'][1]+320.7*u[1])
V['ba']=(V['Sa'][0]-3649.25*so[0],V['Sa'][1]-3649.25*so[1]); V['za']=(V['ba'][0]-633.8*w[0],V['ba'][1]-633.8*w[1])
print('46: M-S',k,'m-q',math.dist(V['m'],V['q']),'t0-b0',math.dist(V['t0'],V['b0']),'b1',math.dist(V['t1'],V['b1']),'za-Oa',math.dist(V['za'],V['Oa']),'z',math.dist(V['za'],V['b0']))
su=[79955.67,86332.98,83196.52,93725,105176.25,116627.5,128077.5,139527.5,150976.25,162426.25,173876.25,185325,196775,251244,267730.5]
le_='abcdefghijkmnpr'
L=[(f'{i+1} (2048{le_[i]})',f't{i} t{i+1} b{i+1} b{i}',su[i]) for i in range(15)]+[('16 (2048s)','t15 N q m',131068.56),('17 (2048t)','m q M S b15',109415.64)]
ds=','.join([f't{i}-t{i+1} {T[i+1]-T[i]:.2f}' for i in range(15)]+[f't{i}-b{i} {d}' for i,d in D.items()]+[f'b{i}-b{i+1} {253 if i==2 else 300 if i in(13,14) else 250}' for i in range(2,15)])+',t15-N 293.77,N-q 524.98,q-M 185.22,M-S 270.2,m-q 241.66,b15-S 275,b0-b1 324.75,b1-b2 300,t0-b0 237.15,Oa-Na 4339.09,Na-Ma 719.64,Ma-Sa 320.7,Sa-ba 3649.25,ba-za 633.8,Oa-za 295.8'
p(46,pxs(V),ds,'','perimetro||Oa Na Ma Sa ba za|2723822.84;'+ro(L)+';existente|Camino al nordeste, hasta el eje|Oa Na N '+' '.join(f't{i}' for i in range(15,-1,-1))+'|;existente|Camino al sudeste, límite con Mercedes|N Na Ma Sa S M q|;existente|Camino de 50 m a Mercedes|S Sa ba za b0 b1 b2 '+' '.join(f'b{i}' for i in range(3,16))+'|;existente|Camino al noroeste|Oa t0 b0 za|',
rot=-43.4,wh=None,t=UZ,f='25 sep. 1947',y=1947,pr=ES,o='División de parte de San Jacinto en 17 lotes',l='Estación km 125 del Ferrocarril Compañía General, contra el límite con Mercedes',sup=2723822.84,pd=[1775],nm='Circ. XVI Parc. 2048a a 2048t',tipo='División',obs='Los caminos existentes suman 262.376,47 m², medidos hasta los ejes.')
p(47,'A 316 1315,B 960 1320,C 912 778,D 264 773,E 302 1113,F 939 1054','D-C 412.2,A-B 409.8,A-D 345.6,B-C 344.6,B-F 170,A-E 128.7,E-F 409.46','C-D-A 83 45 50,D-C-B 95 51 10,D-A-B 96 08,A-B-C 84 15',
'perimetro|252a|A B C D|141059.68;contexto|Título I (252)|D C F E|;contexto|Título II (253)|A B F E|',rot=51,col='A-E-D,B-F-C',wh=(1178,2000),
t='Domingo Marino y Vicente Pascual Marino',f='3 sep. 1947',y=1947,pr=CA,o='Mensura y unificación de 2 fracciones',l='Rural, cruzado por un arroyo',sup=141059.68,nm='Circ. III Parc. 252a (antes 252 y 253)',tipo='Otra')
p(48,'A 172 1094,D 172 779,C 840 780,B 840 1097,b 840 1055,c 794 1097,E 487 779,F 486 1096','A-D 20,D-C 42.45,D-E 20,E-C 22.45,A-F 20,F-c 19.45,c-B 3,B-b 3,b-C 17,F-E 20','D-A-F 90,A-D-C 90,D-C-B 90',
'perimetro||A F c b C E D|844.5;lote|1 (6)|F c b C E|444.5;lote|2 (7)|A F E D|400;ochava|Ochava|c B b|4.5',rot=-3,col='A-F-c-B,B-b-C,D-E-C',wh=(1169,2000),
t='Enrique Narciso Borrajo',f='12 sep. 1947',y=1947,pr=CA,o='División en 2 lotes',l='Pueblo de Azcuénaga',sup=849,pd=[2549],nm='Circ. XII Secc. A Mz. 9 Parc. 6 y 7',tipo='División')
p(49,'O 299 740,N 1257 590,R 1258 957,S 303 1811,a0 306 749,a1 423 732,a2 540 713,a3 654 697,a4 876 663,a5 994 645,a6 1091 631,a7 1178 617,a8 1255 602,c0 308 1084,c1 423 1084,c2 540 1085,c3 652 1085,d4 877 800,d5 994 800,d6 1092 799,d7 1178 798,d8 1255 797,e4 877 916,e8 1255 914,f8 1255 957,f4 876 1296,f3 652 1499,f0 313 1808',
'a0-a1 302.74,a1-a2 303.88,a2-a3 303.88,a3-a4 582.44,a4-a5 303.88,a5-a6 253.23,a6-a7 227.91,a7-a8 202.59,c0-c1 294.27,c1-c2 300,c2-c3 300,a0-c0 854.96,a1-c1 903.18,a2-c2 951.59,a3-c3 1000,d4-d5 300,d5-d6 250,d6-d7 225,d7-d8 200,a4-d4 342.65,a5-d5 391.06,a6-d6 431.41,a7-d7 467.72,a8-d8 500,d4-e4 300,d8-e8 300,e4-e8 975,e8-f8 113.3,e4-f4 995.3,f8-f4 1314.75,f4-f3 775.36,f3-f0 1192.29,c3-f3 1065.32,c0-f0 1865.24,O-N 2500.8,N-R 932.54,R-S 3310,O-S 2754.73,R-f8 10.9,S-f0 16.7',
'c1-a1-a2 99 10,c0-a0-a1 98 51 30,a0-c0-c1 90 18 30,d8-a8-a7 80 50,e8-f8-f4 132 08,c0-f0-f3 48 10 30,d4-d5-a5 90,d8-e8-e4 90',
'perimetro||O N R f8 f4 f3 f0 S|4548119.42;lote|1 (2043a)|a0 a1 c1 c0|260759.85;lote|2 (2043b)|a1 a2 c2 c1|278215.5;lote|3 (2043c)|a2 a3 c3 c2|292738.5;lote|4 (2043d)|a3 a4 d4 e4 f4 f3 c3|1064690.68;lote|5 (2043e)|a4 a5 d5 d4|110056.5;lote|6 (2044a)|a5 a6 d6 d5|102808.15;lote|7 (2044b)|a6 a7 d7 d6|101152.18;lote|8 (2044c)|a7 a8 d8 d7|96772;lote|9 (2044d)|d4 d5 d6 d7 d8 e8 e4|292500;lote|10 (2044e)|e4 e8 f8 f4|540442.5;lote|11 (2043f)|c0 c1 c2 c3 f3 f0|1304917.46;existente|Camino de 50 m al norte, hasta el eje|O N a8 a7 a6 a5 a4 a3 a2 a1 a0|;existente|Camino al oeste, hasta el eje|O a0 c0 f0 S|;existente|Camino al este, hasta el eje|N R f8 e8 d8 a8|',
rot=-43,col='a0-a1-a2-a3-a4-a5-a6-a7-a8,a0-c0-f0,c0-c1-c2-c3,a3-c3-f3,a4-d4-e4-f4,d4-d5-d6-d7-d8,a8-d8-e8-f8,R-f8-f4-f3-f0-S',wh=(1559,2000),
t=UZ,f='septiembre 1947',y=1947,pr=ES,o='Subdivisión de los lotes 4 y 5 de parte de San Jacinto en 11 lotes',l='Espora, sobre el Ferrocarril Compañía General',sup=4548119.42,pd=[1771],nm='Circ. XVI Parc. 2043a a 2043f y 2044a a 2044e',tipo='División',obs='Los caminos existentes suman 103.065,50 m², medidos hasta los ejes.')
p(50,'A 283 780,b 1098 768,a1 283 784,a2 752 778,B 769 777,C 940 776,b2 1097 772,e 1100 1029,D 945 1030,E 949 1294,c1 1278 1026,c 1281 1025,a3 1280 1286,a 1283 1297,F 286 1174,H1 287 1190,H 291 1645,G1 794 1638,G 797 1638,f1 793 1298,f 797 1304',
'A-b 2077.8,A-a1 8,a1-a2 1197.9,a1-F 991.4,F-a2 1565.3,a2-B 47.38,F-H1 39.2,H1-H 1155.3,H-G1 1291.2,G1-G 7.8,G1-f1 841.4,f1-E 404.2,E-D 671.1,D-C 670.85,B-C 432.52,H1-B 1627.2,C-b2 400,b2-e 670.5,b-b2 8,D-e 400,e-c1 450.7,c1-c 8.2,c1-a3 670.4,E-a3 846.6,c-a 679.1,a-f 1251.1,f-G 832.7',
'F-a1-a2 90 46 40,a1-a2-F 39 17 20,H1-H-G1 89 09,f1-G1-H 90 49 40,E-f1-G1 269 10,D-E-a3 89 54,E-a3-c1 90 26 40,D-c1-a3 89 36 20,D-C-b2 90,B-C-D 90',
'perimetro||A b b2 e c1 c a f G G1 H H1 F a1|4228689.41;lote|1 (2059a)|a1 a2 F|593737.98;lote|2 (2075a)|B C D E f1 G1 H H1|2710075.79;lote|3 (2059b)|C b2 e D|268270;lote|4 (2059c)|D e c1 a3 E|569226.4;afectada|Cedido al Ferrocarril Compañía General|a2 B H1 F|47835;existente|Camino al norte, hasta el eje|A b b2 C B a2 a1|;existente|Camino al sur, hasta el eje|f1 E a3 a f|;existente|Camino al este, hasta el eje|c1 c a a3|;existente|Camino, hasta el eje|f1 f G G1|',
rot=-43,col='a1-a2-B-C-b2,a1-F-H1-H,D-e-c1-c,E-f1,H-G1-G,C-D-E',wh=(1586,2000),
t=UZ,f='septiembre 1947',y=1947,pr=ES,o='División de parte de San Jacinto en 4 lotes',l='Al sudoeste de Espora, cruzado por el Ferrocarril Compañía General',sup=4228689.41,pd=[1769],nm='Circ. XVI Parc. 2059a, 2059b, 2059c y 2075a',tipo='División',obs='El plano da 39.544,24 m² de caminos existentes.')
# 51
X=[683.9,778.9,873.9,968.9,1063.9]
V={'K':(0,0),'k1':(483.9,0),'k2':(673.9,0),'k3':(673.9,90),'L':(262.4,290),'l1':(483.9,290),'a':(604.6,668.5),'b':(647.4,715.9),'c':(794,706.7),'d':(704.7,779.4),'e':(860.6,652.4),'f':(683.9,663.84),'g':(968.9,564.12),'h':(1063.9,486.69),'e0':(-10.9,0),'e1':(698.7,784.9)}
for i,x in enumerate(X): V[f'm{i}']=(x,90); V[f'n{i}']=(x,290)
for i,(x,y) in enumerate(((1083.9,470.38),(1213.9,364.43),(1343.9,258.47),(1473.9,152.51))): V[f'o{i}']=(x,90); V[f'p{i}']=(x,190); V[f's{i}']=(x,y)
V['r0']=(1083.9,290); V['r1']=(1213.9,290); del V['p3']
V.update(u=(1473.9,20),v=(1636.5,20),w=(1661,0),x=(1473.9,0),R1=(1697.6,-30),R2=(1473.9,-30),R3=(1473.9,-60),R4=(673.9,-60),R5=(673.9,-30),R6=(-27.2,-30))
L=[('1 (2045a)','b d c',4928.36),('2 (2045b)','L a f n0 l1',94535.4),('3 (2045c)','f e g n3 n2 n1 n0',99470.57),('4 (2045d)','g h n4 n3',22365.83),('5 (2045e)','s0 s1 r1 r0',16563.92),('6 (2045f)','s1 s2 p2 p1 r1',15789.71),('7 (2045p)','s2 s3 o3 o2 p2',15014.85),('8 (2045t)','s3 v u o3',10773.06),('9 (2045s)','p1 p2 o2 o1',13000),('10 (2045r)','p0 p1 o1 o0',13000),('11 (2045n)','r0 r1 p1 p0',13000),('12 (2045m)','n3 n4 m4 m3',19000),('13 (2045k)','n2 n3 m3 m2',19000),('14 (2045j)','n1 n2 m2 m1',19000),('15 (2045i)','n0 n1 m1 m0',19000),('16 (2045h)','k1 l1 n0 m0 k3 k2',57105.8),('17 (2045g)','K L l1 k1',102294.6)]
p(51,pxs(V),'K-k1 483.9,k1-k2 190,k2-k3 90,K-L 391.07,L-a 510.33,a-b 63.94,b-d 85.6,b-c 146.98,c-d 115.17,c-e 85.9,a-f 79.64,f-e 177.01,e-g 139.73,g-h 122.54,s0-s1 167.68,s1-s2 167.68,s2-s3 167.68,s3-v 209.62,v-w 31.66,u-v 162.6,x-w 187.13,e0-e1 1058.05,R4-R3 800,f-n0 373.84,g-n3 274.12,h-n4 196.69,L-l1 221.57,l1-n0 200,k1-l1 290,s0-r0 180.38,s1-r1 74.43,s2-p2 68.47,s3-o3 62.51,o3-u 70','',
'perimetro|El Triángulo|e0 e1 d c e g h s0 s1 s2 s3 v w x u o3 o2 o1 o0 m4 m3 m2 m1 m0 k3 k2 k1 K|584070.41;'+ro(L)+';existente|Camino de 50 m a Carmen de Areco|a b c e f|;afectada|Calle nueva de 20 m|m4 o0 p0 r0 s0 h n4|;afectada|Calle nueva de 20 m junto a la vía|x w v u|;existente|Camino al oeste, hasta el eje|e0 e1 d b a L K|;existente|Estación Espora y vías del Ferrocarril Compañía General|K k1 k2 k3 m0 m1 m2 m3 m4 o0 o1 o2 o3 u x w R1 R2 R3 R4 R5 R6|146763',
rot=-4,wh=None,t=UZ,f='septiembre 1947',y=1947,pr=ES,o='Subdivisión de parte de San Jacinto ("El Triángulo") en 17 lotes',l='Junto a la estación Espora',sup=584070.41,pd=[1775],nm='Circ. XVI Parc. 2045a a 2045t',tipo='División',obs='Los caminos existentes y nuevos suman 30.228,31 m². La estación y las vías (146.763 m²) se dibujaron aparte.')
# 52
V={}; t=[0,454.5,470.5,852,1233.5,1615,1985,2355,2725,3114.75,3463.6,3796.4,4046.4,4385.5]
de=[670.5,670.11,670.1,669.76,669.43,669.09,669.27,669.45,669.63]; bx=[0,450.8,466.8,852,1233.5,1615,1985,2355,2725]
for i,x in enumerate(t): V[f't{i}']=(x,0)
for i,(x,d) in enumerate(zip(bx,de)): V[f'b{i}']=(x,-d)
V.update(j=(3114.5,-597.74),h=(3039.4,-597.9),i=(3039,-669.7),b10=(3463.6,-597.6),b11=(3796.4,-597.4),c11=(3796.4,-582.4),c12=(4046.4,-582.26),m=(4046.4,-250),n=(4373.7,-250),q=(4357.9,-582.3),A=(0,8),N=(4400.7,8),M=(4373.5,-597.4))
S=[303429.92,256799.16,255450.49,255322.69,247596.6,247663.2,247729.8]; nn='abcdefg'
E_=[(0,1),(2,3),(3,4),(4,5),(5,6),(6,7),(7,8)]
L=[(f'{k+1} (2060{nn[k]})',f't{i} t{j_} b{j_} b{i}',S[k]) for k,(i,j_) in enumerate(E_)]+[('8 (2060h)','t8 t9 j h i b8',255588.93),('9 (2061a)','t9 t10 b10 j',208834.5),('10 (2061b)','t10 t11 c11 b11 b10',198728),('11 (2061c)','t11 t12 m c12 c11',145582),('12 (2061d)','t12 t13 n m',83273.2),('13 (2061e)','m n q c12',106128.8)]
ds=','.join(f't{i}-t{i+1} {t[i+1]-t[i]:.2f}' for i in range(13))+','+','.join(f't{i}-b{i} {d}' for i,d in enumerate(de))+',b0-b1 450.8,b2-b3 385.2,b3-b4 381.5,b4-b5 381.5,b5-b6 370,b6-b7 370,b7-b8 370,b8-i 313.9,i-h 72,h-j 75.1,t9-j 597.74,t10-b10 597.6,j-b10 350,t11-c11 582.4,c12-m 332.26,t12-m 250,m-n 327.29,c12-q 311.54,c11-c12 250,t13-n 250.02,n-q 332.63,N-M 606.7,j-M 1258.9,A-N 4400.66'
p(52,pxs(V),ds,'','perimetro||A N M b11 b10 j h i b8 b7 b6 b5 b4 b3 b2 b1 b0|2875502.27;'+ro(L)+';existente|Camino al norte, hasta el eje|A N t13 t12 t11 t10 t9 t8 t7 t6 t5 t4 t3 t2 t1 t0|;existente|Camino de 16 m|t1 t2 b2 b1|;existente|Camino al sur, de 15 m|c11 c12 q M b11|;existente|Camino al este, hasta el eje|t13 N M q n|',
rot=-43.4,wh=None,t=UZ,f='septiembre 1947',y=1947,pr=ES,o='Subdivisión de parte de San Jacinto en 13 lotes',l='Al sur de Espora, sobre el camino a Tuyutí',sup=2875502.27,pd=[1748,1775],nm='Circ. XVI Parc. 2060a a 2060h y 2061a a 2061e',tipo='División',obs='Los caminos existentes suman 63.374,98 m².')
# 53
V={}; Y=[-333.18,-633.18,-933.18,-1233.18,-1533.18,-1733.18]; W=[875.35,878.52,881.69,884.87,888.04,890.15]; R=[732.05,728.92,725.8,722.67,719.54,717.45]
V['l']=(-872.06,-2.07); V['m']=(0,0); V['r']=(735.34,1.75)
for i in range(6): V[f'l{i}']=(-W[i],Y[i]); V[f'm{i}']=(0,Y[i]); V[f'r{i}']=(R[i],Y[i])
y0=Y[5]; V['z']=(-225,Y[4]); V['c3']=(-225,y0)
XX=[-890.15,-625,-425,-225,0,175,350,525,712.3]; DD=[748.04,707.41,676.9,646.25,611.77,584.95,558.14,531.32,502.78]
for i,(x,d) in enumerate(zip(XX,DD)): V[f'd{i}']=(x,y0-d)
for i in (1,2,5,6,7): V[f'c{i}']=(XX[i],y0)
V.update(f0=(-890.15,y0-200),f1=(-625,y0-200),g0=(-890.15,y0-400),g1=(-625,y0-400))
yt=y0-9.2; H=[-905.15,-1105.15,-1305.15,-1505.15]; HD=[741.14,771.79,802.45,833.1]
for i in range(4): V[f'h{i}']=(H[i],yt-400); V[f'i{i}']=(H[i],yt-HD[i])
V.update(j0=(-905.15,yt),j2=(-1305.15,yt),j4=(-1737.3,yt-.9),q0=(-905.15,yt-200),q2=(-1305.15,yt-200),h4=(-1738.32,yt-400),i4=(-1739.5,yt-869),X=(-1749.8,y0),X2=(-1752,y0-905.45),x1=(-890.15,y0-748.04-25.29),x2=(-905.15,yt-741.14-25.29),re=(739.44,1.75),rd=(721.55,y0),ra=(725.15,y0),rf=(720,y0-527),xl=(-625,y0-732.7))
for i in range(5): V[f'e{i}']=(R[i]+4.1,Y[i])
sp=[('1 (527a)','l m m0 l0',290149.1),('2 (527b)','m r r0 m0',245122),('3 (527c)','l0 m0 m1 l1',263080.5),('4 (527d)','m0 r0 r1 m1',219145.5),('5 (527e)','l1 m1 m2 l2',264031.5),('6 (527f)','m1 r1 r2 m2',218208),('7 (527g)','l2 m2 m3 l3',264984),('8 (527h)','m2 r2 r3 m3',217270.5),('9 (527i)','l3 m3 m4 z l4',265936.5),('10 (527j)','m3 r3 r4 m4',216331.5),('11 (527k)','l4 z c3 c2 c1 l5',132819),('12 (527m)','m4 r4 r5 c7 c6 c5 m5',143700),
('13 (531a)','j4 j2 q2 h2 h3 h4',173070),('14 (531b)','j2 j0 q0 q2',80000),('15 (531c)','l5 c1 f1 f0',53030),('16 (531e)','q2 q0 h0 h1 h2',80000),('17 (531f)','f0 f1 g1 g0',53030),('18 (531g)','h4 h3 i3 i4',105424.9),('19 (531h)','h3 h2 i2 i3',83555),('20 (531i)','h2 h1 i1 i2',77424),('21 (531j)','h1 h0 i0 i1',71293),('22 (531k)','g0 g1 d1 d0',86895),('23 (531d)','c1 c2 d2 d1 g1 f1',138444),('24 (532a)','c2 c3 d3 d2',132315),('25 (532b)','z m4 m5 d4 d3 c3',186527.25),('26 (533a)','m5 c5 d5 d4',104713),('27 (533b)','c5 c6 d6 d5',100020.4),('28 (533c)','c6 c7 d7 d6',95327.75),('29 (533d)','c7 r5 d8 d7',98120)]
ds='l-m 872.06,m-r 735.34,l-l0 331.11,r-r0 334.96,'+','.join(f'l{i}-m{i} {W[i]},m{i}-r{i} {R[i]}' for i in range(5))+',m5-r5 717.45,'+','.join(f'l{i}-l{i+1} {200.01 if i==4 else 300.02}' for i in range(5))+',j4-j2 432.15,j2-j0 400,h4-h3 233.17,j4-h4 400,h4-i4 469,i4-i3 237.1,i3-i2 202.335,i2-i1 202.335,i1-i0 202.335,d0-d1 268.25,d1-d2 202.335,d2-d3 202.335,d3-d4 227.53,d4-d5 177.04,d5-d6 177.04,d6-d7 177.04,d7-d8 189.48,r5-d8 502.78,X-X2 905.45,xl-X2 1140.25,xl-rf 1360.55,'+','.join(f'{a} {b}' for a,b in (('c1-d1',707.41),('c2-d2',676.9),('z-d3',846.25),('m5-d4',611.77),('c5-d5',584.95),('c6-d6',558.14),('c7-d7',531.32),('l5-c1',265.15)))
print('53: X-X2',math.dist(V['X'],V['X2']),'X2-xl',math.dist(V['X2'],V['xl']),'xl-rf',math.dist(V['xl'],V['rf']))
p(53,pxs(V),ds,'','perimetro||l m r re e0 e1 e2 e3 e4 rd ra rf xl x1 x2 X2 X l5 l4 l3 l2 l1 l0|4563401.64;'+ro(sp)+';afectada|Ensanche de 4,10 m del camino al este|r re e0 e1 e2 e3 e4 rd r5 r4 r3 r2 r1 r0|7113.66;afectada|Calle nueva de 15 m|l5 f0 g0 d0 x1 x2 i0 h0 q0 j0|;existente|Camino al norte, hasta el eje|X l5 j0 j2 j4|;existente|Camino al oeste, hasta el eje|X j4 h4 i4 X2|;existente|Camino de 50 m a Carmen de Areco, hasta el eje|X2 i4 i3 i2 i1 i0 x2|;existente|Camino de 50 m a Carmen de Areco, hasta el eje|x1 d0 d1 d2 d3 d4 d5 d6 d7 d8 rf xl|;existente|Camino al este, con su ensanche|r5 rd ra rf d8|',
rot=-43.4,wh=None,t=UZ,f='octubre 1947',y=1947,pr=ES,o='Subdivisión de parte de San Jacinto en 29 lotes',l='Al norte de Espora, sobre el camino de Carmen de Areco a Mercedes',sup=4563401.64,pd=[1775,1771,1758],nm='Circ. V Parc. 527a a 527m, 531a a 531k, 532a, 532b y 533a a 533d',tipo='División')
p(55,'D 367 501,H 981 500,C 1332 499,A 377 1276,G 993 1286,B 1345 1291,E 373 975,F 990 986','D-H 550.68,H-C 319.77,E-D 430.3,A-E 271.6,F-H 431.83,G-F 271.62,B-C 704.3,E-F 551.99,A-G 552.84,G-B 319.76','A-D-H 88 53 15,D-H-F 91 17,H-C-B 91 17,D-A-G 91 16,A-G-F 88 33 45,G-B-C 88 33 45,D-E-F 91 16',
'perimetro||A G B C H D E|612620;lote|1 (1261b)|G B C H F|225000;lote|2 (1261c)|A G F E|150000;lote|3 (1261a)|E F H D|237620',rot=-58,col='A-E-D,G-F-H,D-H-C,A-G-B',wh=(2000,1751),
t='Ángel Piazzo',f='4 oct. 1947',y=1947,pr=CA,o='División en 3 lotes',l='Rural, entre dos caminos públicos',sup=612620,pd=[1391],nm='Circ. XI Parc. 1261a, 1261b y 1261c',tipo='División')

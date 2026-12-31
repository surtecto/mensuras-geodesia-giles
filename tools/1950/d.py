from leer import *; P,p=nuevo(); import math
import numpy as np
ov='Agrim. Oscar V. Caminos'; hf='Ing. Héctor J. Franco'
def ex(n,Z,polys,**f):
    """Z en metros, y hacia arriba"""
    p(n,','.join(f'{k} {x:.3f} {-y:.3f}' for k,(x,y) in Z.items()),'','',polys,wh=None,**f); P[n]['exact']={k:(float(x),float(y)) for k,(x,y) in Z.items()}
b=[146.137,292.274,389.699,487.124,600.462]
Z={'D':(0,0),'A':(421.5,0),'B':(1272.5,0),'E':(1287.5,0),'L':(1287.5,807.65),'K':(0,807.65),'I':(421.5,600.462),'H':(1272.5,600.462),'P':(1287.5,600.462)}
for i,k in enumerate(('JG','MF','NQ','OC')): Z[k[0]]=(421.5,600.462-b[i]); Z[k[1]]=(1272.5,600.462-b[i])
ex(32,Z,'perimetro||D A B E P L K|1039850.525;lote|1 (906b)|I H G J|124362.939;lote|2 (906c)|J G F M|124362.939;lote|3 (906d)|M F Q N|82908.6265;lote|4 (906e)|N Q C O|82908.6265;lote|5 (906f)|O C B A|96449.969;lote|6 (906a)|D A O N M J I H P L K|519850.525;afectada|Camino público|H P E B|9006.93',rot=30,
t='Humberto Cirilo González y Biancotti',f='6 jun. 1950',y=1950,pr=ov,o='División del lote 2 en 6 lotes, con camino público',l='Entre Juana Biancotti de González, Úrsula Gallo de Rostagno, Paulina Porta de Gallo y José Garaventa',sup=1039850.525,pd=[808],nm='Circ. X Parc. 906a a 906f',tipo='División')
p(33,'NW 236 735,n1 256 738,w1 236 752,T1 461 760,T2 613 776,n2 748 788,NE 765 791,e1 765 806,x2 765 1042,e2 765 1292,SE 765 1308,s2 748 1306,S2 613 1293,S1 461 1280,s1 256 1263,SW 236 1261,w2 236 1243,W1 236 919,I1 461 919,W2 236 1096,I2 461 1096,J1 461 1026,J2 613 1026,K 613 1042',
'NW-w1 3,NW-n1 3,n1-T1 33.22,T1-T2 24.21,T2-n2 21.22,n2-NE 3,NE-e1 3,e1-x2 37.55,x2-e2 39.5,e2-SE 3,SE-s2 3,s2-S2 21.6,S2-S1 24.18,S1-s1 33.17,s1-SW 3,SW-w2 3,w1-W1 26.82,W1-W2 27.94,W2-w2 23.59,W1-I1 36.05,W2-I2 36.05,T1-I1 26.31,I1-I2 27.94,I2-S1 29.53,T1-J1 42.97,J1-S1 40.81,T2-J2 40.62,J2-S2 42.78,T2-K 43.02,K-S2 40.38,J1-J2 24.1,K-x2 24.31',
'n1-NW-w1 84 26,n2-NE-e1 95 51,e2-SE-s2 85 03,s1-SW-w2 94 40,n1-T1-I1 95 34,NW-W1-I1 90',
'perimetro||NW n1 T1 T2 n2 NE e1 x2 e2 SE s2 S2 S1 s1 SW w2 W2 W1 w1|7067.97;lote|A (1)|n1 T1 I1 W1 w1|1007.15;lote|B (2)|T1 T2 J2 J1|1007.15;lote|C (3)|T2 n2 e1 x2 K|1007.15;lote|D (4)|K x2 e2 s2 S2|1007.15;lote|E (5)|J1 J2 S2 S1|1007.15;lote|F (6)|W2 I2 S1 s1 w2|1007.15;lote|G (7)|W1 I1 I2 W2|1007.15;afectada|Ochava noroeste|NW n1 w1|4.48;afectada|Ochava noreste|n2 NE e1|4.48;afectada|Ochava sudeste|e2 SE s2|4.48;afectada|Ochava sudoeste|s1 SW w2|4.48',
rot=-8,col='NW-n1-T1-T2-n2-NE,NE-e1-x2-e2-SE,SE-s2-S2-S1-s1-SW,SW-w2-W2-W1-w1-NW,T1-I1-J1-I2-S1,T2-J2-K-S2',wh=(1308,2000),
t='Domingo Antico',f='26 may. 1950',y=1950,pr=hf,o='Mensura y división de una manzana en 7 lotes, con ochavas',l='Manzana entre Pellegrini, Ituzaingó, Manuel Quintana y San Lorenzo',sup=7067.97,pd=[],nm='Circ. I Secc. C Mz. 237 Parc. 1, Parc. 2, Parc. 3, Parc. 4, Parc. 5, Parc. 6 y Parc. 7',tipo='División',obs='El plano da 7.067,97 m² medidos contra 7.500 m² de título.')
# 34: armado con el cierre (frente D-C, colectora de 20 m)
def pol(r,g): g=math.radians(g); return np.array([r*math.cos(g),r*math.sin(g)])
G=np.zeros(2); A=np.array([1178.5,0.]); B=A+pol(561.88,180+44+16/60+20/3600); F=pol(227.73,-(88+20.5/60)); E_=pol(259.56,-(88+20.5/60))
best=None
for g in np.arange(-70,-40,.002):
    D_=E_+pol(22.24,g); d=np.hypot(*(B-D_)); ca=(624.81**2+d*d-608.01**2)/(2*624.81*d)
    if abs(ca)>1: continue
    th=math.degrees(math.atan2(*(B-D_)[::-1]))-math.degrees(math.acos(ca)); C_=D_+pol(624.81,th); u=pol(1,th); n=np.array([-u[1],u[0]]); w=(B-C_)/608.01
    M_=C_+w*20.52; K=M_-u*210.39; H=K-u*215; L=H-u*196.34; e=np.hypot(*(L-F))-48.53
    if best is None or abs(e)<best[0]: best=(abs(e),D_,C_,M_,K,H,L,u,n,(M_-C_)@n,th)
e,D_,C_,M_,K,H,L,u,n,anc,th=best; print('34 cierre',round(e,2),'colectora',round(anc,2))
uv=lambda a,b:H+u*b+n*a   # a: hacia adentro (H-I), b: hacia K
Z=dict(G=G,A=A,B=B,C=C_,M=M_,K=K,H=H,L=L,F=F,E=E_,D=D_,I=uv(309.52,0),J=uv(309.52,215))
Z['A1']=A+np.array([64.,0]); r=(B-A)/561.88; no=np.array([-r[1],r[0]]); no=no if no@(A-G)>0 else -no
for i,(s,o) in enumerate([(0,43),(50,37),(100,32),(140,20),(170,12),(220,22),(260,33),(300,44),(350,45),(400,41),(450,40),(500,43),(530,30),(561.88,15)]): Z[f'a{i}']=A+r*s+no*o
r=(M_-B)/587.49; no=np.array([-r[1],r[0]]); no=no if no@(A-G)>0 else -no
for i,(s,o) in enumerate([(50,30),(100,43),(150,60),(200,73),(250,58),(300,40),(350,27),(400,20),(450,25),(500,39),(550,41)]): Z[f'b{i}']=B+r*s+no*o
Z['M1']=M_+u*40.2; Z['C1']=C_+u*40
for k,(a,b_) in dict(p1=(116.5,0),p2=(116.5,100),p3=(57.5,100),p4=(0,42.5),q1=(216.5,0),q2=(216.5,100),q3=(216.5,107.5),q4=(309.52,107.5),q5=(216.5,115),q6=(216.5,215),r1=(116.5,115),r2=(116.5,215),r3=(57.5,115),r4=(0,172.5)).items(): Z[k]=uv(a,b_)
ar='A1 '+' '.join(f'a{i}' for i in range(14))+' '+' '.join(f'b{i}' for i in range(11))
ex(34,Z,f'perimetro||G A {ar} M1 C1 C D E F|566635.5;lote|1 (659a)|G A {ar} M1 M K r2 q6 J q4 I q1 p1 H L F|486086.5;lote|2 (659c)|q1 I q4 q3 q2|10000;lote|3 (659f)|q3 q4 J q6 q5|10000;lote|4 (659g)|r1 q5 q6 r2|10000;lote|5 (659h)|r4 r3 r1 r2 K|10000;lote|6 (659e)|H p1 p2 p3 p4|10000;lote|7 (659d)|p1 q1 q2 p2|10000;afectada|Calle colectora|F L H p4 r4 K M M1 C1 C D E|;afectada|Calle interna y plazoleta|p4 p3 p2 q2 q3 q5 r1 r3 r4|',rot=28,
t="Mateo Ildefonso O'Donnell y Kelly",f='28 abr. 1950',y=1950,pr=hf,o='Mensura y división del lote A en 7 lotes, con calles',l='Cuartel 6º, entre la Ruta 8 y el arroyo de Giles',sup=566635.5,pd=[1267],nm='Circ. VII Parc. 659a, 659c, 659d, 659e, 659f, 659g y 659h',tipo='División',obs='El límite sobre el arroyo se armó con las distancias que da el plano desde la línea medida.')
p(35,'A 0 0,B 427.46 0,E 0 74.5,H 405.41 74.5,D 387.32 74.5,C 410.92 55.88','A-B 427.46,A-E 74.5,E-D 387.32,D-H 18.09,D-C 30.06,C-B 58.28,H-C 19.42','E-A-B 90,A-E-D 90,A-B-C 73 31,E-D-C 141 43,D-C-B 144 46,D-H-C 106 29',
'perimetro|Superficie afectada al camino|A B C H D E|31024;afectada|Lote 42|A B C D E|30856;afectada|Lote 47|D C H|168',rot=83,col='A-E,E-D-H,B-C-H',wh=None,
t='Lorenzo García Mateos',f='jun. 1950',y=1950,pr='Emilio Pagani (Dirección de Vialidad)',o='Afectación por el camino San Antonio de Areco a San Andrés de Giles, alto nivel',l='Junto al ferrocarril Urquiza',sup=31024,pd=[1640],nm='Circ. II Parc. 118f y 118k',tipo='Afectación vial',obs='Tiene sello de plano anulado. Los dos remanentes, de unas 10 ha cada uno, solo figuran en el croquis.')
p(36,'A 552 515,K 700 518,B 810 520,C 855 1108,D 1488 1117,E 1510 1375,F 566 1367,H 562 980,G 560 888,I 653 977,J 715 909','A-K 6.15,K-B 4.35,C-B 23.55,C-D 25.6,E-D 10.4,F-E 38,F-H 15.45,H-G 3.85,G-A 14.85,H-I 3.8,I-J 3.406,J-K 15.75',
'G-A-K 87 26 30,A-K-J 92 26 30,K-B-C 95 31 10,B-C-D 265 09 55,C-D-E 95 28 40,D-E-F 84 59 25,E-F-H 90 48 40,A-H-I 87 17 50,H-I-J 134 58,I-J-K 137 15 30',
'perimetro||A K B C D E F H G|655.65;lote|1a (4c)|A K J I H G|110.1958;lote|1b (4d)|K B C D E F H I J|545.4542',rot=-8,col='A-K-B,F-H-G-A',wh=(2000,1610),
t='Jorge Gallo',f='14 jun. 1950',y=1950,pr=ov,o='División del lote 1 en 2 lotes',l='Saavedra a 25,65 m de Felipe S. Espil',sup=655.65,pd=[4534],nm='Circ. I Secc. A Mz. 32 Parc. 4c y Parc. 4d',tipo='División')
p(37,'D 630 694,E 836 697,C 1039 699,B 1062 1171,F 858 1174,A 652 1178','D-E 10,E-C 10,A-F 10,F-B 10.1,A-D 23.55,F-E 23.291,B-C 23','A-D-E 86 29 40,E-C-B 93 49 10,D-A-F 91 55 10,F-B-C 87 46',
'perimetro||D E C B F A|466.04;lote|3b (2a)|A F E D|232.21;lote|3a (2b)|F B C E|233.83',rot=-6,col='D-E-C,A-F-B',wh=(1283,1999),
t='Pascual Rumbula',f='12 jul. 1950',y=1950,pr=ov,o='División del lote 3 en 2 lotes',l='Carlos Pellegrini a 20,40 m de Felipe S. Espil',sup=466.04,pd=[2637],nm='Circ. I Secc. B Mz. 120 Parc. 2a y Parc. 2b',tipo='División')
p(38,'D 340 767,G 373 767,C 998 772,E 360 975,H 392 975,F 1011 975,A 382 1177,I 411 1177,B 1028 1177','D-G 1.539,G-C 29.361,E-D 9.7,H-G 9.7,F-C 9.5,E-H 1.54,H-F 29.147,A-E 9.7,I-H 9.7,B-F 9.5,A-I 1.539,I-B 28.862','E-D-G 83 25,G-C-F 95 12,F-B-I 85 27 30,E-A-I 95 55 30',
'perimetro||D G C F B I A E|585.66;lote|A (6)|H F B I|276.9732;lote|B (5)|H F C G|279.03;lote|Excedente del lote A|E H I A|14.7385;lote|Excedente del lote B|D G H E|14.9183',rot=-4,col='D-G-C,D-E-A,G-H-I,C-F-B,A-I-B,E-H-F',wh=(1250,2000),
t='Luis Cirilo Brando',f='27 jun. 1950',y=1950,pr=ov,o='División en 2 lotes, con excedentes',l='9 de Julio a 22,30 m de Avellaneda',sup=585.66,pd=[4773],nm='Circ. I Secc. A Mz. 79 Parc. 5 y Parc. 6',tipo='División')
p(39,'V 356 779,a 430 779,b 583 779,c 660 1803,d 440 1804,e 363 855','V-a 3,a-b 5.95,b-c 40.85,c-d 9.15,d-e 38,V-e 3,a-e 4.06','a-V-e 85 18,a-b-c 95,c-d-e 93 38,b-c-d 86 04',
'perimetro||V a b c d e|369.3;lote|1|a b c d e|364.82;afectada|Ochava|V a e|4.48',rot=-8,col='V-a-b,V-e-d',wh=(1289,2000),
t='Antonio López Méndez',f='28 jul. 1950',y=1950,pr=hf,o='Mensura del lote 1 de la manzana A',l='Esquina de Rivadavia y Rawson, frente al hospital',sup=369.3,pd=[3770],nm='Circ. I Secc. B Mz. 155 Parc. 1',tipo='Otra',obs='El título da 520,90 m².')
p(40,"1 202 1085,B' 202 772,4 206 164,5 585 560,6 565 582,8' 783 813,8 795 814,9 1022 1048,10 1017 1052,11 1050 1083,D 640 665,A 765 793,B 687 792,C 602 700","1-B' 248.75,B'-4 486.74,4-5 436.45,5-6 25.9,6-8' 258.79,8'-8 5.78,8-9 257.36,9-10 4,10-11 36.26,1-11 667.55,6-D 116.44,D-A 142.35,C-D 41.44,C-B 98.96,B-A 60","B'-1-11 90 35 30,B'-4-5 43 57 30,4-5-6 90 07 40,8-9-10 90,1-11-10 46 17 30,C-D-A 90,B-C-D 90,C-B-A 136 19,B-A-D 43 41",
"perimetro|Lote A (2117)|1 B' 4 5 6 D A 8' 8 9 10 11|245791.63;lote|Remanente|1 B' 4 5 6 D C B A 8' 8 9 10 11|240791.63;lote|Donación para la Escuela 15 (2117a)|D A B C|5000",rot=47,col="6-D-A-8',1-B'-4",wh=(2000,1209),
t='María Isabel Leal Bouza de Leal García',f='jun. 1950',y=1950,pr='Agrim. Ricardo Juan Ciapparelli',o='Mensura y desmembración de una fracción donada para la Escuela 15',l='Estación Franklin',sup=245791.63,pd=[916],nm='Circ. XVI Parc. 2117 y 2117a',tipo='División',obs='El lote A es el del plano 94-11-1949.')
p(41,'D 487 706,C 1013 703,E 502 872,F 1026 869,H 516 1034,G 1036 1029,I 521 1089,J 1042 1086','D-C 41.4,E-F 41.277,H-G 41.154,I-J 41.113,D-E 13,E-H 13,H-I 4.31,C-F 12.99,F-G 12.99,G-J 4.33','E-D-C 85 10 40,D-C-F 94 16 45,E-H-G 94 49 20,H-G-F 85 43 15',
'perimetro||D C F G J I H E|1246.525;lote|1 (6b)|D C F E|535.4989;lote|2 (6a)|E F G H|533.9056;lote|3 (5a), para anexar al lote esquina|H G J I|177.1205',rot=-5,col='D-E-H-I,C-F-G-J',wh=(1226,2000),
t='Nicolás Maggio',f='ago. 1950',y=1950,pr=ov,o='División en 3 lotes',l='Lavalle a 24,50 m de Urquiza',sup=1246.525,pd=[2657],nm='Circ. I Secc. B Mz. 136 Parc. 5a, Parc. 6a y Parc. 6b',tipo='División')
p(42,'D 530 682,G 1092 680,C 1657 673,F 1672 936,H 1109 944,E 547 951,A 547 966,I 1109 958,B 1672 951','D-G 854.18,G-C 861.234,D-E 408.98,E-A 22.07,G-H 406.536,H-I 22.07,C-F 403.92,F-B 22.08,E-H 854.08,H-F 857.42,A-I 854.08,I-B 857.236','G-D-E 87 50 20,G-C-F 91 38,D-A-I 92,I-B-F 88 31 40',
'perimetro||D G C F B I A E|733880;lote|A (1629a)|E H G D|348059.7356;lote|B (1630a)|H F C G|348059.7356;lote|Excedente del lote A|A I H E|18815.6522;lote|Excedente del lote B|I B F H|18944.8766',rot=-40,col='D-G-C,D-E-A,G-H-I,C-F-B,E-H-F,A-I-B',wh=(2000,1577),
t='José Manuel Cebrelli y Antonio Cebrelli',f='2 ago. 1950',y=1950,pr=ov,o='División de condominio en 2 lotes, con excedentes',l='Al este del camino general de Giles a Zárate, cerca de la estación Azcuénaga',sup=733880,pd=[353,355,863],nm='Circ. XII Parc. 1629a y 1630a',tipo='División',obs='El excedente está ocupado en parte por una servidumbre de tránsito de 8 m.')
p(43,'D 334 742,E 1331 736,H 1661 734,I 1806 731,C 1822 730,B 1826 1069,J 1808 1069,G 1663 1069,F 1335 1070,A 331 1077','D-E 607.5,E-H 200,H-I 89.011,I-C 9.689,B-C 206.6,J-I 206.55,G-H 206.095,F-E 205.081,A-D 202,A-F 607.75,F-G 200,G-J 89.012,J-B 9.688','A-D-E 90 42 30,D-A-F 89 35,H-I-J 89 22 30,G-J-I 90 20',
'perimetro||D E H I C B J G F A|185153.985;lote|1 (1663a)|G J I H|18364.345;lote|2 (1663b)|F G H E|41115.5;lote|3 (1663c)|A F E D|123672.735;lote|Excedente|J B C I|2001.405',rot=132,col='D-E-H-I-C,A-F-G-J-B',wh=(2000,1577),
t='Emma Constanza, Nelly Hebe, María Angélica y Juan César Ayerra y Pasarotti y Ángela Pasarotti de Ayerra',f='25 jul. 1950',y=1950,pr=ov,o='División en 3 lotes, con excedente',l='Sobre el camino de Carlos Keen a Ruiz, atravesado por la cañada La Cruz',sup=185153.985,pd=[757],nm='Circ. XIII Parc. 1663a, 1663b y 1663c',tipo='División')
# 44: loteo; I en el origen, I-G sobre el eje x
g=68+36/60+35/3600; dF=pol(1,180-g); q=pol(1,180-g+90); G=np.array([502.85,0.]); pt=lambda t,w:G+dF*t+q*w
w0=[0,120,180,240,300,370]; alt=[80,40.858,60.429]
J=pt(564.55,0)+(pt(564.55-39.142,120)-pt(564.55,0))/126.222*491.30
I=np.zeros(2); sl=(J-I)/np.hypot(*(J-I)); B_=G-dF*(580.66-564.55); Hh=B_-np.array([508.226,0]); C_=Hh-np.array([896.174,0]); F=pt(564.55,0); A_=pt(564.55+1244.14,0)
def cor(t):  # corte de la perpendicular a GF a distancia t con la línea J-I
    a=pt(t,0); m=np.array([q,-sl]).T; s=np.linalg.solve(m,I-a); return a+q*s[0]
D_=C_+pol(966.2,106+9/60+14/3600); E_=A_+pol(1119.4,-(g+71+47/60)) 
print('44 cierre D-E',np.hypot(*(D_-E_)).round(1),'(156.55) F-G',np.hypot(*(F-G)).round(2),'A',(A_-B_).round(1),np.hypot(*(A_-B_)).round(1),'(1824.8)')
Z=dict(A=A_,F=F,J=J,I=I,H=Hh,C=C_,D=D_,E=E_,B=B_,G=G); sf=lambda w:564.55-39.142*w/120
for i,w in enumerate((120,180,240,300,370)): Z[f's{i}']=pt(sf(w),w); Z[f't{i}']=pt(364.55,w)
Z.update(e1=pt(484.55,0),e2=pt(424.55,0),e3=pt(364.55,0),k1=pt(484.55,120),k2=pt(424.55,120),l8=cor(364.55),L0=pt(349.55,0),L12=cor(349.55))
for i,t in enumerate((289.55,229.55,169.55,109.55)): Z[f'f{i+1}']=pt(t,0)
P0=pt(229.55,127.941); Z.update(P0=P0,g1=pt(289.55,127.941),h0=np.array([300,P0[1]-64.439]))
for i in range(5): w=127.941+61.527*i; Z[f'u{i}']=pt(349.55,w)
for i in range(1,5): x=300-60*i; Z[f'v{i}']=np.array([x,P0[1]-15.519*i]); Z[f'x{i}']=np.array([x,0.])
R=Z['v4']; m=np.array([q,-sl]).T; Z['r']=R+q*np.linalg.solve(m,I-R)[0]
Z['x0']=np.array([300,0.]); Z['x6']=np.array([360,0.]); sc=lambda t:(lambda a:a+q*((360-a[0])/q[0]))(pt(t,0)); Z['y1']=sc(169.55); Z['y2']=sc(109.55)
pl=['perimetro||A F e1 e2 e3 L0 f1 f2 f3 f4 G B H C D E|1737938.66','lote|Remanente (1429a)|A F s0 s1 s2 s3 s4 J I H C D E|1544839.91',
'lote|Mz. I, 1 (1258)|F e1 k1 s0|7251.48','lote|Mz. I, 2 (1257)|e1 e2 k2 k1|7200','lote|Mz. I, 3 (1256)|e2 e3 t0 k2|7200']
for i,(a,s) in enumerate((('4 (1249)',9064.35),('5 (1246)',7890.09),('6 (1243)',6715.83),('7 (1240)',6350.99))): pl.append(f'lote|Mz. I, {a}|s{i} s{i+1} t{i+1} t{i}|{s}')
pl+=['lote|Mz. I, 8 (1237)|s4 J l8 t4|','lote|Mz. II, 1 (1255)|L0 f1 g1 u0|7676.46','lote|Mz. II, 2 (1254)|f1 f2 P0 g1|7676.46','lote|Mz. II, 3 (1253)|f2 f3 y1 h0 P0|8381.52','lote|Mz. II, 4 (1252)|f3 f4 y2 y1|5925.3','lote|Mz. II, 5 (1251)|f4 G x6 y2|10489.95','lote|Mz. II, 6 (1250)|h0 y1 x6 x0|6863.28']
for i,(a,s) in enumerate((('7 (1247)',9558.99),('8 (1244)',8627.85),('9 (1241)',7696.71),('10 (1238)',6765.57))): pl.append(f"lote|Mz. II, {a}|{'P0' if i==0 else 'v%d'%i} v{i+1} x{i+1} x{i}|{s}")
pl+=['lote|Mz. II, 11 (1235)|v4 r I x4|','lote|Mz. II, 12 (1236)|u4 L12 r v4|']
for i,(a,s) in enumerate((('16 (1248)',7154.57),('15 (1245)',6697.24),('14 (1242)',6239.91),('13 (1239)',5782.55))): pl.append(f"lote|Mz. II, {a}|u{i} u{i+1} v{i+1} {'P0' if i==0 else 'v%d'%i}|{s}")
pl+=['afectada|Calle proyectada entre manzanas|e3 L0 u0 u1 u2 u3 u4 L12 l8 t4 t3 t2 t1 t0|7010.29','afectada|Calle proyectada al sur|I x4 x3 x2 x1 x0 x6 G B H|7586.82']
ex(44,Z,';'.join(pl),rot=26,
t='Brígida Shanahan y Brennan de Menica',f='13 jun. 1950',y=1950,pr='Agrim. Leónidas Schwarzberg',o='Mensura y subdivisión en 24 lotes, con calles y remanente',l='Camino vecinal de San Andrés de Giles a Espora',sup=1737938.66,pd=[1079],nm='Circ. XI Parc. 1429a, '+', '.join(str(k) for k in range(1235,1259)),tipo='División',obs='La medida da 8,80 ha menos que el título.')
p(45,'D 370 827,d1 409 826,g 567 827,h 694 826,i 820 826,c1 921 826,C 945 826,c2 947 848,k 961 1054,l 968 1179,B 977 1306,m 601 1294,a1 440 1289,A 400 1288,n 591 1166,o 583 1042,q 708 1046,r 834 1049',
'D-d1 3.137,d1-g 12.463,g-h 10,h-i 10,i-c1 7,c1-C 3,C-c2 3,c1-c2 4.388,c2-k 15.05,k-l 10,l-B 10,m-B 30,A-a1 3.146,a1-m 12.704,A-D 36.55,a1-d1 36.653,m-n 10,n-o 10,o-g 17.081,q-h 17.403,r-i 17.436,o-q 10,q-r 10,r-k 10.049,n-l 30.023','D-d1-a1 93 55,d1-g-o 94 14 10,i-C-k 94 06,l-B-m 84 02 20,D-A-B 95 46 40',
'perimetro||D d1 g h i c1 C c2 k l B m a1 A|1698.965;lote|1 (2d)|i c1 c2 k r|174.036;lote|2 (2e)|o q r k l n|298.7;lote|3 (2f)|n l B m|298.45;lote|4 (2a)|d1 g o n m a1|462.05;lote|5 (2b)|g h q o|171.715;lote|6 (2c)|h i r q|174.955;lote|Excedente|D d1 a1 A|114.57;afectada|Ochava|c1 C c2|4.489',
rot=-7,col='D-d1-g-h-i-c1-C,C-c2-k-l-B,A-a1-m-B,g-o-n-m,o-q-r-k',wh=(1265,2000),
t='José Gastaldi',f='9 ago. 1950',y=1950,pr=ov,o='Subdivisión del lote B1 en 6 lotes, con excedente',l='Esquina de Hidalgo y Maipú',sup=1698.965,pd=[2905],nm='Circ. I Secc. A Mz. 21 Parc. 2a, Parc. 2b, Parc. 2c, Parc. 2d, Parc. 2e y Parc. 2f',tipo='División')
p(46,'D 269 771,C 921 773,F 937 995,B2 956 1213,B 958 1275,B1 897 1276,A 301 1269,E 286 1031','D-C 30.25,E-D 12.35,A-E 10.9,E-F 30.31,F-C 10.08,B2-F 10.25,B-B2 3,B1-B 3,A-B1 27.6,B1-B2 4.054','E-D-C 85 38,D-C-F 95 12 50,E-A-B1 94 27 50,B1-B-B2 84 41 20',
'perimetro||D C F B2 B B1 A E|706.0475;lote|A1 (6b)|A B1 B2 F E|362.567;lote|A2 (6a)|E F C D|338.9975;afectada|Ochava|B1 B B2|4.483',rot=-7,col='D-E-A,C-F-B2-B,A-B1-B',wh=(1279,2000),
t='Salvador Benvenutto, Roberto Oscar y Blanca Nilda Benvenutto y Batagliesse',f='20 ago. 1950',y=1950,pr=ov,o='Subdivisión del lote A en 2 lotes',l='Esquina de Belgrano y 9 de Julio',sup=706.0475,pd=[],nm='Circ. I Secc. A Mz. 53 Parc. 6a y Parc. 6b',tipo='División',obs='La medida da 107,13 m² menos que el título.')
p(47,'A 558 720,A1 606 720,E 849 722,B 1008 723,A2 554 767,F 844 862,G 823 1139,H 984 1144,C 975 1327,D 500 1319','A-A1 3,A-A2 3,A1-A2 4.426,A1-E 15.85,E-B 10.05,F-E 9.2,G-F 17.81,G-H 10.05,H-B 27,C-H 11.85,D-C 30.3,D-A2 35.85','A1-A-A2 95 04 15,A1-E-F 88 12 20,E-B-H 87,F-G-H 86 22 40,A-D-C 85 06 50,D-C-H 92 48 55',
'perimetro||A A1 E B H C D A2|1147.04;lote|1 (8d)|A1 E F G H C D A2|874.5055;lote|2 (8e)|E B H G F|268.052;afectada|Ochava|A A1 A2|4.4825',rot=84.5,col='A-A1-E-B,A-A2-D,B-H-C',wh=(1240,2000),
t='Pedro García',f='12 jul. 1950',y=1950,pr=ov,o='División en 2 lotes',l='Esquina de Rivadavia y Sarmiento',sup=1147.04,pd=[2486],nm='Circ. I Secc. A Mz. 32 Parc. 8d y Parc. 8e',tipo='División',obs='La medida da 202,88 m² menos que el título.')
p(48,'D 454 567,D1 501 567,C 1135 576,D2 455 614,E 494 1042,F 1165 1042,A 506 1237,B 1179 1237','D-D1 3,D-D2 3,D1-D2 4.054,D1-C 39.65,E-D2 26.3,E-F 42.168,A-E 12,B-F 12,A-B 42,F-C 28.5','D1-D-D2 84 45 20,D1-C-F 94 25,E-A-B 94 13 20,A-B-F 86 36 20',
'perimetro||D D1 C F B A E D2|1726.04;lote|1 (1a)|E F C D1 D2|1217.652;lote|2 (11)|A B F E|503.905;afectada|Ochava|D D1 D2|4.483',rot=-6,col='D-D1-C,D-D2-E-A,C-F-B',wh=(1292,2000),
t='Cesáreo Rodríguez',f='6 mar. 1950',y=1950,pr=ov,o='División en 2 lotes',l='Esquina de Manuel Quintana y avenida España',sup=1726.04,pd=[2015],nm='Circ. I Secc. B Mz. 135 Parc. 1a y Parc. 11',tipo='División',obs='Reemplaza a un plano anterior, el 94-25, de año ilegible.')
p(49,'C 582 580,B 1094 587,D 1118 1269,A 658 1267,s1 657 1255,s2 1118 1257','C-B 350.466,D-B 431.05,A-D 289.344,A-C 438.46,A-s1 8.12,D-s2 8','A-C-B 79 50 10,C-B-D 92 09 40,C-A-D 100 00 10,A-D-B 88',
'perimetro||C B s2 D A s1|138913.655;lote|1 (1628)|C B s2 D A s1|138913.655;existente|Servidumbre de tránsito de 8 m|A D s2 s1|',rot=-36,col='C-s1-A,B-s2-D',wh=(1259,2000),
t='Carlos Cebrelli',f='13 sep. 1950',y=1950,pr=ov,o='Mensura',l='Cuartel 5º, sobre el camino de Giles a Zárate, cerca de la estación Azcuénaga',sup=138913.655,pd=[354],nm='Circ. XIII Parc. 1628',tipo='Otra')
p(50,'D 416 828,E 852 827,C 1062 826,B 1083 1253,F 874 1252,A1 506 1251,A 441 1250,A2 438 1192','D-E 20.506,E-C 9.994,F-E 20.362,B-C 20.5,F-B 10,A1-F 17.15,A-A1 3,A-A2 3,A1-A2 4.384,A2-D 17.1','E-D-A2 86 54 45,E-C-B 92 02 20,A1-A-A2 93 52 40,F-B-C 87 10 15',
'perimetro||D E C B F A1 A A2|614.745;lote|A (12a)|A1 F E D A2|406.2116;lote|B (11a)|F B C E|204.0444;afectada|Ochava|A1 A A2|4.489',rot=-4,col='D-E-C,A-A1-F-B,D-A2-A',wh=(1290,2000),
t='Pascual Caletti',f='14 sep. 1950',y=1950,pr=ov,o='Subdivisión en 2 lotes',l='Esquina de 9 de Julio y Domingo Hidalgo',sup=614.745,pd=[2054],nm='Circ. I Secc. A Mz. 8 Parc. 11a y Parc. 12a',tipo='División',obs='La medida da 126,26 m² menos que el título.')
p(51,'H 493 340,t1 637 340,t2 757 341,t3 868 342,b1 1014 343,B 1050 343,b2 1053 375,k1 1079 622,k2 1093 766,k3 1104 880,k4 1115 996,k5 1127 1107,c2 1140 1248,C 1143 1278,c1 1107 1278,q 780 1278,D 663 1278,e2 646 1040,e1 637 922,E 628 803,G 519 803,I 493 484,s1 743 794,s2 857 785,u 863 643,v 780 1026,w 780 1141',
'H-t1 12.2,t1-t2 10,t2-t3 10,t3-b1 13.6,b1-B 3,B-b2 3,b1-b2 4.464,b2-k1 21,k1-k2 12,k2-k3 10,k3-k4 10,k4-k5 10,k5-c2 11.5,c2-C 3,C-c1 3,c1-c2 4.062,q-c1 28.17,D-q 10,D-e2 21.08,e2-e1 10,e1-E 10,G-E 9.5,G-I 28.07,I-H 12.2,t1-E 40.14,t2-s1 39.065,t3-u 25.92,u-s2 12.07,u-k1 19.26,E-s1 10.06,s1-s2 10.06,s2-k2 20.55,e1-k3 40.76,e2-v 11.61,v-k4 29.24,v-w 10.035,w-q 11.95,w-k5 30.07',
'I-H-t1 90,b1-B-b2 96 08,H-I-G 174 27,I-G-E 95 33,G-E-t1 90,q-D-e2 94 16,c1-C-c2 85 14,b2-k1-u 90,k2-k3-e1 90',
'perimetro||H t1 t2 t3 b1 B b2 k1 k2 k3 k4 k5 c2 C c1 q D e2 e1 E G I|3666.6586;lote|1 (3)|H t1 E G I|451.98;lote|2 (4)|t1 t2 s1 E|396.02;lote|3 (5)|t2 t3 u s2 s1|385.27;lote|4 (6)|t3 b1 b2 k1 u|441.78;lote|5 (7)|u k1 k2 s2|238.86;lote|6 (8)|E s1 s2 k2 k3 e1|407.15;lote|7 (9)|e1 k3 k4 v e2|408.05;lote|8 (10)|v k4 k5 w|296.55;lote|9 (11)|w k5 c2 c1 q|399.76;lote|10 (12)|e2 v w q D|232.28;afectada|Ochava noreste|b1 B b2|4.4742;afectada|Ochava sudeste|c1 C c2|4.4844',
rot=-7,col='H-t1-t2-t3-b1-B,B-b2-k1-k2-k3-k4-k5-c2-C,D-q-c1-C,D-e2-e1-E,E-s1-s2-k2,e2-v-k4,t3-u-s2,v-w-q',wh=(2000,1478),
t='Alfonso Galle e Ignaz Schmitt',f='14 sep. 1950',y=1950,pr='Agrim. Oscar C. Tapia',o='Mensura y división del lote 2 en 10 lotes',l='Entre Rawson (hoy 17 de Octubre), Italia y Juan Etcheverry',sup=3666.6586,pd=[],nm='Circ. I Secc. B Mz. 160 Parc. 3, Parc. 4, Parc. 5, Parc. 6, Parc. 7, Parc. 8, Parc. 9, Parc. 10, Parc. 11 y Parc. 12',tipo='División')

from leer import *
import math
from shapely.geometry import Polygon, box
from shapely.ops import unary_union
P,p=nuevo()
MZ='Agrim. Valentín A. Márquez'; FR='Ing. Héctor J. Franco'; MO='Ing. Toribio J. Mosca'
FG='Carlos Juan, Juana María, Rosa Ana, Juan José, Segundo Doroteo, Celestino Santos, Ángel Agustín, Fermina Clara y Marcelino Tomás Freggiaro y Carrega y Clara Carrega de Freggiaro'
def malla(polys,tol=.03):
    N={}; k=lambda q:(round(q[0],2),round(q[1],2))
    for c,l,pt,s in polys:
        for q in pt: N.setdefault(k(q),f'v{len(N)}')
    r=[]
    for c,l,pt,s in polys:
        o=[]
        for a,b in zip(pt,pt[1:]+pt[:1]):
            a,b=k(a),k(b)
            if a==b: continue
            dx,dy=b[0]-a[0],b[1]-a[1]; L=dx*dx+dy*dy; m=[]
            for q in N:
                t=((q[0]-a[0])*dx+(q[1]-a[1])*dy)/L
                if 1e-6<t<1-1e-6 and abs((q[0]-a[0])*dy-(q[1]-a[1])*dx)/L**.5<tol: m.append((t,q))
            o+=[N[a]]+[N[q] for t,q in sorted(m)]
        r.append(f"{c}|{l}|{' '.join(o)}|{s or ''}")
    return ','.join(f'{v} {x} {y}' for (x,y),v in N.items()),';'.join(r),lambda *q:N[k(q)]
p(51,'A 264 155,M 1096 155,B 1126 155,C 1164 206,D 1175 245,E 1185 379,F 1185 545,N 1096 546,G 266 547','A-M 1782.5,M-B 62.5,G-A 828.15,M-N 828.13,G-N 1775.69,N-F 189.2,B-C 132.6,C-D 86.6,D-E 288,E-F 350.56','G-A-M 89 36,A-M-N 89 55 50,M-B-C 126 18,B-C-D 159 00 10,C-D-E 169 03,D-E-F 176 02 50,E-F-N 89 36,N-G-A 90 24',
'perimetro|289|A M B C D E F N G|1613085;lote|289a|A M N G|1475756;lote|289b|M B C D E F N|137329',rot=46,col='A-M-B,G-N-F',wh=(2000,1126),
t='Alberto Chain, Blanca Adela y Ana Angélica Falugue y D\'Innocenzio y Adela D\'Innocenzio de Falugue',f='jun. 1958',y=1958,pr='Ing. Guillermo A. Johnson',o='Mensura y subdivisión en 2 lotes',l='Cuartel 4º, Ruta Nacional 8, km 91, y Ruta 196 a Capilla del Señor',sup=1613085,pd=[7128],nm='Circ. IV Parc. 289a y 289b',tipo='División',obs='Es el remanente del plano 94-99-1952.')
def m52():
    L=[]; T=.014885
    def l(ch,n,pt,s): L.append(('lote',f'Ch. {ch}, {n}',pt,s))
    yt=lambda x:x*T; yb=lambda x:1246.33+x*.0208; cx=277.82; X=325
    l(14,4,[(0,0),(125,yt(125)),(125,77.44),(0,77.44)],9564); l(14,3,[(125,yt(125)),(X,yt(X)),(X,30.26),(cx,77.44),(125,77.44)],13705)
    for i,ch in enumerate((15,16,17,18)):
        y=92.44+250*i; l(ch,10,[(0,y),(125,y),(125,y+117.5),(0,y+117.5)],14687); l(ch,4,[(0,y+117.5),(125,y+117.5),(125,y+235),(0,y+235)],14687)
        if i%2==0: a=[79,157,235]; 
        else: a=[78,156,235]
        R=lambda u,v:[(125,y+u),(X,y+u),(X,y+v),(125,y+v)]
        if i%2==0: l(ch,1,[(125,y),(cx,y),(X,y+47.18),(X,y+79),(125,y+79)],14687); l(ch,2,R(79,157),15600); l(ch,3,R(157,235),15600)
        else: l(ch,1,R(0,78),15600); l(ch,2,R(78,156),15600); l(ch,3,[(125,y+156),(X,y+156),(X,y+235-47.18),(cx,y+235),(125,y+235)],14687)
    y=1092.44; l(19,10,[(0,y),(125,y),(125,yb(125)),(0,yb(0))],19400); l(19,1,[(125,y),(cx,y),(X,y+47.18),(X,y+79),(125,y+79)],14687); l(19,2,[(125,y+79),(X,y+79),(X,yb(X)),(125,yb(125))],15919)
    pC=[(0,0),(345,yt(345)),(345,yb(345)),(0,yb(0))]
    nC=len(L); ox,oy=415.65,-34.05; s=.01209; xr=lambda y:1035.3+.00073*(y-126.49); c=47.19
    def a(ch,n,pt,su): L.append(('lote',f'Ch. {ch}, {n}',[(x+ox,y+oy) for x,y in pt],su))
    f=lambda x:x*s; y0=111.49
    a(7,9,[(0,0),(345.02,f(345.02)),(345.02,y0),(47.21,y0),(0,y0-47.19)],36632); a(7,8,[(345.02,f(345.02)),(690.05,f(690.05)),(690.05,y0),(345.02,y0)],36208); a(7,7,[(690.05,f(690.05)),(1035.31,f(1035.31)),(1035.31,y0),(690.05,y0)],34809)
    def fila(ch,y,H,cb,cc):
        k=y
        for j,(n,h,su) in enumerate(H):
            if j==0: a(ch,n,[(c,k),(310,k),(310,k+h),(0,k+h),(0,k+c)],su)
            elif j==len(H)-1 and cb: a(ch,n,[(0,k),(310,k),(310,k+h),(c,k+h),(0,k+h-c)],su)
            else: a(ch,n,[(0,k),(310,k),(310,k+h),(0,k+h)],su)
            k+=h
        m=y+242.5; e=y+485
        for (n1,n2),x in zip(((12,6),(13,5),(14,4),(15,3)),(310,455,600,745)):
            if cc and n1==15:
                a(ch,15,[(745,y),(850.5,y),(850.5,m),(745,m)],25584); a(ch,1,[(850.5,y),(xr(y),y),(xr(m),m),(850.5,m)],45013); a(ch,3,[(745,m),(890,m),(890,e),(745,e)],35163); continue
            a(ch,n1,[(x,y),(x+145,y),(x+145,m),(x,m)],35163); a(ch,n2,[(x,m),(x+145,m),(x+145,e),(x,e)],35163)
        if not cc: a(ch,1,[(890,y),(xr(y),y),(xr(m),m),(890,m)],{8:35257,9:35345}[ch])
        a(ch,2,[(890,m),(xr(m),m),(xr(e),e),(890,e)],{8:35300,9:35388,10:35477}[ch])
    fila(8,126.49,[(11,97,28957),(10,97,30070),(9,97,30070),(8,84,26040),(7,110,32989)],1,0)
    fila(9,626.49,[(11,97,28959),(10,97,30070),(9,97,30070),(8,97,30070),(7,97,28960)],1,0)
    fila(10,1126.49,[(11,97,28960),(10,97,30070)],0,1)
    y=1126.49+194; b=(0,y+63.12); tg=math.tan(math.radians(8.826)); xs=lambda v:(v-b[1])*tg
    a(10,9,[(0,y),(310,y),(310,y+97),(xs(y+97),y+97),b],29982); a(10,8,[(xs(y+97),y+97),(310,y+97),(310,y+194),(xs(y+194),y+194)],28830); q=(32.68,1594.03); a(10,7,[(xs(y+194),y+194),(310,y+194),(310,1611.49),(61.56,1611.49),q],27140)
    Y=1626.49; XR=xr(Y); g=XR-209.95-345-121.62; t=.0117; h11=339.87
    bl=(g-305.47,Y+36.67)
    a(11,10,[(g-291.38,Y),(g,Y),(g,Y+39.9),bl,(bl[0]-5.96,bl[1]-17.82)],11591)
    xs1=[g,g+121.62,g+236.62,g+351.62,g+466.62]; z=lambda x:Y+h11+t*(x-g)
    for n,su,u,v in ((11,41422,0,1),(12,39327,1,2),(13,39483,2,3),(14,39600,3,4)): a(11,n,[(xs1[u],Y),(xs1[v],Y),(xs1[v],z(xs1[v])),(xs1[u],z(xs1[u]))],su)
    W=xs1[4]; a(11,1,[(W,Y),(XR,Y),(xr(Y+223.4),Y+223.4),(W,Y+220.93)],46654); a(11,2,[(W,Y+220.93),(xr(Y+223.4),Y+223.4),(xr(Y+448.4),Y+448.4),(W,Y+445.93)],47318)
    R=lambda v:1726.24-.0014*(v-1111.49); e=1111.49; cc=[1051.02,1276.02,1501.02]; tp=lambda x:e-190.95+(x-1051.02)*.01413
    a(1,9,[(1050.9,tp(1050.9)),(cc[1],tp(cc[1])),(cc[1],e),(cc[0],e)],42618); a(1,8,[(cc[1],tp(cc[1])),(cc[2],tp(cc[2])),(cc[2],e),(cc[1],e)],41888); a(1,7,[(cc[2],tp(cc[2])),(R(tp(1726)),tp(1726)),(R(e),e),(cc[2],e)],41198)
    def col(ch,y,h,sA):
        for j,n in enumerate(sA):
            u,v=[(1216.38,1381.38,1546.38)[i] for i in (0,1)]; 
    ys=(1126.49,1368.99,1611.49); CC=(1216.38,1381.38,1546.38)
    for i,(ns,ss) in enumerate((((6,7,8,1),(40077,40013,40013,43541)),((5,4,3,2),(40035,40013,40013,43482)))):
        u,v=ys[i],ys[i+1]; x0=[xr(u)+15,*CC,R(u)]; x1=[xr(v)+15,*CC,R(v)]
        for j in range(4): a(2,ns[j],[(x0[j],u),(x0[j+1],u),(x1[j+1],v),(x1[j],v)],ss[j])
    u,v=Y,Y+280; x0=[xr(u)+15,*CC,R(u)]; x1=[xr(v)+15,*CC,R(v)]
    for j,(n,su) in enumerate(((6,46172),(7,46200),(8,46200),(1,50126))): a(3,n,[(x0[j],u),(x0[j+1],u),(x1[j+1],v),(x1[j],v)],su)
    B=lambda x:v+168.58+(x-1051.6)*t; a(3,5,[(x1[0],v),(1381.38,v),(1381.38,B(1381.38)),(xr(B(1051))+15,B(1051.6))],56225); a(3,2,[(1381.38,v),(x1[4],v),(R(B(1725)),B(1725)),(1381.38,B(1381.38))],59980)
    xe=lambda yy:xr(yy)+7.5; yt2=f(1042.8)
    pA=[(-20,-.24),(xe(yt2),yt2),(xe(920.5),920.5),(R(tp(1726)),tp(1726)),(R(B(1725)),B(1725)),(W,Y+445.93),(W,z(W)),(g,z(g)),(g,Y+39.9),(bl[0]-21.07,bl[1]-.22),(14.4,1606.4),(-20,1385.1)]; pA=[(x+ox,y+oy) for x,y in pA]
    VX=[z for c_,n_,pt_,s_ in L for z in pt_]+pC+pA; snap=lambda z:min(VX,key=lambda v:math.dist(v,z)) if min(math.dist(v,z) for v in VX)<.6 else tuple(z)
    ring=lambda G:[v for i,v in enumerate(r_) if v!=r_[i-1]] if (r_:=[snap(z) for z in G.exterior.coords[:-1]]) else []
    U=lambda I:unary_union([Polygon(z[2]).buffer(.02,join_style=2) for z in I])
    def partes(per,I,cl):
        d=Polygon(per).difference(U(I)); r=[]
        for nm,bx in cl:
            z=d.intersection(bx).buffer(-.1,join_style=2).buffer(.1,join_style=2)
            gs=[w for w in getattr(z,'geoms',[z]) if w.area>200]
            for i,w in enumerate(gs): r.append(('afectada',nm+(f' {i+1}' if len(gs)>1 else ''),ring(w.simplify(.06)),None))
        return r
    Z=[('perimetro','Lote C, al oeste de la Ruta 7',pC,430344),('perimetro','Lote A, al este de la Ruta 7',pA,2775040)]+L
    Z+=partes(pC,L[:nC],[('Calles a ceder del lote C',box(-50,-50,400,1400))])+partes(pA,L[nC:],[('Calles a ceder del lote A, sector oeste',box(300,-100,1000+ox-400,2200)),('Calles a ceder del lote A, sector este',box(600+ox,-100,3000,2200))])
    Z.append(('existente','Ruta Nacional 7',[(345,yt(345)),(395.65,yt(345)),(395.65,yb(345)),(345,yb(345))],None))
    return Z,pC,pA
Z52,pC,pA=m52(); V,K52,K=malla(Z52,.12)
d=lambda a,b:f'{K(*a)}-{K(*b)} {math.dist(a,b):.2f}'
p(52,V,','.join([d(pC[i],pC[(i+1)%4]) for i in range(4)]+[d(pA[i],pA[(i+1)%len(pA)]) for i in range(len(pA))]),'',K52,rot=29,wh=None,
t='Sociedad Don Juan Manuel S.A. y Alberto Lowenthal o Loewenthal',f='sep. 1958',y=1958,pr=FR,o='Mensura, división y amojonamiento en 96 parcelas, con apertura de calles',l='Cuartel 8º, Ruta Nacional 7, km 91',sup=3205384,pd=[5492],nm='Circ. IX Secc. C Chacras 1, 2, 3, 7, 8, 9, 10, 11, 14, 15, 16, 17, 18 y 19',tipo='División',obs='Se ceden 20 ha 26 a 87 ca para calles. La parcela 1 de la chacra 10 es reserva fiscal (4 ha 50 a 13 ca).')
p(53,'K 122 155,a1 133 155,a2 122 166,H 223 155,B 424 154,C 424 456,D 326 456,E 325 356,G 223 356,F 122 356','K-a1 3,K-a2 3,a1-a2 4.24,K-H 20,H-B 40,B-C 60,C-D 20,D-E 20,E-G 20,G-F 20,F-K 40,G-H 40','F-K-H 90,H-B-C 90,B-C-D 90,D-E-G 90,K-F-G 90,H-G-F 90',
'perimetro|11, 12 y 13|a1 H B C D E G F a2|2795.5;lote|11a|a1 H G F a2|795.5;lote|12a|H B C D E G|2000;ochava|Ochava|K a1 a2|4.5',rot=-45,col='K-a1-H-B,K-a2-F,F-G-E',wh=None,
t='Óscar Benjamín, Sara Esther, Delia Lucía y Leonor María Carniglia y Joly, Héctor Elías Bonzo y Carniglia y Juana Joly de Carniglia',f='sep. 1958',y=1958,pr=CA,o='Mensura y subdivisión en 2 lotes',l='Pueblo de Solís, avenida de Circunvalación, frente a la estación',sup=2800,pd=[2095,7959,7950],nm='Circ. VII Secc. A Mz. 2 Parc. 11a y 12a',tipo='División')
p(54,'A 423 840,M 555 840,B 893 840,C 897 1571,N 555 1571,D 443 1571,E 442 992','A-M 167.51,M-B 457.9,B-C 970.48,C-N 457.9,N-D 148.3,D-E 767.2,E-A 206,M-N 971.81','E-A-M 84 29,B-M-N 89 50,M-B-C 90 10,A-E-D 185 21',
'perimetro|269|A M B C N D E|590809;lote|269a|A M N D E|146118;lote|269b|M B C N|444691',rot=-30,col='A-M-B,D-N-C',wh=(2000,1729),
t=FG,f='oct. 1958',y=1958,pr=MO,o='Mensura y división en 2 lotes',l='Cuartel 2º, a unos 3 km de la estación Cucullú',sup=590809,pd=[665],nm='Circ. III Parc. 269a y 269b',tipo='División')
p(55,'A 138.7 607.3,Q 270.8 608.3,P 271.7 498,O 403.8 500,N 404 425.8,d 404 431,l 365.5 430.4,e 144.5 427.5,R 139.9 427.5,S 140.6 362.2,f 144.5 351.6,T 141.1 327,B 141.6 278.8,U 157.5 278.8,V 167.6 279,g 166.6 282.7,h 367.4 285.3,C 571.7 283.7,W 571.9 279.3,j 596.4 287.5,y 595.7 427.7,M 623 428.2,L 622.8 501.6,K 745.4 502.3,J 745.4 446.5,b 797.7 446.9,H 900 447.1,a 899.5 287.7,k 798.3 287.7,G 899.1 284.4,F 912.8 284.2,Z 913.4 280.9,m 719.2 280.9,D 571 66,X 719 66,E 916 66,n 719 232,Y 915 232',
'A-Q 480.8,Q-P 393.5,P-O 447.1,O-d 249.44,d-N 20.96,d-l 138.02,l-e 813.26,e-R 7.5,A-R 650.63,R-S 264.7,S-T 96.65,T-B 180.38,B-U 57.38,U-V 30.73,V-C 1464.2,g-V 7.87,f-g 258.01,S-f 24.74,e-f 288.28,T-U 189.25,g-h 735.81,h-j 832.57,j-k 740.49,k-a 370.35,h-l 534.26,N-y 694.55,y-M 103.14,j-y 513.3,M-L 270.4,L-K 448.31,K-J 200,J-b 189.04,b-H 376.46,k-b 583.7,a-H 583.7,a-G 7.5,Z-F 7.5,C-W 7.5,W-m 550.6,m-Z 706.14,D-W 782.66,D-X 547.64,X-E 715.06,X-n 604.6,n-m 179.81,E-Y 604.64,Y-Z 182.09,n-Y 708.2,C-j 102.06,m-k 292.06,F-a 44.63,C-D 790.16',
'B-A-Q 89 10,A-Q-P 90 55,A-B-U 89 55,B-U-T 72 26,f-g-h 107 34,e-f-g 162 21,f-e-l 90 05,D-W-m 89 58,n-m-Z 90 11,k-a-H 90 35,a-H-b 89 25,W-D-X 90 15,X-E-Y 89 21',
'perimetro|203, 216, 217, 218 y 222|A R S T B U V C W D X E Y Z F G a H b J K L M y N d O P Q|3050392;lote|216a|B U T|5175;lote|216b|e f g h l|425079;lote|216c|A R e l d O P Q|430254;lote|217a|h j y N d l|430254;lote|218a|j k b J K L M y|514624;lote|222a|k a H b|217948;lote|205a|D X n m W|430254;lote|205b|X E Y n|430254;lote|205c|n Y Z m|127936;afectada|Camino de Giles a Exaltación de la Cruz|U V g f S T|7030;afectada|Media calle oeste|R S f e|;afectada|Calles a ceder|V C W m Z F G a k j h g|',
rot=-45,col='A-R-S-T-B,B-U-V-C,S-f-g-V,g-h-j-k-a,e-l-d,N-y-M,N-d-O,J-b-H,D-W-C,W-m-Z,X-n-m,D-X-E,E-Y-Z-F,a-G',wh=(2000,668),
t=FG,f='oct. 1958',y=1958,pr=MO,o='Mensura, unificación y nueva división en 9 lotes',l='Cuartel 2º, cerca de la estación Cucullú, sobre el camino de Giles a Exaltación de la Cruz',sup=3050392,pd=[663,664,3890,662,1447],nm='Circ. III Parc. 205a, 205b, 205c, 216a, 216b, 216c, 217a, 218a y 222a',tipo='División',obs='Se ceden 3 ha 86 a 14 ca para calles y para el camino existente.')
p(56,'A 453 597,m 690 597,c1 928 597,K 966 597,c2 970 638,B 975 745,n 797 750,D 460 769,E 460 717,q 690 737','A-m 18.92,m-c1 19.43,c1-K 3,K-c2 3,c1-c2 4.34,c2-B 8.5,B-n 11.9,n-D 29.2,D-E 4.03,E-A 9.8,m-q 11.32,E-q 18.87,q-n 10.63','E-A-m 86 31 20,A-m-q 92 26 40,A-E-q 98 08 50,E-q-m 82 53 10,E-D-n 90 15,c1-K-c2 92 37,q-n-B 172 08 10',
'perimetro|2 y remanente de 3|A m c1 c2 B n D E|517.35;lote|2a|A m q E|198.5;lote|2b|m c1 c2 B n q|260;lote|3c (se anexa a la 3b)|E q n D|58.85;ochava|Ochava|c1 K c2|4.49',rot=-15,col='A-m-c1-K,K-c2-B,B-n-D,D-E-A,E-q-n',wh=(1312,2000),
t='Tomás Vicente, Delia Luisa, Jorgelina Damacena, Orfelia Felisa y María Haydée Escribano y García',f='ago. 1958',y=1958,pr=FR,o='Mensura, división y amojonamiento en 3 lotes',l='Saavedra esquina Rivadavia',sup=521.84,pd=[2472,2458],nm='Circ. I Secc. A Mz. 31 Parc. 2a, 2b y 3c',tipo='División',obs='Es el lote D y el remanente del lote C del plano 94-48-1958. La parcela 3c se anexa a la 3b y forma la 3d.')
p(57,'F 111 97,p 207 96,r 303 95,A 398 93,B 408 652,C 242 653,D 235 251,x 305 251,E 112 253,s 305 170,u 246 170,w 246 134,z 210 134','F-p 38.65,p-r 37.5,r-A 37.5,A-B 219.8,B-C 65.15,C-D 157.7,D-x 27.79,E-D 48.4,E-F 61.65,r-s 29,s-x 32.75,s-u 24.1,u-w 14,w-z 13.4,z-p 15','r-s-u 90,p-z-w 90,F-p-z 90,s-u-w 90',
'perimetro|12d|F p r A B C D E|17310.95;lote|12e|F p z w u s x D E|3799.45;lote|12f|p r s u w z|899.85;lote|12g|r A B C D x s|12611.65',rot=-30,col='F-p-r-A,E-D-x,r-s-x',wh=None,
t='Manuel Río López',f='dic. 1958',y=1958,pr=MZ,o='Mensura y división en 3 lotes',l='Avenida Lucas Scully, a 25 m de la calle, cerca de la Ruta Nacional 7',sup=17310.95,pd=[195],nm='Circ. I Secc. D Qta. 8 Parc. 12e, 12f y 12g',tipo='División',obs='Es la parcela 12d del plano 94-13-1957.')
p(58,'A 349 693,B 998 697,c 978 850,C 956 1044,D 311 1035,E 334 834','A-B 41.07,B-c 9.7,c-C 12.45,C-D 40.8,D-E 12.97,E-A 8.78,E-c 40.88','E-A-B 96 02 20,A-B-c 83 23,A-E-c 85 13 30,E-c-C 84 38 50,E-D-C 84 28 40,c-C-D 96 06',
'perimetro|2|A B c C D E|893.5;lote|2a|A B c E|376.7;lote|2b|E c C D|516.8',rot=76,wh=(1279,1999),
t='Enrique García',f='19 sep. 1958',y=1958,pr=MZ,o='Mensura y división en 2 lotes',l='General Mitre entre Bernardo de Irigoyen y 9 de Julio',sup=893.5,pd=[2615],nm='Circ. I Secc. A Mz. 79 Parc. 2a y 2b',tipo='División')
p(59,'A 378 95,F 903 118,J 899 247,E 897 344,D 1070 350,C 1067 550,B 388 533,G 385 343,H 782 314,I 786 244','A-F 30.3,F-J 7.5,J-E 5.52,E-D 10.01,D-C 11.48,B-C 38.77,A-G 14.35,G-B 10.8,G-H 23.11,H-I 4.15,I-J 6.45','G-A-F 86 13 14,A-F-J 90 08 04,A-G-H 86 29 24,G-B-C 92 47 35,B-C-D 90 34 38,C-D-E 90,G-H-I 97 20 32',
'perimetro|10|A F J E D C B G|848.69;lote|10d|A F J I H G|348.84;lote|10c|G H I J E D C B|499.85',rot=-15,col='A-G-B,F-J-E',wh=(2000,1122),
t='Sara Touriñán de Álvarez',f='jun. 1958',y=1958,pr='Ing. Juan Carlos Minuto Lugand',o='Mensura, unificación y división en 2 lotes',l='Rivadavia entre Saavedra y Sarmiento',sup=848.69,pd=[1869],nm='Circ. I Secc. A Mz. 32 Parc. 10c y 10d',tipo='División')
def m60():
    R=[]; l=lambda m,n,pt,s:R.append(('lote',f'{m}, {n}',pt,s))
    k=62.74/92; c,sn=.8262,.5634; t2=24.97/92; cb,sb=.9651,.2619
    T=lambda s,x0=0,y0=-127.49:(x0+s*c,y0+s*sn); B=lambda s,x0=0,y0=125:(x0+s*cb,y0+s*sb)
    bis=lambda s:(.5284*s,-127.49+s)
    S=[27.99,39.99,54.49,66.99,77.49]; I=lambda s:(0,-127.49+s)
    M='Mz. 1'
    l(M,16,[I(3),I(S[0]),bis(S[0]),T(S[0]),T(3)],410.2); l(M,15,[I(S[0]),I(S[1]),bis(S[1]),T(S[1]),T(S[0]),bis(S[0])],431)
    for n,n2,i,s in ((14,17,1,361.9),(13,18,2,401.2),(12,19,3,400.8)):
        l(M,n,[I(S[i]),I(S[i+1]),bis(S[i+1]),bis(S[i])],s); l(M,n2,[T(S[i]),T(S[i+1]),bis(S[i+1]),bis(S[i])],s)
    q=[.5284*77.49,53.04,65.75,92]; l(M,20,[T(77.49),T(87.49),(q[1],-50),(q[0],-50)],375.4); l(M,21,[T(87.49),T(97.99),(q[2],-50),(q[1],-50)],320.8); l(M,1,[T(97.99),T(108.36),(92,-61.75),(92,-50),(q[2],-50)],370.1)
    for i in range(4): l(M,11-i,[(0,-50+10*i),(46,-50+10*i),(46,-40+10*i),(0,-40+10*i)],460); l(M,2+i,[(46,-50+10*i),(92,-50+10*i),(92,-40+10*i),(46,-40+10*i)],460)
    l(M,7,[(0,-10),(46,-10),(46,0),(3,0),(0,-3)],455.5); l(M,6,[(46,-10),(92,-10),(92,-3),(89,0),(46,0)],455.5)
    M='Mz. 2'
    l(M,25,[(3,15),(46,15),(46,25),(0,25),(0,18)],455.5); l(M,'1 (reserva fiscal)',[(46,15),(89,15),(92,18),(92,25),(46,25)],455.5)
    for i in range(6): y=25+10*i; l(M,24-i,[(0,y),(46,y),(46,y+10),(0,y+10)],460); l(M,2+i,[(46,y),(92,y),(92,y+10),(46,y+10)],460)
    def up(f,y,x0=0,y0=125): b=B(f,x0,y0); return (b[0]+(b[1]-y)*sb/cb,y)
    F=[7.33+10*i for i in range(8)]; g=[85,85,85,85,95,105,105,105]
    l(M,8,[up(F[3],85),(92,85),(92,95),up(F[3],95)],438.2); l(M,9,[up(F[4],95),(92,95),(92,105),up(F[4],105)],361.7)
    l(M,18,[(0,85),up(F[0],85),B(F[0]),B(3),(0,122)],523.9)
    for i,(n,y,s) in enumerate(((17,85,448),(16,85,475.1),(15,85,502.2),(14,95,425.8),(13,105,349.3),(12,105,376.4),(11,105,403.6))): l(M,n,[up(F[i],y),up(F[i+1],y),B(F[i+1]),B(F[i])],s)
    l(M,10,[up(F[7],105),(92,105),(92,146.97),B(92.33),B(F[7])],516)
    M='Fracc. I'; xr=lambda y:107+46.82-.00437*(y+15); T1=lambda s:T(s,107,-54.52); B1=lambda s:B(s,107,154.04); u1=lambda f:up(f,115,107,154.04)
    tr=T1(56.75); br=(xr(166.55),166.55)
    l(M,19,[T1(3),T1(37.29),(132,-25),(107,-25),(107,-51.52)],557.2); l(M,1,[T1(37.29),tr,(xr(-15),-15),(107,-15),(107,-25),(132,-25)],542)
    for i,s in enumerate((468,467.6,467.2,466.7,466.2,465.8,465.4,464.9,464.5,464,463.6,463.2,462.7)): y=-15+10*i; l(M,i+2,[(107,y),(xr(y),y),(xr(y+10),y+10),(107,y+10)],s)
    G=[7.81,17.81,27.81]
    l(M,18,[(107,115),u1(G[0]),B1(G[0]),B1(3),(107,151.04)],534.9)
    for i,(n,s) in enumerate(((17,439.8),(16,467))): l(M,n,[u1(G[i]),u1(G[i+1]),B1(G[i+1]),B1(G[i])],s)
    l(M,15,[u1(G[2]),(xr(115),115),br,B1(G[2])],664.1)
    A=(-297.64,-339.54); Bq=(-15,-146.8); E=(tr[0],tr[1]-9.08); C=(-15,120.93); D=(-289.57,46.42)
    R.append(('lote','Fracc. II',[A,Bq,C,D],90503))
    o=lambda a,b,d,s:R.append(('ochava','Ochava',[a,b,d],s))
    o(I(3),I(0),T(3),3.72); o(T(108.36),(92,-64.75),(92,-61.75),3.72); o((0,-3),(0,0),(3,0),4.5); o((89,0),(92,0),(92,-3),4.5); o((0,18),(0,15),(3,15),4.5); o((89,15),(92,15),(92,18),4.5); o((0,122),(0,125),B(3),4.34); o(B(92.33),(92,149.97),(92,146.97),4.34); o(T1(3),(107,-54.52),(107,-51.52),3.72); o((107,151.04),(107,154.04),B1(3),4.34)
    a=lambda n,pt:R.append(('afectada',n,pt,None))
    a('Calle oeste (15 m)',[(-15,-137.72),(0,-127.49),(0,125),C]); a('Media calle (7,50 m)',[Bq,E,tr,(107,-54.52),(92,-64.75),(0,-127.49),(-15,-137.72)]); a('Calle este (15 m)',[(92,-64.75),(107,-54.52),(107,154.04),(92,149.97)]); a('Calle entre manzanas (15 m)',[(0,0),(92,0),(92,15),(0,15)])
    return [('perimetro','932',[A,Bq,E,tr,br,C,D],129778.73)]+R,[A,Bq,E,br,C,D]
Z60,H=m60(); V,K60,K=malla(Z60,.06)
p(60,V,','.join(d(H[i],H[(i+1)%6]) for i in range(6)),'',K60,rot=53,wh=None,
t='Saturnino Miguel Carrega y Freggiaro',f='nov. 1958',y=1958,pr=FR,o='Mensura, división y amojonamiento en 65 parcelas y una reserva fiscal, con apertura de calles',l='Estación Cucullú',sup=129778.73,pd=[271],nm='Circ. IX Secc. B Mz. 1, Mz. 2, Fracc. I y Fracc. II',tipo='División',obs='Se ceden 1 ha 4 a 19 ca para calles, ochavas y reserva fiscal.')

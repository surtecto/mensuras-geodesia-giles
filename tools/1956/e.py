from leer import *
P,p=nuevo()
MZ='Agrim. Valentín A. Márquez'
p(33,'A 342 743,E 555 744,B 931 745,C 931 916,F 555 914,D 341 913','A-E 60,E-B 105.5,B-C 48,C-F 105,F-D 60,A-D 48,E-F 48','D-A-E 89 24 30,A-D-F 90 35 30,E-B-C 90,B-C-F 90',
'perimetro|2117p|A E B C F D|7932;lote|2117t|A E F D|2880;lote|2117s (parte, se anexa a la 2117n)|E B C F|5052',rot=44,col='A-E-B,D-F-C',wh=(2000,1723),
t='Roberto Julio Martino',f='ago. 1956',y=1956,pr='Agrim. Mario De Marco',o='Mensura y subdivisión del lote 2117p en 2 lotes',l='Estación Franklin, en el límite con Mercedes',sup=7932,pd=[916],nm='Circ. XVI Parc. 2117s y 2117t',tipo='División')
p(34,'A 289 257,k 583 257,l 590 257,B 841 255,q 834 578,C 829 902,m 588 749,n 578 744,D 285 562,o 587 571','A-k 678.77,k-l 16.01,A-l 694.78,k-B 582.28,m-D 804.31,n-C 674.05,l-B 566.27,B-q 746,q-C 704.38,C-m 655.52,m-n 18.53,n-D 785.74,D-A 675.12,k-n 1092.41,l-o 746,o-m 356.25,o-q 566.27','D-A-k 91 46,l-B-q 88 14,A-D-n 120 17 40,q-C-m 59 42 20,o-l-B 91 46,q-o-m 91 46',
'perimetro|Lote III|A k l B q C m n D|1339542.69;lote|631s|A k n D|599590.36;lote|631t|l B q o|422236.76;lote|631u|o q C m|300158.29;afectada|Calle|k l o m n|17557.28',rot=-38,col='A-k-l-B,B-q-C,C-m-n-D,l-o-m',wh=(2000,1732),
t='Guadalupe Ponce de Vázquez',f='mar. 1956',y=1956,pr='Ing. Luis H. Scorzato',o='Mensura y división del lote III del plano 94-44-1954 en 3 lotes, con calle',l='Camino de Giles a San Antonio de Areco, a 7 km de Giles',sup=1339542.69,pd=[1788],nm='Circ. VI Parc. 631s, 631t y 631u',tipo='División')
p(35,'a 269 824,b 790 786,f 790 876,c 793 1104,d 270 1143,e 269 918','a-b 41.15,a-e 7.23,e-d 17.72,b-f 7.23,f-c 18.07,d-c 41.13,e-f 41.16','e-a-b 94 15 10,a-b-f 85 45 40,e-d-c 86 14,f-c-d 93 45 10',
'perimetro|4|a b f c d e|1031.09;lote|4b|a b f e|296.73;lote|4a|e f c d|734.36',rot=70,col='a-e-d,b-f-c',wh=(1299,2000),
t='María Cecilia, Rosa Asunción y Laura Victorina Lescano y Acuña',f='23 ago. 1956',y=1956,pr=MZ,o='Mensura y división en 2 lotes',l='Belgrano, entre 25 de Mayo y Maipú',sup=1031.09,pd=[2620],nm='Circ. I Secc. A Mz. 57 Parc. 4a y 4b',tipo='División')
import sys; sys.path.insert(0,'t1954')
from c import malla
def lot24():
    ab=lambda y:y*460.38/953.77             # x del lindero oeste (A-B)
    bc=lambda x:953.77-(x-460.38)*.4827     # y del lindero norte (B-C)
    gf=lambda x:-30-(x+400.83)*.4827        # y del lindero sur (G-F)
    A=(0,0);B=(460.38,953.77);D=(1384.2,0);C=(1704.0,353.5);G=(-400.83,-30);E_=(1370,-30);F=(831.2,-624.7)
    cd=lambda d:(D[0]+(C[0]-D[0])*d/476.13,(C[1])*d/476.13)
    ef=lambda d:(E_[0]+(F[0]-E_[0])*d/802.5,E_[1]+(F[1]-E_[1])*d/802.5)
    R=[]; L=lambda f,n,pt,s:R.append(('lote',f'{f}, lote {n}' if n else f,pt,s)); q=lambda x0,y0,x1,y1:[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
    R.append(('perimetro','84b y 84c, al norte de la ruta',[A,D,C,B],None)); R.append(('perimetro','84b y 84c, al sur de la ruta',[G,F,E_],None))
    a,b,c,d,e,f=431.3,446.3,746.3,761.3,1161.3,1176.3; m,n=596.3,961.3
    yb=a*953.77/460.38; yb2=b*953.77/460.38
    L('Fr. I (reserva fiscal)','',[(ab(565),565),(a,565),(a,yb)],25875)
    L('Fr. II',1,[(b,765),(m,765),(m,bc(m)),B,(b,yb2)],23628);L('Fr. II',2,[(m,765),(c,765),(c,bc(c)),(m,bc(m))],13025)
    L('Fr. II',3,q(m,665,c,765),15000);L('Fr. II',4,q(m,565,c,665),15000);L('Fr. II',5,q(b,565,m,665),15000);L('Fr. II',6,q(b,665,m,765),15000)
    L('Fr. III',1,[(d,665),(n,665),(n,bc(n)),(d,bc(d))],18998);L('Fr. III',2,[(n,565),(e,565),(e,bc(e)),(n,bc(n))],19661);L('Fr. III',3,q(d,565,n,665),20000)
    x565=460.38+(953.77-565)/.4827; x550=460.38+(953.77-550)/.4827
    L('Fr. IV','',[(f,565),(x565,565),(f,bc(f))],1887)
    L('Fr. V',1,[(ab(450),450),(a,450),(a,550),(ab(550),550)],18959);L('Fr. V',2,[(ab(350),350),(a,350),(a,450),(ab(450),450)],23793);L('Fr. V',3,q(231.3,250,a,350),20000)
    L('Fr. V',4,q(331.3,150,a,250),10000);L('Fr. V',5,q(331.3,0,a,150),15000);L('Fr. V',6,q(231.3,0,331.3,250),25000)
    y8=131.3*953.77/460.38
    L('Fr. V',7,[(131.3,0),(231.3,0),(231.3,350),(ab(350),350),(131.3,y8)],33514);L('Fr. V',8,[A,(131.3,0),(131.3,y8)],17831)
    for z,x0,x1,x2,s in (('Qta. 1',b,m,c,15000),('Qta. 2',d,n,e,20000)):
        L(z,1,q(x0,450,x1,550),s);L(z,2,q(x1,450,x2,550),s);L(z,3,q(x1,350,x2,450),s);L(z,4,q(x1,250,x2,350),s)
        k=12 if z=='Qta. 2' else 11
        L(z,k,q(x0,350,x1,450),s);L(z,k-1,q(x0,250,x1,350),s);L(z,k-2,q(x0,150,x0+100,250),10000);L(z,k-3,q(x0,0,x0+100,150),15000)
        L(z,5,q(x2-100,150,x2,250),10000);L(z,6,q(x2-100,0,x2,150),15000)
        if k==11: L(z,7,q(x0+100,0,x0+200,250),25000)
        else: L(z,8,q(x0+100,0,x0+200,250),25000);L(z,7,q(x0+200,0,x0+300,250),25000)
    PP=(1444.4,bc(1444.4)); g=[(1316.3,150),(1354.93,250),(1393.56,350),(1432.19,450)]; Q=[cd(65.39+100*i) for i in range(4)]
    L('Fr. VI',1,[(f,450),g[3],PP,(x550,550),(f,550)],21273);L('Fr. VI',2,[PP,g[3],Q[3],C],19224);L('Fr. VI',3,[g[3],g[2],Q[2],Q[3]],24768);L('Fr. VI',4,[g[2],g[1],Q[1],Q[2]],20905);L('Fr. VI',5,[g[1],g[0],Q[0],Q[1]],17043)
    L('Fr. VI',6,[(1286.3,0),D,Q[0],g[0],(1286.3,150)],14533);L('Fr. VI',7,q(f,0,1286.3,150),16500)
    L('Fr. VI',8,[(f,150),g[0],g[1],(f,250)],15931);L('Fr. VI',9,[(f,250),g[1],g[2],(f,350)],19794);L('Fr. VI',10,[(f,350),g[2],g[3],(f,450)],23657)
    T=-30; X=[-168.7,-68.7,31.3,131.3,231.3,331.3,a]; u=lambda x,y,h:(x,y,h)
    L('Qta. 3',1,[G,(X[0],T),(X[0],gf(X[0]))],13005);L('Qta. 3',2,[(X[0],T),(X[1],T),(X[1],gf(X[1])),(X[0],gf(X[0]))],13620);L('Qta. 3',3,[(X[1],T),(X[2],T),(X[2],gf(X[2])),(X[1],gf(X[1]))],18445)
    for nn,mm,x0,x1,h,s in ((4,10,X[2],X[3],132.71,13271),(5,9,X[3],X[4],180.99,18099)):
        L('Qta. 3',nn,q(x0,T-h,x1,T),s);L('Qta. 3',mm,[(x0,T-h),(x1,T-h),(x1,gf(x1)),(x0,gf(x0))],10000)
    L('Qta. 3',6,q(X[4],T-200,a,T),40000)
    for nn,x0,x1,s in ((8,X[4],X[5],12927),(7,X[5],a,17754)): L('Qta. 3',nn,[(x0,T-200),(x1,T-200),(x1,gf(x1)),(x0,gf(x0))],s)
    z='Qta. 4'
    L(z,1,q(b,T-120,b+100,T),12000);L(z,2,q(b+100,T-220,b+200,T),22000);L(z,3,q(b+200,T-120,c,T),12000);L(z,4,q(b+200,T-220,c,T-120),10000);L(z,10,q(b,T-220,b+100,T-120),10000)
    L(z,9,q(b,T-320,m,T-220),15000);L(z,5,q(m,T-320,c,T-220),15000);L(z,6,q(m,T-420,c,T-320),15000);L(z,8,[(b,T-320),(m,T-320),(m,gf(m)),(b,gf(b))],18767);L(z,7,[(m,T-420),(c,T-420),(c,gf(c)),(m,gf(m))],14627)
    z='Qta. 5'; h=[(1168.8,T-104.71),(1061.3,T-179.98),(961.3,T-250),(906.63,T-350),(851.96,T-450)]; W=[ef(v) for v in (212.69,340.65,459.69,570.5,681.31)]
    L(z,1,q(d,T-150,d+100,T),15000);L(z,13,q(d,T-250,d+100,T-150),10000);L(z,2,q(d+100,T-250,d+200,T),25000);L(z,3,[(961.3,T),(1061.3,T),h[1],h[2]],21499);L(z,4,[(1061.3,T),(1168.8,T),h[0],h[1]],15302)
    L(z,5,[(1168.8,T),E_,W[0],h[0]],18912);L(z,6,[h[0],W[0],W[1],h[1]],11945);L(z,7,[h[1],W[1],W[2],h[2]],14458);L(z,8,[h[2],W[2],W[3],h[3]],13484);L(z,9,[h[3],W[3],W[4],h[4]],10533)
    L(z,12,[(d,T-250),h[2],h[3],(d,T-350)],17266);L(z,11,[(d,T-350),h[3],h[4],(d,T-450)],11799);L(z,10,[(d,T-450),h[4],W[4],F,(d,gf(d))],15386)
    C_=lambda pt:R.append(('afectada','Calle',pt,None))
    C_([(a,0),(b,0),(b,550),(b,565),(b,yb2),(a,yb),(a,565),(a,550)]);C_([(c,0),(d,0),(d,bc(d)),(c,bc(c))]);C_([(e,0),(f,0),(f,bc(f)),(e,bc(e))])
    C_([(ab(550),550),(a,550),(a,565),(ab(565),565)]);C_(q(b,550,c,565));C_(q(d,550,e,565));C_([(f,550),(x550,550),(x565,565),(f,565)])
    C_([(a,T),(b,T),(b,gf(b)),(a,gf(a))]);C_([(c,T),(d,T),(d,gf(d)),(c,gf(c))])
    return [(k,n,[(x,round(-y,3)) for x,y in pt],s) for k,n,pt,s in R]
V24,L24,K=malla(lot24()); A,B,C_,D_,G_,E_,F_=[K(*v) for v in ((0,0),(460.38,-953.77),(1704,-353.5),(1384.2,0),(-400.83,30),(1370,30),(831.2,624.7))]
p(24,V24,f'{A}-{B} 1059.1,{B}-{C_} 1381,{C_}-{D_} 476.13,{A}-{D_} 1384.2,{G_}-{E_} 1770.83,{E_}-{F_} 802.5,{G_}-{F_} 1368',f'{D_}-{A}-{B} 64 14,{E_}-{G_}-{F_} 25 46',L24,rot=24,wh=None,
t='San Fernando Tierras, Sociedad Anónima Inmobiliaria',f='ago. 1956',y=1956,pr='Agrim. Antonino Benavides',o='Mensura y subdivisión de los lotes 3a y 3b en 6 fracciones y 5 quintas (84 lotes), con apertura de calles',l='Ruta 7, próximo a la estación Giles',sup=1501786,pd=[5039],nm='Circ. II Secc. A Fr. I a VI y Qtas. 1 a 5',tipo='División',obs='Se abren calles por 63.888 m². La fracción I (25.875 m²) queda como reserva fiscal. El plano fija franjas de 15 m a cada lado de la ruta sin construcciones permanentes.')

from leer import *; import math; P,p=nuevo()
from t1948.a import pxs
from t1949.d import h
from shapely.geometry import Polygon
def T(o,d,g,m=0,s=0): return h(o,d,90-(g+m/60+s/3600))
class Dib:
    def __init__(s): s.V={}; s.P=[]
    def k(s,q):
        for k,z in s.V.items():
            if math.dist(z,q)<.02: return k
        s.V[f'n{len(s.V)}']=q; return f'n{len(s.V)-1}'
    def add(s,t,l,qs,sup=None): s.P.append((t,l,[s.k(q) for q in qs],sup))
    def lados(s):
        r=sorted({tuple(sorted(q)) for t,l,c,z in s.P if t!='afectada' for q in zip(c,c[1:]+c[:1])}); return ','.join(f'{a}-{b} {math.dist(s.V[a],s.V[b]):.3f}' for a,b in r)
    def pg(s): return ';'.join(f'{t}|{l}|{" ".join(c)}|{z or ""}' for t,l,c,z in s.P)
    def alias(s,n,q): s.V[n]=q
# ---- 52: loteo de C.I.D.O.; una quinta o chacra por polígono. y hacia arriba, fila horizontal
D=Dib(); tg=lambda a: math.tan(math.radians(a))
def cam(o,r,pasos):
    L=[o]; 
    for d,gi in pasos: L.append(h(L[-1],d,r)); r-=180-gi if gi else 0
    return L
g=lambda a,b=0,c=0:a+b/60+c/3600
A=cam((0,0),-g(0,41,30),[(1062.8,g(90,44)),(907.84,g(269,8,50)),(682.94,g(90,45,10)),(1152.87,g(89,23,10)),(898.9,g(90,38,10)),(100.59,g(269,21,50)),(466.44,g(90,40,20)),(299.97,g(269,23,40)),(326.54,g(108,52,30)),(61.96,g(170,33,20)),(224.02,g(171,8,40)),(770.16,g(180,1,50)),(612.84,0)])
print('52 cierre A',A[-1],Polygon(A[:-1]).area,2775040)
pA=A[:-1]; D.add('perimetro','Lote A',pA,2775040)
SUP=dict(zip(range(1,41),[27262.35]+[33000]*12+[24758,24758,23866.74,27290.8,31886.55,33000,33000,31887.97,31887.97,33000,33000,31889.38,31889.38,33000,32179.75,29819.74,11124.18,22087.17,32559.55,33000,33000,32559.55,32559.55,33000,33000,32559.55,42214.8]))
CH=dict(zip(range(1,15),[125714.29,158597.38,158456.03,144916.38,139799.55,41108.45,95264.9,95308.4,95350.7,95394.15,95436.4,95478.75,87391,60482.82]))
def corta(qs,c=3):
    r=[]
    for i,q in enumerate(qs):
        a,b=qs[i-1],qs[(i+1)%len(qs)]; k=c[i] if isinstance(c,(list,tuple)) else c
        if not k: r.append(q); continue
        for z in (a,b): d=math.dist(q,z); r.append((q[0]+(z[0]-q[0])*k/d,q[1]+(z[1]-q[1])*k/d))
    return r
m0=tg(g(0,41,30)); b1=-(650*m0+103.88)
fila={1:(None,b1)}; y=b1-15
for r in range(2,14): fila[r]=(y,y-110); y-=125
for r in (14,15): fila[r]=(y,y-100); y-=115
y16=y
def rec(x0,x1,t,b): return [(x0,t),(x1,t),(x1,b),(x0,b)]
s87=(A[6][1]-A[7][1])/(A[6][0]-A[7][0]); l87=lambda x: A[7][1]+15+s87*(x-A[7][0])
x0=20; top=lambda x:-x*m0-15
D.add('lote','Quinta 17',corta([(x0,top(x0)),(x0+300,top(x0+300)),(x0+300,b1),(x0,b1)],[3,3,3,47.19]),SUP[17])
D.add('lote','Quinta 1',corta([(335,top(335)),(635,top(635)),(635,b1),(335,b1)]),SUP[1])
for i in range(2,14): D.add('lote',f'Quinta {i}',corta(rec(335,635,*fila[i])),SUP[i])
ch={18:[47.19,3,3,3],21:[3,3,3,47.16],22:[47.16,3,3,3],25:[3,3,3,47.13],26:[47.13,3,3,3]}
for i in range(18,28): D.add('lote',f'Quinta {i}',corta(rec(x0,320,*fila[i-16]),ch.get(i,3)),SUP[i])
t,b=fila[12]; D.add('lote','Quinta 28',corta([(20,t),(320,t),(320,b),(35.96,b),(20.01,b+102.8)],[0,3,3,3,0]),SUP[28])
t,b=fila[13]; D.add('lote','Quinta 29',corta([(38.29,t),(320,t),(320,b),(81.56,b),(52.7,b+17.4)],[3,3,3,0,0]),SUP[29])
X9,Y9=A[8]; X10,Y10=A[9]; t=fila[14][0]; m9=(Y9-Y10)/(X9-X10); bt=lambda x:Y9+m9*(x-X9)
D.add('lote','Quinta 30',corta([(X9-7.5-283.88,t),(X9-7.5,t),(X9-7.5,bt(X9-7.5)),(X9-305.38,bt(X9-305.38)),(X9-307.5,bt(X9-305.38)+9)],[0,3,0,0,0]),SUP[30])
xq=635-247.58
for i in (14,15): D.add('lote',f'Quinta {i}',corta(rec(xq,635,*fila[i])),SUP[i])
D.add('lote','Quinta 16',corta([(xq,y16),(635,y16),(635,l87(635)),(xq,l87(xq))]),SUP[16])
dx=(A[2][0]-A[1][0])/(A[1][1]-A[2][1]); xr=lambda y:A[1][0]-7.5+dx*(A[1][1]-y)
D.add('lote','Chacra 6',[(650,-650*m0),(xr(-1055*m0),-1055.25*m0),(xr(b1),b1),(650,b1)],CH[6])
for i,(r1,r2) in {7:(2,3),8:(4,5),9:(6,7),10:(8,9),11:(10,11),12:(12,13),13:(14,15)}.items():
    t,b=fila[r1][0],fila[r2][1]; D.add('lote',f'Chacra {i}',[(650,t),(xr(t),t),(xr(b),b),(650,b)],CH[i])
X6,Y6=A[5]; X5,Y5=A[4]; m65=(Y5-Y6)/(X5-X6); l65=lambda x:Y6+15+m65*(x-X6); xl=X6+15
yb=l65(xr(y16-200)); D.add('lote','Chacra 14',[(650,y16),(xr(y16),y16),(xr(yb),yb),(xl,l65(xl)),(xl,l87(xl)),(650,l87(650))],CH[14])
X4,Y4=A[3]; m45=(A[4][0]-X4)/(A[4][1]-Y4); xd=lambda y:X4+m45*(y-Y4); xi=lambda y:xr(y)+15
m34=(Y4-A[2][1])/(X4-A[2][0]); l34=lambda x:A[2][1]+m34*(x-A[2][0]); b=fila[9][1]
D.add('lote','Chacra 1',[(xi(l34(1071)),l34(1071)),(X4,Y4),(xd(b),b),(xi(b),b)],CH[1])
for i,(r1,r2) in {2:(10,11),3:(12,13),4:(14,15)}.items():
    t,b=fila[r1][0],fila[r2][1]; D.add('lote',f'Chacra {i}',[(xi(t),t),(xd(t),t),(xd(b),b),(xi(b),b)],CH[i])
yb=l65(xi(y16-200)); D.add('lote','Chacra 5',[(xi(y16),y16),(xd(y16),y16),(xd(l65(X5)),l65(X5)),(xi(yb),yb)],CH[5])
# lote C, al otro lado de la Ruta 7
a5=math.radians(g(50,42,30)); p30=(-65.41*math.sin(a5),-65.41*math.cos(a5)); e=math.radians(g(0,51,10)); p34=(p30[0]-345.04*math.cos(e),p30[1]+345.04*math.sin(e))
p29=(p30[0],p30[1]-1248.4); a9=math.radians(90+g(88,48,10)); p35=(p29[0]-345.08*math.sin(math.radians(g(88,48,10))),p29[1]+345.08*math.cos(math.radians(g(88,48,10))))
print('C 35-34',math.dist(p34,p35),1246.33,Polygon([p34,p30,p29,p35]).area,430344)
D.add('perimetro','Lote C',[p34,p30,p29,p35],430344)
c0=p34[0]+7.5; c1=c0+300; tc=lambda x:p34[1]-(x-p34[0])*math.tan(e); y=tc(c0)-77.33
D.add('lote','Quinta 31',corta([(c0,tc(c0)),(c1,tc(c1)),(c1,y),(c0,y)],[0,0,29.68,3]),SUP[31])
cc={32:[3,29.68,3,3],35:[3,3,29.68,3],36:[3,29.68,3,3],39:[3,3,29.68,3]}
for i in range(32,40): y-=15; D.add('lote',f'Quinta {i}',corta(rec(c0,c1,y,y-110),cc.get(i,3)),SUP[i]); y-=110
y-=15; me=(p29[1]-p35[1])/(p29[0]-p35[0]); bc=lambda x:p35[1]+15+me*(x-p35[0])
D.add('lote','Quinta 40',corta([(c0,y),(c1,y),(c1,bc(c1)),(c0,bc(c0))],[3,29.68,3,3]),SUP[40])
for n,q in zip('1 2 3 4 5 6 7 8 9 10 11 12 13'.split(),pA): D.alias('A'+n,q)
print('52',[(l,round(Polygon([D.V[k] for k in c]).area/s*100-100,1)) for t,l,c,s in D.P if abs(Polygon([D.V[k] for k in c]).area/s-1)>.002])
p(52,pxs(D.V),D.lados(),'',D.pg(),rot=-28,col='',wh=None,t='Sociedad C.I.D.O. (S.R.L.)',f='set. 1949',y=1949,pr='Ing. Héctor J. Franco',o='División de los lotes A y C del plano 94-22-1949 en 40 quintas y 14 chacras, con apertura de calles',l='Cuartel 8, a los dos lados de la Ruta 7',sup=3205384,nm='Circ. IX Secc. C, Qtas. 1 a 40 y Ch. 1 a 14',tipo='División',obs='Cada polígono es una quinta o una chacra entera; los lotes interiores no se dibujan. Reservas fiscales: 41.654,90 m² en la quinta 7 y la chacra 12.')
# ---- 55: ensanche de la Ruta 7
D=Dib(); r7=g(6,51,50); m7=tg(r7); c7=math.cos(math.radians(r7)); s7=math.sin(math.radians(r7)); fr=lambda x:x*m7; st=15/c7
def F(x,l,d=0): return (x*1.0+l*c7+d*s7,fr(x)+l*s7-d*c7)
A0=(0,60.31); C0=(0,30.21); a=lambda d:h(A0,d,-g(2,0,25)); c=lambda d:h(C0,d,r7)
D.add('perimetro','Lote 3',[A0,a(88.875),c(90.215),C0],2048.51); D.add('afectada','Ruta 7, ensanche: lote 3',[A0,a(88.875),c(90.215),C0],2048.51)
D.add('perimetro','Lote 4',[a(102.875),a(193.82),c(104.239)],628.18); D.add('afectada','Ruta 7, ensanche: lote 4',[a(102.875),a(193.82),c(104.239)],628.18)
def mz(n,x,w,fs,yb,sup,sr,sb):
    D.add('perimetro',f'Manzana {n}',[(x,fr(x)),(x+w,fr(x+w)),(x+w,-90),(x,-90)],sup)
    ls=[0]; 
    for f in fs: ls.append(ls[-1]+f)
    bx=[x]+[x+w/2-20,x+w/2,x+w/2+20]+[x+w]
    for i in range(4):
        u=F(x,ls[i]); v=F(x,ls[i+1]); u2=(x,fr(x)-st) if i==0 else F(x,ls[i],15); v2=(x+w,fr(x+w)-st) if i==3 else F(x,ls[i+1],15)
        if i==3: v=(x+w,fr(x+w))
        D.add('afectada',f'Ruta 7, ensanche: Mz. {n} lote {i+1}',[u,v,v2,u2],sb[i])
        q=[u2,v2,(bx[i+1],yb),(bx[i],yb)]
        if n==303 and i==3:
            z=F(x,ls[3]); k=(z[1]+25)/(z[1]-yb); m=(z[0]+(bx[3]-z[0])*k,-25); D.add('lote','303-5',[m,(x+w,-25),(x+w,yb),(bx[3],yb)],437.07); q=[u2,v2,(x+w,-25),m]
        D.add('lote',f'{n}-{i+1}',q,sr[i])
    return bx
b=mz(302,0,81,(14.98,19.856,19.856,26.895),-45,7666.94,(576.2,661.64,709.1,869.53),(233.58,297.84,297.84,385.21))
def pie(n,x,w,k):
    D.add('lote',f'{n}-{k[0]}',rec(x+w/2,x+w,-45,-65)); D.add('lote',f'{n}-{k[1]}',rec(x,x+w/2,-45,-65))
    bx=[x,x+w/2-20,x+w/2,x+w/2+20,x+w]
    for i in range(4): D.add('lote',f'{n}-{k[2]-i}',rec(bx[i],bx[i+1],-65,-90))
pie(302,0,81,(5,10,9)); mz(303,96,81,(13.594,19.856,19.856,28.281),-45,8605.98,(760.77,889.47,936.92,731.28),(212.79,297.84,297.84,406)); pie(303,96,81,(6,11,10))
w=81.366; mz(304,192,w,(14.784,19.856,19.856,27.46),-25,9583.99,(633.81,725.42,770.88,956.08),(230.64,297.84,297.84,393.69)); D.add('lote','304-5',rec(192+w/2,192+w,-25,-45),813.66); D.add('lote','304-12',rec(192,192+w/2,-25,-45),813.66); pie(304,192,w,(6,11,10))
x=288.366; q=(x,fr(x)-st); tr=[(x,q[1]+9.3),h(q,17.459,r7),q]; D.add('perimetro','Quinta 7, ángulo',tr,80.6); D.add('afectada','Ruta 7, ensanche: quinta 7',tr,80.6)
D.alias('SO',(0,-90)); D.alias('SE',(273.366,-90)); D.alias('NO',(0,0))
print('55',[(l,round(Polygon([D.V[k] for k in c]).area/s*100-100,1)) for t,l,c,s in D.P if s and abs(Polygon([D.V[k] for k in c]).area/s-1)>.003])
p(55,pxs(D.V),D.lados(),'',D.pg(),rot=-16,col='',wh=None,t='Juana Pichetto de Gazzaniga',f='17 set. 1949',y=1949,pr='Vialidad Nacional',o='Afectación por el ensanche de la Ruta 7, tramo Luján - San Andrés de Giles',l='Ruta 7 y avenida 25 de Mayo, manzanas 302, 303 y 304',sup=28613.81,pd=[782],nm='Circ. II Parc. 123',tipo='Afectación vial',obs='Reemplaza el proyecto 94-84-1949 y se apoya en los planos 94-2-1947 y 94-81-1948. Total afectado por el ensanche: 6.406,24 m². De la quinta 7 se dibuja solo el ángulo afectado. Las ochavas no se dibujan aparte.')
# ---- 56: San Jacinto, parte en San Andrés de Giles. Rumbos del plano
V={}; N,Eo,S,O=0,1,2,3
def R(a,b,d,q,gr,m,s):
    z=gr+m/60+s/3600; az={'NE':z,'SE':180-z,'SO':180+z,'NO':360-z}[q]; V[b]=h(V[a],d,90-az)
V['39A']=(0,0); R('39A','129',1753.2,'SO',43,37,22); R('129','128',5778.6,'NO',46,24,18); R('128','128A',1077.8,'SO',43,36,2); R('128A','78',1281,'NO',46,42,8); R('78','79',598.7,'NE',45,59,52); R('79','80',1833.4,'NE',46,1,52); R('79','54',3212.4,'NE',46,1,52)
R('54','55',285.4,'SE',46,43,58); R('55','46',1627,'SE',39,42,28); R('46','45',1398.7,'SE',40,12,58); R('45','39',3652.5,'SE',36,26,28); R('39','cA',6.6,'SE',43,27,28); print('56 cierre A',V.pop('cA'))
R('55','53',303,'NO',46,43,58); R('53','80A',1379,'SO',46,1,52); R('80','81',2774,'NO',46,23,48); R('81','83',248.1,'NE',46,13,12); R('83','84',701.4,'SE',85,54,58); R('84','89',30,'SO',4,5,2); R('89','88',800,'SE',85,54,58); R('88','139',30,'NE',4,5,2); R('139','56',223.8,'SE',85,54,58); R('56','52',931.85,'SE',46,42,28); R('52','c53',541.2,'SE',49,15,8)
print('56 cierre C',math.dist(V.pop('c53'),V['53']),'80-80A',math.dist(V['80'],V['80A']),17.5)
R('81','81A',8.11,'NO',46,23,48); R('83','83A',10.9,'NO',85,54,58)
R('79','m79',6.5,'NO',46,41,0); R('80','m80',6.5,'NO',46,23,48)
R('128','MC',1909.6,'SO',43,36,2); R('MC','114B',2884.9,'SO',43,50,42); R('114B','114A',1174.7,'SO',43,32,2); R('114A','114',1447,'SO',43,32,2); R('114','113',134.4,'SO',89,41,22); R('113','110',1107.1,'NO',46,40,18); R('110','110A',1540.65,'NE',41,21,2); R('110A','c',1262.75,'SE',46,40,18); print('56 cierre B',math.dist(V.pop('c'),V['114A']))
for k in ('MC','114B'): V.pop(k)
fA='39A 129 128 128A 78 79 80 54 55 46 45 39'; fB='110 110A 114A 114 113'; fC='80A 81 83 84 89 88 139 56 52 53'
pg=f'perimetro|Fracción al este|{fA}|17424590.3;perimetro|Fracción junto a Franklin|{fB}|1894603.15;perimetro|Fracción junto a Espora|{fC}|2991533.78;lote|Fracción de 1.742 ha|{fA}|17424590.3;lote|Fracción de 189 ha|{fB}|1894603.15;lote|Fracción de 299 ha|{fC}|2991533.78;existente|Camino|53 54 80 80A|24125.5;existente|Medio camino|79 80 m80 m79|12177.1;existente|Media calle|81A 81 83 83A|1978.26'
from t1948.f import lados
sd=lados(pg) if isinstance(lados(pg),str) else None
from t1948.a import ent
p(56,pxs(V),ent(V,lados(pg)),'',pg,rot=0,col='',wh=None,t='Saturnino J. Unzué',f='set. 1949',y=1949,pr='Ing. Enrique Espina',o='Mensura de parte del establecimiento San Jacinto',l='Entre Espora, Franklin y el límite con Mercedes',sup=22676461.75,pd=[1775],nm='Circ. XVI Parc. 2045u, 2046a y 2107a',tipo='Otra',obs='El plano abarca también 6.120 ha en el partido de Mercedes, que no se dibujan. Los caminos donados por planos de 1947 suman, con los del borde, 36 ha 57 a 34 ca.')

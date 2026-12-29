# 79: La Armonía, subdivisión de los lotes 1 a 9. Coordenadas en metros: (u,v) según las calles, x horizontal según A-F
from leer import *; import math; P,p=nuevo()
from t1948.a import ent
from shapely.geometry import Polygon,box; from shapely.ops import unary_union
from shapely import affinity
g=math.radians(19.75); cu,su=math.cos(g),math.sin(g)
E=(-585.9,220.)
xy=lambda u,v:((u-E[0])*cu+(v-E[1])*su, (u-E[0])*su-(v-E[1])*cu-927.3)
Pg=lambda L:Polygon([xy(*q) for q in L]); re=lambda a,b,c,d:Pg([(a,c),(b,c),(b,d),(a,d)])
X=lambda u,v:xy(u,v)[0]; Y=lambda u,v:xy(u,v)[1]
A=(688.4,0); B=xy(380,162.5-547.1); C=xy(380,162.5); D=xy(322.5,220); N=None
T1=Polygon([A,B,C,D,xy(*E),(0,0)])
T2=Pg([(322.5,235),(380,292.5),(380,635),(0,635),(0,235)])
O=(0,Y(-591.3,235)-242.9); N=(682.27,O[1]+3.4); T3=Polygon([xy(-15,235),xy(-15,633.35),N,O,(0,Y(-591.3,235))])
print('79 A-B',math.dist(A,B),36.1,'M-N',math.dist(xy(-15,633.35),N),59.5,'sup',T1.area,628365,T2.area,150346.88,T3.area,217168.45)
W=1e4
SUR=Polygon([(-W,O[1]+7.5-3.4*W/682.27),(W,O[1]+7.5+3.4*W/682.27),(W,W),(-W,W)])
fr=dict(f2=T1.intersection(re(0,380,-W,-250)).intersection(box(-W,-W,W,-7.5)),f1=T1.intersection(re(-W,-15,-W,-250)).intersection(box(7.5,-W,W,-7.5)),
f4=re(0,380,-235,-15),f3=T1.intersection(re(-W,-15,-235,-15)).intersection(box(7.5,-W,W,W)),f6=T1.intersection(re(0,380,0,220)),f5=T1.intersection(re(-W,-15,0,220)).intersection(box(7.5,-W,W,W)),
f8=T2.intersection(re(0,380,235,425)),f10=T2.intersection(re(0,380,440,627.5)),f9=T3.intersection(re(-235,-15,235,W)).intersection(SUR),f7=T3.intersection(re(-W,-250,235,W)).intersection(SUR))
L={k:{} for k in fr}; r=lambda k,n,a,b,c,d,e=None:L[k].__setitem__(n,(re(a,b,c,d) if e is None else re(a,b,c,d).intersection(e)))
be=lambda x0,x1,y0,y1:box(x0,y0,x1,y1)
def reg(k,v0,der,izq,m1,m2):
    v=v0
    for i,h in enumerate(der): r(k,1+i,250,380,v,v+h); v+=h
    v=v0
    for i,h in enumerate(izq): r(k,10-i,0,130,v,v+h); v+=h
    r(k,12,190,250,v0,v0+m1); r(k,11,130,190,v0,v0+m1); r(k,5,190,250,v0+m1,v0+m1+m2); r(k,6,130,190,v0+m1,v0+m1+m2)
reg('f4',-235,[55]*4,[55]*4,110,110); reg('f6',0,[55,55,52.5,57.5],[55]*4,110,110); reg('f8',235,[57.5,42.5,45,45],[50,50,45,45],100,90); reg('f10',440,[45,45,45,52.5],[45,45,45,52.5],90,97.5)
xa,xb,xc=X(130,-360),X(190,-360),X(250,-360)
r('f2',3,250,380,-305,-250); r('f2',2,250,380,-360,-305); r('f2',1,-W,W,-W,-360,be(xc,W,-W,W)); r('f2',4,190,250,-360,-250); r('f2',5,130,190,-360,-250)
r('f2',6,0,130,-305,-250); r('f2',7,0,130,-360,-305); r('f2',8,0,W,-415,-360,be(-W,xa,-W,W)); r('f2',9,0,W,-470,-415,be(-W,xa,-W,W)); r('f2',10,0,W,-W,-470,be(-W,xa,-W,W))
r('f2',12,-W,W,-W,-360,be(xb,xc,-W,W)); r('f2',11,-W,W,-W,-360,be(xa,xb,-W,W))
xd=X(-125,-470); y9=Y(-305,-360); y10=Y(-245,-415)
r('f1',5,-125,-15,-305,-250); r('f1',4,-125,-15,-360,-305); r('f1',3,-125,-15,-415,-360); r('f1',2,-125,-15,-470,-415); r('f1',1,-W,-15,-W,-470,be(xd,W,-W,W))
r('f1',6,-185,-125,-415,-250); r('f1',7,-245,-185,-415,-250); r('f1',8,-305,-245,-360,-250); r('f1',9,-W,-305,-W,-250,be(-W,W,-W,y9))
L['f1'][10]=re(-W,-305,-W,W).union(re(-305,-245,-415,-360)).union(re(-W,-245,-W,-415)).union(re(-W,-245,-W,-360)).intersection(be(-W,W,y9,y10)).difference(re(-305,-245,-360,W))
xe=142.5; r('f1',11,-W,W,-W,-415,be(-W,xe,y10,y10+50)); r('f1',12,-W,W,-W,W,be(-W,xe,y10+50,y10+100)); r('f1',13,-W,W,-W,W,be(-W,xe,y10+100,y10+150)); r('f1',14,-W,W,-W,W,be(-W,xe,y10+150,W))
L['f1'][15]=re(-W,W,-W,-470).intersection(be(xe,xd,-W,W)).union(re(-W,-125,-470.05,-415).intersection(be(xe,W,-W,W)))
for i in range(4): r('f3',1+i,-125,-15,-235+55*i,-180+55*i)
cols=[(-180,-125),(-242.5,-180),(-305,-242.5),(-360,-305),(-415,-360)]
for i,(a,b) in enumerate(cols): r('f3',5+i,a,b,-125,-15)
for i,(a,b) in enumerate(cols[:4]): r('f3',15-i,a,b,-235,-125)
yh=Y(-415,-125); r('f3',10,-W,-415,-W,W,be(-W,W,-W,yh)); L['f3'][11]=re(-W,-360,-W,-125).union(re(-W,-415,-W,W)).intersection(be(-W,W,yh,W)).union(re(-415,-360,-W,-125))
c5=[(-70,-15),(-125,-70),(-180,-125),(-242.5,-180),(-305,-242.5),(-360,-305),(-415,-360),(-470,-415)]
for i,(a,b) in enumerate(c5): r('f5',2+i,a,b,110,220); r('f5',1 if i==0 else 19-i,a,b,0,110)
yh=Y(-470,110); r('f5',10,-W,-470,-W,W,be(-W,W,-W,yh)); r('f5',11,-W,-470,-W,W,be(-W,W,yh,W))
for n,a in ((1,-70),(16,-125),(15,-180),(14,-235)): r('f9',n,a,a+55,235,335)
for i,(a,b) in enumerate(((335,380),(380,432.5),(432.5,485),(485,530),(530,575))): r('f9',2+i,-125,-15,a,b); r('f9',13-i,-235,-125,a,b)
xs=X(-125,633.35); S=re(-W,W,575,W); w=re(-W,-125,575,633.35).union(S.intersection(be(-W,xs,-W,W)).difference(re(-W,W,-W,633.35))); L['f9'][8]=w; L['f9'][7]=S.difference(w)
r('f7',1,-305,-250,235,335); r('f7',15,-360,-305,235,335); r('f7',14,-415,-360,235,380); r('f7',13,-470,-415,235,380); r('f7',12,-525,-470,235,380); r('f7',2,-360,-250,335,380)
for n,a,b in ((3,380,432.5),(4,432.5,485),(5,485,530),(6,530,W)): r('f7',n,-415,-250,a,b)
x1,x2=X(-470,380),X(-525,380); y1=Y(-525,380); low=re(-W,-415,380,W); r('f7',7,-W,-415,380,W,be(x1,W,-W,W)); r('f7',8,-W,-415,380,W,be(x2,x1,-W,W))
r('f7',11,-W,-525,-W,W,be(-W,W,y1,W)); L['f7'][10]=be(-W,x2,y1-60,y1); L['f7'][9]=be(-W,x2,-W,y1-60)
DEC=dict(f1=[8855.84,6050,6050,6050,6045.5,9900,9900,6600,10003.09,7434.62,6520.42,6750,6750,7664.85,11309.18],f2=[7754.48,7150,7145.5,6600,6600,7145.5,7150,7681.87,8771.13,7911.96,6882.65,5758.57],
f3=[6045.5,6050,6050,6045.5,6050,6875,6875,6050,6050,6736.63,7960.23,6050,6875,6875,6050],f4=[7145.5,7150,7150,7145.5,6600,6600,7145.5,7150,7150,7145.5,6600,6600],
f5=[6045.5,6045.5,6050,6050,6875,6875,6050,6050,6050,10447.7,4620.48,6050,6050,6050,6875,6875,6050,6050],f6=[7145.5,7150,6825,5821.88,6600,6600,7145.5,7150,7150,7145.5,6600,6600],
f7=[5495.5,4950,8662.5,8662.5,7425,None,None,6725.88,6786.52,6676.8,11151.42,7975,7975,7975,5500],f8=[5821.88,5525,5850,5845.5,5400,5400,5845.5,5850,6500,6495.5,6000,6000],
f9=[5495.5,4950,5775,5775,4950,4950,10000.71,5985.99,4950,4950,5775,5775,4950,5495.5,5500,5500],f10=[5845.5,5850,5850,6820.5,5850,5850,6820.5,5850,5850,5845.5,5400,5400])
nomL={'f2':'1','f4':'2','f6':'3','f8':'4','f10':'5','f1':'6','f3':'7','f5':'8','f9':'9','f7':'10'} # orden de la planilla de superficies
V={}; idx={}
def vk(q):
    for k,z in V.items():
        if math.dist(z,q)<.25: return k
    k=f'n{len(V)}'; V[k]=q; return k
def ks(pg):
    c=[vk(q) for q in list(pg.exterior.coords)[:-1]]; return [k for i,k in enumerate(c) if k!=c[i-1]]
def och(poly,esq): return poly
PL=[]; tot=0; mal=[]
for T,s in ((T1,628365),(T2,150346.88),(T3,217168.45)): PL.append(('perimetro','',T,s))
for k in fr:
    for n in sorted(L[k]):
        z=L[k][n].intersection(fr[k])
        if z.geom_type!='Polygon': z=max(z.geoms,key=lambda t:t.area)
        d=DEC[k][n-1]
        if d and abs(z.area-d)>12: mal.append((k,n,round(z.area),d))
        PL.append(('lote',f'{nomL[k]}-{n}'+(' (reserva)' if (k,n)==('f7',7) else ''),z,d if d else round(z.area,1)))
    f=unary_union([z.buffer(.01) for t,l,z,s in PL if l.startswith(nomL[k]+'-')]); print(k,round(fr[k].area,1),round(f.area-fr[k].area,1),end=' ')
print('\nfuera',mal)
F=unary_union([f.buffer(.02,join_style=2) for f in fr.values()])
for T,nm in ((T1,'norte'),(T2,'este'),(T3,'sur')):
    c=T.difference(F); c=[z for z in (c.geoms if hasattr(c,'geoms') else [c]) if z.area>50]
    for z in c: print('calle',nm,round(z.area),len(z.interiors)); PL.append(('afectada','Calles a ceder',z,None))
# las calles rodean fracciones: se parten para no tener huecos
Q=[]
for t,l,z,s in PL:
    if z.interiors:
        for a,b in ((-W,-360),(-360,-125),(-125,110),(110,W)):
            for c,d in ((-W,-200),(-200,190),(190,W)):
                y=z.intersection(re(c,d,a,b)); Q+=[(t,l,w_,None) for w_ in (y.geoms if hasattr(y,'geoms') else [y]) if w_.area>5]
    else: Q.append((t,l,z,s))
assert not any(z.interiors for t,l,z,s in Q)
PL=[(t,l,ks(z),s) for t,l,z,s in Q]; PL=[x for x in PL if len(x[2])>2]
sd=sorted({tuple(sorted((a,b))) for t,l,c,s in PL if t!='afectada' for a,b in zip(c,c[1:]+c[:1])})
print(len(V),'vertices',len(PL),'poligonos',[x[1] for x in PL if x[0]=='afectada'].__len__())
p(79,','.join(f'{k} {x:.3f} {-y:.3f}' for k,(x,y) in V.items()),','.join(f'{a}-{b} {math.dist(V[a],V[b]):.3f}' for a,b in sd),'',';'.join(f'{t}|{l}|{" ".join(c)}|{s or ""}' for t,l,c,s in PL),rot=40,col='',wh=None,
t='Sociedad de Resp. Limitada Candil "Compañía Argentina Financiera Inmobiliaria"',f='oct. 1948',y=1948,pr='',o='Subdivisión de los lotes 1 a 9 del plano 94-3-1948 en 10 fracciones y 139 lotes, con apertura de calles',l='La Armonía, Solís, junto a la vía',sup=995880.33,nm='Circ. XII',tipo='División',obs='El lote 10-7 es reserva. Las ochavas de las esquinas no se dibujan aparte.')
